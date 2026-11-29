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
| `/etc/nginx/conf.d/apikey.conf` | Deployed config with the real key embedded |
| `/etc/environment.d/ollama.conf` | Exports `OLLAMA_API_KEY` for OpenCode |

How embedding works: `nginx/conf.d/apikey.conf` in this repo is a **template** that contains a placeholder token (`REPLACE_ME_WITH_GENERATED_KEY`) instead of a key, so nothing secret is ever committed. When you run the script, it copies that template to your live path and substitutes the generated key in place via `sed`. Because the value lives directly in the deployed config, nginx can read it at parse time — no environment variable or drop-in required.

To redeploy after pulling an updated template onto a host:

```bash
sudo ./setup_ollama_secrets.sh   # regenerates only if missing; re-embeds key into conf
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
