#!/usr/bin/env bash
# ---------------------------------------------------------------------------
# Install the OpenCode config from this repo into the live OpenCode config
# folder (~/.config/opencode), REPLACING whatever config is already there.
#
# How it works:
#   * The committed source of truth is opencode/opencode_local.json in this repo.
#   * It is copied over ~/.config/opencode/opencode.json (created if missing).
#   * The copy goes through a temp file + atomic rename, so a failure mid-run
#     can never leave you with a truncated/empty live config.
#   * If jq is available, the source is validated as JSON first, so a broken
#     file in the repo never replaces a working config.
#
# Overrides (env vars):
#   OPENCODE_SRC   path to the source config   (default: ./opencode/opencode_local.json)
#   OPENCODE_DEST  path to the installed config (default: ~/.config/opencode/opencode.json)
#
# Run:  ./install_opencode_config.sh
# ---------------------------------------------------------------------------
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

SOURCE="${OPENCODE_SRC:-${SCRIPT_DIR}/opencode/opencode_local.json}"
CONFIG_DIR="${XDG_CONFIG_HOME:-$HOME/.config}/opencode"
DEST="${OPENCODE_DEST:-${CONFIG_DIR}/opencode.json}"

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