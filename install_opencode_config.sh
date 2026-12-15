#!/usr/bin/env bash
# ---------------------------------------------------------------------------
# Install the OpenCode config from this repo into the live OpenCode config
# folder (~/.config/opencode), REPLACING whatever config is already there.
#
# How it works:
#   * Two configs are shipped in this repo under opencode/:
#       - opencode_local.json    for local-only use (server block absent; binds loopback)
#       - opencode_remote.json   for LAN/WAN access (adds server.port / hostname / cors)
#   * On run you are asked which one to install; the chosen file is copied over
#     ~/.config/opencode/opencode.json (created if missing).
#   * The copy goes through a temp file + atomic rename, so a failure mid-run
#     can never leave you with a truncated/empty live config.
#   * If jq is available, the source is validated as JSON first, so a broken
#     file in the repo never replaces a working config.
#
# Overrides (env vars):
#   OPENCODE_SRC   explicit path to the source config (skips the prompt)
#   OPENCODE_DEST  path to the installed config (default: ~/.config/opencode/opencode.json)
#
# Prompt selection (only used when OPENCODE_SRC is not set):
#   local -> ./opencode/opencode_local.json
#   remote-> ./opencode/opencode_remote.json
#
# Run:  ./install_opencode_config.sh
# ---------------------------------------------------------------------------
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

CONFIG_DIR="${XDG_CONFIG_HOME:-$HOME/.config}/opencode"
DEST="${OPENCODE_DEST:-${CONFIG_DIR}/opencode.json}"

# Resolve which config to install. OPENCODE_SRC short-circuits everything and is
# honoured verbatim so callers can point at any file (local, remote, or custom).
if [[ -n "${OPENCODE_SRC:-}" ]]; then
  SOURCE="$OPENCODE_SRC"
else
  # Local vs remote prompt. Defaults to "local" when stdin isn't a TTY (e.g. CI)
  # or when the user just presses Enter, since local-only is the safe default.
  SRC_LOCAL="${SCRIPT_DIR}/opencode/opencode_local.json"
  SRC_REMOTE="${SCRIPT_DIR}/opencode/opencode_remote.json"
  if [[ ! -f "$SRC_LOCAL" || ! -f "$SRC_REMOTE" ]]; then
    echo "Both opencode/opencode_local.json and opencode/opencode_remote.json must exist." >&2
    exit 1
  fi
  read -r -p "Install LOCAL or REMOTE config? [L/r]: " choice
  case "$choice" in
    r|R|remote) SOURCE="$SRC_REMOTE" ;;
    *)          SOURCE="$SRC_LOCAL"  ;;
  esac
fi

if [[ ! -f "$SOURCE" ]]; then
  echo "Source config not found: $SOURCE" >&2
  exit 1
fi

mkdir -p "$CONFIG_DIR"

# Sanity-check the source before touching the live config (only if jq exists).
if command -v jq >/dev/null 2>&1; then
  if ! jq empty "$SOURCE" >/dev/null 2>&1; then
    echo "Refusing to install: $SOURCE is not valid JSON." >&2
    exit 1
  fi
fi

# Atomic replace: write next to the destination, then rename over it.
cp -f "$SOURCE" "${DEST}.tmp.$$" && mv -f "${DEST}.tmp.$$" "$DEST"
chmod 644 "$DEST"

echo "Installed OpenCode config:"
echo "  from : $SOURCE"
echo "  to   : $DEST"