#!/usr/bin/env python3
"""Offline tests for build_mtp_models.py (mock Ollama server + mocked HF)."""

import hashlib
import importlib.util
import json
import sys
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

SPEC = importlib.util.spec_from_file_location(
    "build_mtp_models", Path(__file__).resolve().parent / "build_mtp_models.py")
bm = importlib.util.module_from_spec(SPEC)
sys.modules["build_mtp_models"] = bm
SPEC.loader.exec_module(bm)

MODEFILE = """\
FROM hf.co/fermentedDairy/Muse-Glimmer-1.5-30B-GGUF-Text-Only-MTP:UD-Q4_K_XL
DRAFT ./dflash-Muse-Glimmer-1.5-30B-Q4_K_M.gguf
PARAMETER temperature 1.0
PARAMETER num_ctx 131072
PARAMETER draft_num_predict 4
SYSTEM \"\"\"Reasoning strength: high\"\"\"
"""


class ParseTests(unittest.TestCase):
    def test_parse_example_and_name(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "muse-glimmer1.5-30B-Modelfile"
            p.write_text(MODEFILE)
            mf = bm.parse_modelfile(p)
            self.assertEqual(mf.from_ref,
                             "hf.co/fermentedDairy/Muse-Glimmer-1.5-30B-GGUF-Text-Only-MTP:UD-Q4_K_XL")
            self.assertEqual(mf.draft_ref, "./dflash-Muse-Glimmer-1.5-30B-Q4_K_M.gguf")
            self.assertEqual(mf.parameters, {"temperature": 1.0, "num_ctx": 131072, "draft_num_predict": 4})
            self.assertEqual(mf.system, "Reasoning strength: high")
            self.assertEqual(bm.model_name_from_modelfile(p), "muse-glimmer1.5-30B")

    def test_parse_hf_ref(self):
        self.assertEqual(
            bm.parse_hf_ref("hf.co/owner/repo:UD-Q4_K_XL"),
            ("owner/repo", "UD-Q4_K_XL", None))
        self.assertEqual(bm.parse_hf_ref("hf.co/owner/repo:tag/file.gguf"),
                         ("owner/repo", "tag", "file.gguf"))
        self.assertIsNone(bm.parse_hf_ref("./local.gguf"))
        self.assertIsNone(bm.parse_hf_ref("fd-qwen3-coder-30b-base"))
        self.assertTrue(bm.is_local_path("./x.gguf"))
        self.assertFalse(bm.is_local_path("hf.co/owner/repo:Q4_K_M"))

    def test_resolve_filename(self):
        bm.hf_list_files = lambda repo, revision="main": [
            "README.md", "Muse-Glimmer-1.5-30B-UD-Q4_K_XL.gguf",
            "dflash-Muse-Glimmer-1.5-30B-Q4_K_M.gguf"]
        self.assertEqual(
            bm.resolve_filename("x/y", "dflash-Muse-Glimmer-1.5-30B-Q4_K_M.gguf"),
            "dflash-Muse-Glimmer-1.5-30B-Q4_K_M.gguf")
        with self.assertRaises(bm.BuildError):
            bm.resolve_filename("x/y", "missing-Q8_0.gguf")


class MockOllama:
    def __init__(self, fail_create=False):
        self.blobs = {}          # digest -> bytes
        self.created = []        # payloads
        self.deleted = []
        self.fail_create = fail_create
        outer = self

        class Handler(BaseHTTPRequestHandler):
            def log_message(self, *a): pass
            def _json(self, status, obj):
                body = json.dumps(obj).encode()
                self.send_response(status)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers(); self.wfile.write(body)
            def do_GET(self):
                if self.path == "/api/version":
                    self._json(200, {"version": "test-1"})
                elif self.path == "/api/tags":
                    self._json(200, {"models": [{"name": n} for n in outer.created]})
                else:
                    self._json(404, {"error": "not found"})
            def do_HEAD(self):
                digest = self.path.split("/api/blobs/")[-1]
                self.send_response(200 if digest in outer.blobs else 404)
                self.end_headers()
            def do_POST(self):
                length = int(self.headers.get("Content-Length") or 0)
                body = self.rfile.read(length)
                if self.path.startswith("/api/blobs/"):
                    digest = self.path.split("/api/blobs/")[-1]
                    if hashlib.sha256(body).hexdigest() != digest.split(":", 1)[1]:
                        self._json(400, {"error": "digest mismatch"}); return
                    outer.blobs[digest] = body
                    self.send_response(201); self.end_headers(); return
                if self.path == "/api/create":
                    payload = json.loads(body)
                    outer.created.append(payload)
                    if outer.fail_create:
                        self._json(200, {"status": "pulling"}); return
                    # NDJSON stream
                    self.send_response(200)
                    self.send_header("Content-Type", "application/x-ndjson")
                    self.end_headers()
                    self.wfile.write(b'{"status":"pulling"}\n{"status":"success"}\n')
                    self.wfile.flush(); return
                if self.path == "/api/show":
                    name = json.loads(body).get("name")
                    if any(p["model"] == name for p in outer.created):
                        self._json(200, {"model": name}); return
                    self._json(404, {"error": "not found"}); return
                self._json(404, {"error": "not found"})
            def do_DELETE(self):
                payload = json.loads(self.rfile.read(int(self.headers.get("Content-Length") or 0)))
                outer.deleted.append(payload["model"])
                self._json(200, {"status": "success"})

        self.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)

    def __enter__(self):
        self.thread.start()
        self.host = f"http://127.0.0.1:{self.server.server_address[1]}"
        return self

    def __exit__(self, *a):
        self.server.shutdown()


def _args(**over):
    base = dict(mode="api", host="", draft_repo=None, draft_file=None, revision="main",
                workdir=None, api_timeout=60, cleanup_downloads=True, delete_model=False,
                no_verify=False)
    base.update(over)
    return type("Args", (), base)()


class ApiFlowTests(unittest.TestCase):
    def setUp(self):
        self._orig_list, self._orig_dl = bm.hf_list_files, bm.download_hf_file
        bm.hf_list_files = lambda repo, revision="main": [
            "Muse-Glimmer-1.5-30B-UD-Q4_K_XL.gguf",
            "dflash-Muse-Glimmer-1.5-30B-Q4_K_M.gguf"]
        self.downloaded_paths = []

        def fake_download(repo, filename, dest_dir, revision="main"):
            dest = Path(dest_dir) / filename
            dest.write_bytes(b"FAKE-DRAFT-BYTES")
            self.downloaded_paths.append(dest)
            return dest
        bm.download_hf_file = fake_download

    def tearDown(self):
        bm.hf_list_files, bm.download_hf_file = self._orig_list, self._orig_dl

    def _modelfile(self, td):
        p = Path(td) / "muse-glimmer1.5-30B-Modelfile"
        p.write_text(MODEFILE)
        return p

    def test_create_uploads_draft_blob_and_cleans_download_keeps_model(self):
        with tempfile.TemporaryDirectory() as td, MockOllama() as srv:
            bm.process_modelfile(self._modelfile(td), "muse-glimmer1.5-30B",
                                 _args(host=srv.host))
            self.assertEqual(len(srv.created), 1)
            payload = srv.created[0]
            self.assertEqual(payload["from"],
                             "hf.co/fermentedDairy/Muse-Glimmer-1.5-30B-GGUF-Text-Only-MTP:UD-Q4_K_XL")
            digest = "sha256:" + hashlib.sha256(b"FAKE-DRAFT-BYTES").hexdigest()
            self.assertEqual(payload["draft_files"],
                             {"dflash-Muse-Glimmer-1.5-30B-Q4_K_M.gguf": digest})
            self.assertEqual(payload["parameters"]["num_ctx"], 131072)
            self.assertIn(digest, srv.blobs)
            self.assertEqual(srv.deleted, [])  # model kept by default
            self.assertTrue(all(not p.exists() for p in self.downloaded_paths))

    def test_delete_model_flag_deletes_after_verify(self):
        with tempfile.TemporaryDirectory() as td, MockOllama() as srv:
            bm.process_modelfile(self._modelfile(td), "muse-glimmer1.5-30B",
                                 _args(host=srv.host, delete_model=True))
            self.assertEqual(srv.deleted, ["muse-glimmer1.5-30B"])
            self.assertTrue(all(not p.exists() for p in self.downloaded_paths))

    def test_unreachable_server_fails_before_download(self):
        with tempfile.TemporaryDirectory() as td:
            with self.assertRaises(bm.OllamaError):
                bm.process_modelfile(self._modelfile(td), "muse-glimmer1.5-30B",
                                     _args(host="http://127.0.0.1:1"))
            self.assertEqual(self.downloaded_paths, [])


if __name__ == "__main__":
    unittest.main()
