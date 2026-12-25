#!/usr/bin/env python3
"""Build MTP / DFlash Ollama models from Modelfiles.

Workflow (per Modelfile):

  1. Parse the Modelfile. The Ollama model name is the filename with the
     ``-Modelfile`` suffix stripped (``muse-glimmer1.5-30B-Modelfile`` ->
     ``muse-glimmer1.5-30B``), matching ``../create_models.sh``.
  2. Preflight the Ollama server *before* downloading anything.
  3. Download the ``DRAFT`` file (the MTP / DFlash draft GGUF) from
     Hugging Face. When ``FROM`` is ``hf.co/<owner>/<repo>:<tag>`` the draft
     is expected to live in the same repo as the base model (verified for
     ``fermentedDairy/Muse-Glimmer-1.5-30B-GGUF-Text-Only-MTP``); override
     with ``--draft-repo`` / ``--draft-file`` when it does not.
     The ``FROM`` base itself is *not* downloaded here: with an ``hf.co``
     FROM the Ollama server pulls it during create.
  4. Create the model and upload it:
       * remote / no ``ollama`` binary -> Ollama HTTP API: the draft (and a
         local ``FROM`` GGUF) is hashed, uploaded to
         ``POST /api/blobs/sha256:<digest>`` and referenced via
         ``draft_files`` / ``files`` in ``POST /api/create``. The Modelfile
         is translated to the JSON ``CreateRequest`` (current API has no
         ``modelfile`` field).
       * ``--mode cli`` (or a local ``ollama`` binary) -> ``ollama create``
         run in a work directory holding the downloaded draft, so the
         Modelfile is passed through verbatim.
  5. Verify with ``/api/show`` (or ``ollama show``).
  6. Clean up the files downloaded this run. The created Ollama model is
     *kept* by default -- use ``--delete-model`` to remove it after
     verification (ephemeral / test builds).

Only files downloaded by this run are ever deleted, and a user-supplied
``--workdir`` itself is never removed.

Usage:
    python3 build_mtp_models.py --dry-run
    python3 build_mtp_models.py muse-glimmer1.5-30B-Modelfile
    python3 build_mtp_models.py --mode api --delete-model
    python3 build_mtp_models.py --keep-downloads --workdir ./downloads
"""

from __future__ import annotations

import argparse
import hashlib
import http.client
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Iterable, Optional

CHUNK = 1024 * 1024
HF_API = "https://huggingface.co/api/models"
HF_RESOLVE = "https://huggingface.co/{repo}/resolve/{revision}/{filename}"


class BuildError(Exception):
    """Fatal per-model build error (reported, other models still processed)."""


class OllamaError(BuildError):
    """Ollama server unreachable / returned an error."""


# --------------------------------------------------------------------------
# Modelfile parsing
# --------------------------------------------------------------------------

@dataclass
class Modelfile:
    path: Path
    from_ref: Optional[str] = None
    draft_ref: Optional[str] = None
    parameters: dict = field(default_factory=dict)
    system: Optional[str] = None
    template: Optional[str] = None
    renderer: Optional[str] = None
    parser: Optional[str] = None
    license: Optional[str] = None
    unknown: list = field(default_factory=list)  # (directive, rest) pairs


def _strip_quotes(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1]
    return value


def _type_parameter(value: str):
    v = value.strip()
    if v.lower() == "true":
        return True
    if v.lower() == "false":
        return False
    if re.fullmatch(r"-?\d+", v):
        return int(v)
    if re.fullmatch(r"-?\d+\.\d*", v):
        return float(v)
    return _strip_quotes(v)


def parse_modelfile(path: Path) -> Modelfile:
    """Parse the subset of Modelfile directives Ollama understands.

    Handles ``FROM``, ``DRAFT``, ``PARAMETER``, ``SYSTEM``, ``TEMPLATE``,
    ``RENDERER``, ``PARSER`` and ``LICENSE``, including triple-quoted
    multi-line values. Unknown directives are recorded in ``.unknown``
    (passed through in CLI mode, dropped with a warning in API mode).
    """
    mf = Modelfile(path=Path(path))
    lines = Path(path).read_text(encoding="utf-8").splitlines()
    i = 0
    while i < len(lines):
        raw = lines[i].strip()
        i += 1
        if not raw or raw.startswith("#"):
            continue
        parts = raw.split(None, 1)
        directive = parts[0].upper()
        rest = parts[1].strip() if len(parts) > 1 else ""

        # Triple-quoted multi-line value: SYSTEM """...""" / TEMPLATE ...
        if rest.startswith('"""'):
            after = rest[3:]
            if after.rstrip().endswith('"""') and len(after.rstrip()) > 3:
                value = after.rstrip()[:-3]
            else:
                buf = [after]
                while i < len(lines) and '"""' not in lines[i]:
                    buf.append(lines[i])
                    i += 1
                if i >= len(lines):
                    raise BuildError(f"{path}: unterminated triple-quoted value for {directive}")
                buf.append(lines[i].split('"""')[0])
                i += 1
                value = "\n".join(buf)
            if directive == "SYSTEM":
                mf.system = value
            elif directive == "TEMPLATE":
                mf.template = value
            else:
                mf.unknown.append((directive, value))
            continue

        if directive == "FROM":
            mf.from_ref = _strip_quotes(rest)
        elif directive == "DRAFT":
            mf.draft_ref = _strip_quotes(rest)
        elif directive == "PARAMETER":
            kv = rest.split(None, 1)
            if len(kv) == 2:
                mf.parameters[kv[0]] = _type_parameter(kv[1])
            else:
                raise BuildError(f"{path}: malformed PARAMETER line: {raw!r}")
        elif directive == "SYSTEM":
            mf.system = _strip_quotes(rest)
        elif directive == "TEMPLATE":
            mf.template = _strip_quotes(rest)
        elif directive == "RENDERER":
            mf.renderer = _strip_quotes(rest)
        elif directive == "PARSER":
            mf.parser = _strip_quotes(rest)
        elif directive == "LICENSE":
            mf.license = _strip_quotes(rest)
        else:
            mf.unknown.append((directive, rest))
    if not mf.from_ref:
        raise BuildError(f"{path}: no FROM directive")
    return mf


def model_name_from_modelfile(path: Path) -> str:
    name = Path(path).name
    if name.endswith("-Modelfile"):
        return name[: -len("-Modelfile")]
    return Path(path).stem


# --------------------------------------------------------------------------
# Hugging Face helpers
# --------------------------------------------------------------------------

def parse_hf_ref(ref: str):
    """Parse ``hf.co/<owner>/<repo>[:<tag>[/<file>]]`` -> (repo, tag, file).

    Returns None for non-HF refs (local paths, existing Ollama model names).
    """
    if not ref:
        return None
    m = re.match(r"^(?:hf\.co|hf://|https?://huggingface\.co)/([^/:]+/[^/:]+)(?::([^/]+)(?:/(.+))?)?$", ref)
    if not m:
        return None
    return m.group(1), m.group(2), m.group(3)


def is_local_path(ref: str) -> bool:
    if parse_hf_ref(ref):
        return False
    return ref.startswith(("./", "../", "/")) or ref.endswith((".gguf", ".safetensors"))


def _hf_token() -> Optional[str]:
    return os.environ.get("HF_TOKEN") or os.environ.get("HF_HUB_TOKEN")


def hf_list_files(repo: str, revision: str = "main") -> list[str]:
    url = f"{HF_API}/{urllib.parse.quote(repo, safe='/')}?revision={urllib.parse.quote(revision)}"
    req = urllib.request.Request(url, headers={"Accept": "application/json"})
    if _hf_token():
        req.add_header("Authorization", f"Bearer {_hf_token()}")
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.load(resp)
    except (urllib.error.URLError, OSError) as exc:
        raise BuildError(f"cannot list files for HF repo {repo}: {exc}") from exc
    return [s["rfilename"] for s in data.get("siblings", [])]


def resolve_filename(repo: str, wanted: str, revision: str = "main") -> str:
    """Find ``wanted`` (a basename) among a repo's files, case-insensitively."""
    files = hf_list_files(repo, revision)
    if wanted in files:
        return wanted
    lower = {f.lower(): f for f in files}
    if wanted.lower() in lower:
        return lower[wanted.lower()]
    ggufs = [f for f in files if f.endswith(".gguf")]
    hint = ", ".join(ggufs) if ggufs else ", ".join(files)
    raise BuildError(f"{wanted!r} not found in HF repo {repo} (files: {hint})")


def download_hf_file(repo: str, filename: str, dest_dir: Path,
                     revision: str = "main") -> Path:
    """Download one HF file into ``dest_dir``; returns its local path.

    Prefers the ``hf`` CLI (auth, resume, xet); falls back to a streamed
    ``resolve`` download. Reuses a non-empty existing file.
    """
    dest = Path(dest_dir) / filename
    if dest.is_file() and dest.stat().st_size > 0:
        print(f"[download] reusing existing {dest}", flush=True)
        return dest
    dest.parent.mkdir(parents=True, exist_ok=True)
    if shutil.which("hf"):
        cmd = ["hf", "download", repo, filename, "--local-dir", str(dest_dir)]
        if revision != "main":
            cmd += ["--revision", revision]
        print(f"[download] hf download {repo} {filename}", flush=True)
        proc = subprocess.run(cmd, capture_output=True, text=True)
        if proc.returncode != 0:
            print(proc.stdout, end="")
            print(proc.stderr, end="", file=sys.stderr)
            raise BuildError(f"hf download failed for {repo}/{filename} (rc={proc.returncode})")
        if not dest.is_file():
            raise BuildError(f"hf download reported success but {dest} is missing")
        return dest

    url = HF_RESOLVE.format(repo=repo, revision=revision,
                            filename=urllib.parse.quote(filename, safe="/"))
    req = urllib.request.Request(url)
    if _hf_token():
        req.add_header("Authorization", f"Bearer {_hf_token()}")
    tmp = dest.with_suffix(dest.suffix + ".part")
    print(f"[download] {url} -> {dest}", flush=True)
    try:
        with urllib.request.urlopen(req, timeout=120) as resp, open(tmp, "wb") as out:
            total = int(resp.headers.get("Content-Length") or 0)
            done = 0
            while chunk := resp.read(CHUNK):
                out.write(chunk)
                done += len(chunk)
                if total and done % (512 * 1024 * 1024) < CHUNK:
                    print(f"[download] {done / total:.0%} ({done}/{total} bytes)", flush=True)
    except (urllib.error.URLError, OSError) as exc:
        tmp.unlink(missing_ok=True)
        raise BuildError(f"download failed for {repo}/{filename}: {exc}") from exc
    tmp.rename(dest)
    return dest


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        while chunk := fh.read(CHUNK):
            h.update(chunk)
    return h.hexdigest()


# --------------------------------------------------------------------------
# Ollama HTTP API
# --------------------------------------------------------------------------

class OllamaClient:
    def __init__(self, host: str, timeout: int = 30, api_timeout: int = 3600):
        self.host = host.rstrip("/")
        self.timeout = timeout            # metadata / blob existence
        self.api_timeout = api_timeout    # blob upload / create
        self.api_key = os.environ.get("OLLAMA_API_KEY")
        parsed = urllib.parse.urlparse(self.host)
        if parsed.scheme not in ("http", "https") or not parsed.hostname:
            raise BuildError(f"invalid OLLAMA_HOST: {self.host!r}")

    def _request(self, method: str, path: str, body: bytes | None = None,
                 headers: dict | None = None, file_path: Path | None = None,
                 timeout: int | None = None) -> tuple[int, bytes]:
        parsed = urllib.parse.urlparse(self.host)
        conn_cls = http.client.HTTPSConnection if parsed.scheme == "https" else http.client.HTTPConnection
        conn = conn_cls(parsed.hostname, parsed.port or (443 if parsed.scheme == "https" else 80),
                        timeout=timeout if timeout is not None else self.timeout)
        hdrs = dict(headers or {})
        if self.api_key:
            hdrs.setdefault("Authorization", f"Bearer {self.api_key}")
        try:
            if file_path is not None:
                # Explicit Content-Length is required: without it http.client
                # falls back to chunked encoding, which sends no body to a
                # plain Content-Length server (and the digest check fails).
                hdrs["Content-Length"] = str(file_path.stat().st_size)
                with open(file_path, "rb") as fh:
                    conn.request(method, path, body=fh, headers=hdrs)
            else:
                conn.request(method, path, body=body, headers=hdrs)
            resp = conn.getresponse()
            return resp.status, resp.read()
        except (OSError, http.client.HTTPException) as exc:
            raise OllamaError(
                f"Ollama server unreachable at {self.host} ({method} {path}): {exc}. "
                f"Is it running? Set OLLAMA_HOST / --host correctly."
            ) from exc
        finally:
            conn.close()

    def version(self) -> str:
        status, body = self._request("GET", "/api/version")
        if status != 200:
            raise OllamaError(f"GET /api/version -> HTTP {status}: {body[:200]!r}")
        return json.loads(body).get("version", "?")

    def blob_exists(self, digest: str) -> bool:
        try:
            status, _ = self._request("HEAD", f"/api/blobs/{digest}")
        except OllamaError:
            raise
        if status == 200:
            return True
        if status == 404:
            return False
        raise OllamaError(f"HEAD /api/blobs/{digest} -> HTTP {status}")

    def upload_blob(self, path: Path) -> str:
        """Upload a file once (skipped if the server already has its digest)."""
        digest = f"sha256:{sha256_file(path)}"
        if self.blob_exists(digest):
            print(f"[upload] blob already on server: {digest}", flush=True)
            return digest
        print(f"[upload] {path} ({path.stat().st_size} bytes) -> {digest}", flush=True)
        status, body = self._request(
            "POST", f"/api/blobs/{digest}", file_path=path,
            headers={"Content-Type": "application/octet-stream"},
            timeout=self.api_timeout)
        if status not in (200, 201):
            raise OllamaError(f"POST /api/blobs/{digest} -> HTTP {status}: {body[:200]!r}")
        return digest

    def create(self, payload: dict) -> None:
        body = json.dumps(payload).encode()
        conn_cls = http.client.HTTPSConnection if urllib.parse.urlparse(self.host).scheme == "https" else http.client.HTTPConnection
        parsed = urllib.parse.urlparse(self.host)
        conn = conn_cls(parsed.hostname, parsed.port or (443 if parsed.scheme == "https" else 80),
                        timeout=self.api_timeout)
        hdrs = {"Content-Type": "application/json"}
        if self.api_key:
            hdrs["Authorization"] = f"Bearer {self.api_key}"
        try:
            conn.request("POST", "/api/create", body=body, headers=hdrs)
            resp = conn.getresponse()
            if resp.status != 200:
                raise OllamaError(f"POST /api/create -> HTTP {resp.status}: {resp.read()[:300]!r}")
            for line in resp:
                line = line.strip()
                if not line:
                    continue
                event = json.loads(line)
                if event.get("error"):
                    raise OllamaError(f"create failed: {event['error']}")
                total, done = event.get("total"), event.get("completed")
                if total and done is not None:
                    print(f"[create] {event.get('status', '')} {done / total:.0%}", flush=True)
                elif event.get("status"):
                    print(f"[create] {event['status']}", flush=True)
        except OllamaError:
            raise
        except (OSError, http.client.HTTPException) as exc:
            raise OllamaError(f"POST /api/create failed: {exc}") from exc
        finally:
            conn.close()

    def show(self, model: str) -> None:
        status, body = self._request("POST", "/api/show",
                                     body=json.dumps({"name": model}).encode(),
                                     headers={"Content-Type": "application/json"})
        if status != 200:
            raise OllamaError(f"POST /api/show {model} -> HTTP {status}: {body[:200]!r}")

    def tag_names(self) -> list[str]:
        status, body = self._request("GET", "/api/tags")
        if status != 200:
            raise OllamaError(f"GET /api/tags -> HTTP {status}: {body[:200]!r}")
        return [m.get("name", "") for m in json.loads(body).get("models", [])]

    def delete(self, model: str) -> None:
        status, body = self._request("DELETE", "/api/delete",
                                     body=json.dumps({"model": model}).encode(),
                                     headers={"Content-Type": "application/json"})
        if status != 200:
            raise OllamaError(f"DELETE /api/delete {model} -> HTTP {status}: {body[:200]!r}")


# --------------------------------------------------------------------------
# Build orchestration
# --------------------------------------------------------------------------

@dataclass
class CleanupTracker:
    downloaded: list[Path] = field(default_factory=list)  # created this run
    temp_dir: Optional[Path] = None                       # mkdtemp we own

    def note_download(self, path: Path, existed_before: bool):
        if not existed_before:
            self.downloaded.append(Path(path))

    def clean(self) -> None:
        for path in self.downloaded:
            try:
                path.unlink(missing_ok=True)
                print(f"[cleanup] removed {path}", flush=True)
            except OSError as exc:
                print(f"[cleanup] could not remove {path}: {exc}", file=sys.stderr)
        self.downloaded.clear()
        if self.temp_dir is not None:
            try:
                self.temp_dir.rmdir()  # only succeeds when empty
            except OSError:
                pass
            self.temp_dir = None


def _resolve_draft(mf: Modelfile, args, workdir: Path, tracker: CleanupTracker) -> Optional[Path]:
    """Return a local path to the DRAFT file, downloading it if needed."""
    ref = args.draft_file or mf.draft_ref
    if not ref:
        return None
    # Explicit local file: use as-is, never delete it.
    if Path(ref).is_file():
        print(f"[draft] using local file {ref}", flush=True)
        return Path(ref)
    if parse_hf_ref(ref):
        _, _, filename = parse_hf_ref(ref)
        if not filename:
            raise BuildError(f"DRAFT hf.co ref has no file: {ref!r}")
        repo = args.draft_repo or parse_hf_ref(ref)[0]
        resolved = resolve_filename(repo, Path(filename).name, args.revision)
        dest = workdir / resolved
        existed = dest.is_file() and dest.stat().st_size > 0
        path = download_hf_file(repo, resolved, workdir, args.revision)
        tracker.note_download(path, existed)
        return path
    # Bare filename / relative path: download from the FROM repo by basename.
    repo = args.draft_repo
    if not repo and mf.from_ref:
        parsed = parse_hf_ref(mf.from_ref)
        if parsed:
            repo = parsed[0]
    if not repo:
        raise BuildError(
            f"DRAFT {ref!r} is not a local file and no HF repo is known: "
            f"set --draft-repo, --draft-file, or make FROM an hf.co ref")
    resolved = resolve_filename(repo, Path(ref).name, args.revision)
    dest = workdir / resolved
    existed = dest.is_file() and dest.stat().st_size > 0
    path = download_hf_file(repo, resolved, workdir, args.revision)
    tracker.note_download(path, existed)
    return path


def _resolve_local_from(mf: Modelfile, workdir: Path, tracker: CleanupTracker) -> Optional[Path]:
    """Download a local-path FROM GGUF (hf.co / existing-model FROM needs none)."""
    ref = mf.from_ref
    if not ref or parse_hf_ref(ref) or not is_local_path(ref):
        return None
    if Path(ref).is_file():
        print(f"[from] using local file {ref}", flush=True)
        return Path(ref)
    # Local path that does not exist: try the FROM repo's file for this basename.
    parsed = parse_hf_ref(ref)  # noqa: F841 - kept for clarity, ref is local
    raise BuildError(
        f"FROM {ref!r} is a local path but the file does not exist "
        f"(looked relative to {os.getcwd()}); download it first or use an hf.co FROM")


def build_payload(mf: Modelfile, name: str, client: OllamaClient,
                  from_path: Optional[Path], draft_path: Optional[Path]) -> dict:
    payload: dict = {"model": name, "stream": True}
    if from_path is not None:
        payload["files"] = {from_path.name: client.upload_blob(from_path)}
    else:
        payload["from"] = mf.from_ref
    if draft_path is not None:
        payload["draft_files"] = {draft_path.name: client.upload_blob(draft_path)}
    if mf.parameters:
        payload["parameters"] = mf.parameters
    if mf.system:
        payload["system"] = mf.system
    if mf.template:
        payload["template"] = mf.template
    if mf.renderer:
        payload["renderer"] = mf.renderer
    if mf.parser:
        payload["parser"] = mf.parser
    if mf.license:
        payload["license"] = mf.license
    for directive, rest in mf.unknown:
        print(f"[warn] {directive} {rest} not mapped by the Ollama API; dropped in API mode",
              file=sys.stderr)
    return payload


def create_via_cli(mf: Modelfile, name: str, workdir: Path, tracker: CleanupTracker,
                   draft_path: Optional[Path], from_path: Optional[Path],
                   args) -> None:
    if shutil.which("ollama") is None:
        raise BuildError("ollama binary not found in PATH (--mode cli)")
    # Copy the Modelfile into the workdir so relative DRAFT/FROM paths
    # resolve against the downloaded files there, not the caller's cwd.
    work_modelfile = workdir / f"{name}-Modelfile"
    shutil.copyfile(mf.path, work_modelfile)
    env = dict(os.environ)
    if args.host:
        env["OLLAMA_HOST"] = args.host
    print(f"[cli] ollama create {name} -f {work_modelfile} (cwd={workdir})", flush=True)
    proc = subprocess.run(["ollama", "create", name, "-f", str(work_modelfile)],
                          cwd=workdir, env=env, timeout=args.api_timeout)
    if proc.returncode != 0:
        raise BuildError(f"ollama create {name} failed (rc={proc.returncode})")
    proc = subprocess.run(["ollama", "show", name], capture_output=True, text=True, env=env)
    if proc.returncode != 0:
        raise BuildError(f"ollama show {name} failed after create: {proc.stderr.strip()}")


def delete_model(name: str, client: Optional[OllamaClient], mode: str, args) -> None:
    if mode == "cli":
        proc = subprocess.run(["ollama", "rm", name], capture_output=True, text=True,
                              env={**os.environ, **({"OLLAMA_HOST": args.host} if args.host else {})})
        if proc.returncode != 0:
            raise BuildError(f"ollama rm {name} failed: {proc.stderr.strip()}")
    else:
        client.delete(name)  # type: ignore[union-attr]
    print(f"[cleanup] deleted Ollama model {name}", flush=True)


def process_modelfile(modelfile: Path, name: str, args) -> None:
    mf = parse_modelfile(modelfile)
    print(f"=== {modelfile} -> {name} (FROM {mf.from_ref} DRAFT {mf.draft_ref or '-'}) ===", flush=True)

    if args.workdir:
        workdir = Path(args.workdir)
        workdir.mkdir(parents=True, exist_ok=True)
        tracker = CleanupTracker()
    else:
        workdir = Path(tempfile.mkdtemp(prefix=f"mtp-{name}-"))
        tracker = CleanupTracker(temp_dir=workdir)
    print(f"[workdir] {workdir}", flush=True)

    client: Optional[OllamaClient] = None
    if args.mode == "api" or (args.mode == "auto" and _is_remote(args.host)):
        mode = "api"
        client = OllamaClient(args.host, timeout=30, api_timeout=args.api_timeout)
        print(f"[preflight] Ollama {client.host} version {client.version()}", flush=True)
    elif args.mode == "cli" or shutil.which("ollama"):
        mode = "cli"
        proc = subprocess.run(["ollama", "--version"], capture_output=True, text=True)
        if proc.returncode != 0:
            raise BuildError(f"ollama --version failed: {proc.stderr.strip()}")
        print(f"[preflight] {proc.stdout.strip()}", flush=True)
    else:
        mode = "api"
        client = OllamaClient(args.host, timeout=30, api_timeout=args.api_timeout)
        print(f"[preflight] Ollama {client.host} version {client.version()}", flush=True)

    created = False
    try:
        draft_path = _resolve_draft(mf, args, workdir, tracker)
        from_path = _resolve_local_from(mf, workdir, tracker)
        if mode == "cli":
            create_via_cli(mf, name, workdir, tracker, draft_path, from_path, args)
        else:
            assert client is not None
            client.create(build_payload(mf, name, client, from_path, draft_path))
            if not args.no_verify:
                client.show(name)
                print(f"[verify] {name} present on {args.host}", flush=True)
        created = True
        print(f"[ok] created {name}", flush=True)
    except BaseException:
        if created:
            pass  # create succeeded; leave the model unless --delete-model
        if args.cleanup_downloads:
            tracker.clean()
        raise
    else:
        if args.delete_model:
            delete_model(name, client, mode, args)
        if args.cleanup_downloads:
            tracker.clean()
        else:
            print(f"[keep] downloads kept in {workdir}", flush=True)


def _is_remote(host: str) -> bool:
    hostname = urllib.parse.urlparse(host).hostname or ""
    return hostname not in ("localhost", "127.0.0.1", "::1")


def _dry_run(modelfile: Path, name: str, args) -> None:
    mf = parse_modelfile(modelfile)
    print(f"=== DRY RUN {modelfile} -> {name} ===")
    print(f"  FROM:  {mf.from_ref}")
    print(f"  DRAFT: {mf.draft_ref or '-'}")
    if mf.draft_ref and not Path(mf.draft_ref).is_file():
        repo = args.draft_repo
        if not repo and mf.from_ref:
            parsed = parse_hf_ref(mf.from_ref)
            if parsed:
                repo = parsed[0]
        if repo:
            print(f"  would download DRAFT {Path(mf.draft_ref).name} from HF repo {repo} "
                  f"({resolve_filename(repo, Path(mf.draft_ref).name, args.revision)})")
        else:
            print("  DRAFT source unknown (no hf.co FROM / --draft-repo)")
    print(f"  parameters: {mf.parameters or '-'}  system: {bool(mf.system)} template: {bool(mf.template)}")
    print(f"  mode: {args.mode}  host: {args.host}  delete_model: {args.delete_model}  "
          f"cleanup_downloads: {args.cleanup_downloads}")


def main(argv: Iterable[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Download MTP/DRAFT draft GGUFs, create Ollama models "
                    "named from their Modelfiles, upload to Ollama, clean up downloads.")
    parser.add_argument("modelfiles", nargs="*", type=Path,
                        help="Modelfiles (default: *-Modelfile in cwd, else next to this script)")
    parser.add_argument("--name", help="Ollama model name (single Modelfile only; "
                                       "default: filename minus '-Modelfile')")
    parser.add_argument("--host", default=os.environ.get("OLLAMA_HOST", "http://localhost:11434"),
                        help="Ollama base URL (default: $OLLAMA_HOST or http://localhost:11434)")
    parser.add_argument("--mode", choices=["auto", "api", "cli"], default="auto",
                        help="auto: API for remote hosts, CLI when an ollama binary is present")
    parser.add_argument("--draft-repo", help="HF repo holding DRAFT files (default: the FROM repo)")
    parser.add_argument("--draft-file", help="Local path or hf.co ref overriding the Modelfile DRAFT")
    parser.add_argument("--revision", default="main", help="HF revision for downloads (default: main)")
    parser.add_argument("--workdir", type=Path, help="Persistent download directory "
                                                     "(default: a fresh temp dir per model)")
    parser.add_argument("--api-timeout", type=int, default=3600,
                        help="Timeout in seconds for blob upload / create (default: 3600)")
    parser.add_argument("--cleanup-downloads", dest="cleanup_downloads", action="store_true",
                        default=True, help="Delete downloaded GGUFs after the build (default)")
    parser.add_argument("--keep-downloads", dest="cleanup_downloads", action="store_false",
                        help="Keep downloaded GGUFs in the workdir")
    parser.add_argument("--delete-model", action="store_true",
                        help="Also DELETE the Ollama model after successful verification "
                             "(ephemeral builds; by default the model is kept)")
    parser.add_argument("--no-verify", action="store_true", help="Skip POST /api/show after create")
    parser.add_argument("--fail-fast", action="store_true", help="Stop at the first failed model")
    parser.add_argument("--dry-run", action="store_true",
                        help="Parse + resolve HF files only; download/upload nothing")
    args = parser.parse_args(argv)

    modelfiles = list(args.modelfiles)
    if not modelfiles:
        modelfiles = sorted(Path.cwd().glob("*-Modelfile"))
        if not modelfiles:
            modelfiles = sorted(Path(__file__).resolve().parent.glob("*-Modelfile"))
    if not modelfiles:
        parser.error("no *-Modelfile files found (pass Modelfiles explicitly)")
    for p in modelfiles:
        if not p.is_file():
            parser.error(f"not a file: {p}")
    if args.name and len(modelfiles) != 1:
        parser.error("--name requires exactly one Modelfile")

    failures = 0
    for modelfile in modelfiles:
        name = args.name or model_name_from_modelfile(modelfile)
        try:
            if args.dry_run:
                _dry_run(modelfile, name, args)
            else:
                process_modelfile(modelfile, name, args)
        except Exception as exc:  # per-model isolation; summary + exit code at end
            failures += 1
            print(f"[FAIL] {modelfile} -> {name}: {exc}", file=sys.stderr)
            if args.fail_fast:
                break
    print(f"Done: {len(modelfiles) - failures} succeeded, {failures} failed")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
