# Securing Ollama behind nginx with API-key auth

Ollama normally talks on port `11434`. This setup puts nginx in front of it and
requires an API key before any traffic reaches Ollama. The architecture:

```
OpenCode ──(X-API-Key header)──▶ nginx (:80) ──▶ Ollama (127.0.0.1:11434, loopback only)
```

- **Ollama** binds to `127.0.0.1` only — never reachable directly on the network.
  See `ollama/Tuning/Intel_gpu_tuning` (`OLLAMA_HOST=127.0.0.1`).
- **nginx** rejects requests without a valid `X-API-Key` header with `401`.
- The secret key lives **outside this repo**, so nothing sensitive is committed to GitHub.

## Deploy

Run once as root on the host that runs nginx + Ollama:

```bash
sudo ./setup_ollama_secrets.sh
```

This generates a random key and writes these files outside git:

| File | Purpose |
|------|---------|
| `/etc/nginx/secrets/ollama_api_key` | Raw secret (mode 600) |
| `/etc/environment.d/ollama.conf` | Exports `OLLAMA_API_KEY` for OpenCode |
| `/etc/systemd/system/nginx.service.d/env.conf` | Makes `$OLLAMA_API_KEY` available to nginx's own process at runtime |

The key is never hardcoded in this repo. `nginx/conf.d/apikey.conf` compares the incoming `X-API-Key` header against the env-provided `$OLLAMA_API_KEY`, which nginx reads from its systemd service environment — no fragile external include needed.

Then reload systemd + nginx so it picks up the new env var and vhost:

```bash
sudo systemctl daemon-reload && sudo systemctl reload nginx
```

## Configure OpenCode

OpenCode reads the key from an environment variable, keeping the JSON clean:

```json
"options": {
  "baseURL": "${OLLAMA_BASE_URL:-http://localhost:80/v1}",
  "apiKey": "${OLLAMA_API_KEY}"
}
```

Make sure `OLLAMA_API_KEY` is exported wherever OpenCode launches, e.g.:

```bash
export OLLAMA_API_KEY="$(grep -oP '(?<=OLLAMA_API_KEY=).+' /etc/environment.d/ollama.conf)"
export OLLAMA_BASE_URL="http://localhost:80/v1"   # override if nginx listens elsewhere
```

> **Note:** verify your OpenCode build interpolates `${VAR}` in `opencode.json`.
> If not, write the generated key into `opencode.json` after running
> `setup_ollama_secrets.sh` instead (the script prints the exact value).
