#!/usr/bin/env bash
# ---------------------------------------------------------------------------
# Generate and store the Ollama API key used to authenticate OpenCode through
# nginx. Nothing secret is ever committed to GitHub - everything lives on-host
# outside of git.
#
# How it works:
#   * A random key is generated once (stored at /etc/nginx/secrets/ollama_api_key).
#   * The committed TEMPLATE nginx/conf.d/apikey.conf contains a placeholder token
#     ("REPLACE_ME_WITH_GENERATED_KEY"). We deploy that template to the live path
#     (/etc/nginx/conf.d/apikey.conf) and substitute the real key in place, so the
#     value is embedded directly into nginx's config and never touches an env var.
#   * The same key is exported for OpenCode via an environment drop-in.
#
# Requires: sudo for writing system paths; openssl for key generation.
# Run:  sudo ./setup_ollama_secrets.sh
# Then reload nginx so it picks up the new vhost + embedded key:
#  sudo systemctl daemon-reload && sudo systemctl reload nginx
# ---------------------------------------------------------------------------
set -euo pipefail

SECRET_DIR="/etc/nginx/secrets"
KEY_FILE="${SECRET_DIR}/ollama_api_key"
ENV_FILE="${OLLAMA_ENV_FILE:-/etc/environment.d/ollama.conf}"
DEPLOYED_CONF="${NGINX_DEPLOYED_CONF:-/etc/nginx/conf.d/apikey.conf}"

if [[ ${EUID:-$(id -u)} -ne 0 ]]; then
  echo "This script must run as root (writes to /etc)." >&2
  exit 1
fi

mkdir -p "$SECRET_DIR" "$(dirname "$ENV_FILE")" "$(dirname "$DEPLOYED_CONF")"

# Generate a random key only if one does not already exist.
if [[ ! -f "$KEY_FILE" ]]; then
  if command -v openssl >/dev/null 2>&1; then
    openssl rand -base64 48 | tr -d '\n' > "$KEY_FILE"
  else
    head -c 48 /dev/urandom | base64 | tr -d '\n' > "$KEY_FILE"
  fi
fi
chmod 600 "$KEY_FILE"

# Embed the real key into the deployed nginx config by replacing the placeholder
# token in the committed template. This keeps secrets out of git while giving
# nginx a value it can read directly at parse time (no env var needed).
#
# We use awk instead of sed for substitution because the generated key is base64
# and may contain characters (/ + =) that would break a delimiter-based tool like
# sed. awk's gsub with the replacement passed via -v treats those literally, so
# any base64 value embeds cleanly. Without this, a slash inside the key truncates
# the match and leaves the deployed config empty -> nothing listening on :80.
TEMPLATE="$(git rev-parse --show-toplevel 2>/dev/null)/nginx/conf.d/apikey.conf"
[[ -f "$TEMPLATE" ]] || TEMPLATE="./nginx/conf.d/apikey.conf"

if [[ -f "$TEMPLATE" ]]; then
  KEY_VAL="$(cat "$KEY_FILE")"
  awk -v k="$KEY_VAL" '{gsub("REPLACE_ME_WITH_GENERATED_KEY",k); print}' "$TEMPLATE" > "$DEPLOYED_CONF"
else
  echo "WARNING: could not find the template file; writing $DEPLOYED_CONF empty." >&2
  : > "$DEPLOYED_CONF"
fi
chmod 644 "$DEPLOYED_CONF"

# Expose the key for OpenCode via an environment drop-in.
printf 'OLLAMA_API_KEY=%s\n' "$(cat "$KEY_FILE")" > "$ENV_FILE"
chmod 644 "$ENV_FILE"

echo "Ollama API key ready."
echo "  Raw secret     : ${KEY_FILE}"
echo "  deployed conf   : ${DEPLOYED_CONF}   (real key embedded)"
echo "  env dropin       : ${ENV_FILE}         (for OpenCode)"
echo ""
echo "Next steps:"
echo "  sudo systemctl daemon-reload && sudo systemctl reload nginx"
echo "  Ensure OLLAMA_API_KEY is exported in your shell/OpenCode launch context,"
echo "  e.g. export OLLAMA_API_KEY=\$(grep -oP '(?<=OLLAMA_API_KEY=).+' \"${ENV_FILE}\")"
