#!/usr/bin/env bash
# ---------------------------------------------------------------------------
# Generate and store the Ollama API key used to authenticate OpenCode through
# nginx. Nothing secret is ever committed to GitHub - everything lives on-host
# outside of git.
#
#   Secret file      : /etc/nginx/secrets/ollama_api_key        (the raw key)
#   Env drop-in       : /etc/environment.d/ollama.conf           (OLLAMA_API_KEY)
#   nginx service env : /etc/systemd/system/nginx.service.d/env.conf
#                       (so nginx's process can read $OLLAMA_API_KEY at runtime)
#
# Requires: sudo for writing system paths; openssl for key generation.
# Run:  sudo ./setup_ollama_secrets.sh
# Then reload systemd + nginx so it picks up the new env var + vhost:
#  sudo systemctl daemon-reload && sudo systemctl reload nginx
# ---------------------------------------------------------------------------
set -euo pipefail

SECRET_DIR="/etc/nginx/secrets"
KEY_FILE="${SECRET_DIR}/ollama_api_key"
ENV_FILE="${OLLAMA_ENV_FILE:-/etc/environment.d/ollama.conf}"
NGINX_ENVDROPIN="/etc/systemd/system/nginx.service.d/env.conf"

if [[ ${EUID:-$(id -u)} -ne 0 ]]; then
  echo "This script must run as root (writes to /etc)." >&2
  exit 1
fi

mkdir -p "$SECRET_DIR" "$(dirname "$ENV_FILE")"

if [[ ! -f "$KEY_FILE" ]]; then
  if command -v openssl >/dev/null 2>&1; then
    openssl rand -base64 48 | tr -d '\n' > "$KEY_FILE"
  else
    head -c 48 /dev/urandom | base64 | tr -d '\n' > "$KEY_FILE"
  fi
fi

chmod 600 "$KEY_FILE"

# Expose the key for OpenCode via an environment drop-in.
printf 'OLLAMA_API_KEY=%s\n' "$(cat "$KEY_FILE")" > "$ENV_FILE"
chmod 644 "$ENV_FILE"

# Make the key available to nginx's own process so $OLLAMA_API_KEY resolves at
# runtime (used by apikey.conf's map). A systemd drop-in survives service
# restarts and keeps the value out of git.
mkdir -p "$(dirname "$NGINX_ENVDROPIN")"
printf '[Service]\nEnvironment="OLLAMA_API_KEY=%s"\n' "$(cat "$KEY_FILE")" > "$NGINX_ENVDROPIN"
chmod 644 "$NGINX_ENVDROPIN"

echo "Ollama API key ready."
echo "  Raw secret   : ${KEY_FILE}"
echo "  env dropin    : ${ENV_FILE}        (for OpenCode)"
echo "  nginx service : ${NGINX_ENVDROPIN}  (so nginx can read \$OLLAMA_API_KEY)"
echo ""
echo "Next steps:"
echo "  sudo systemctl daemon-reload && sudo systemctl reload nginx"
echo "  Ensure OLLAMA_API_KEY is exported in your shell/OpenCode launch context,"
echo "  e.g. export OLLAMA_API_KEY=\$(grep -oP '(?<=OLLAMA_API_KEY=).+' \"${ENV_FILE}\")"
