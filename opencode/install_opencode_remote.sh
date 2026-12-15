#!/usr/bin/env bash
# ---------------------------------------------------------------------------
# Install OpenCode as a remote server for LAN access (no internet required).
#
# Every execution:
#   * Generates a brand-new random OPENCODE_PASSWORD and displays it. Changing
#     the password signs every previously paired session out (intended - each
#     deploy gets its own secret), so this is safe to re-run but not something
#     you want to do casually against an already-in-use box.
#   * Writes /etc/opencode/password.env (root-owned, mode 600) so the pinned
#     password survives reboots. Nothing plaintext ever goes into git.
#   * Installs a dedicated systemd service that runs opencode in foreground:
#       - as an unprivileged user (`opencode`), never root
#       - bound to a private IP only (LAN-reachable, not public-facing)
#       - port 4096 by default
# Then enables + starts it and prints how other devices on your LAN connect.
#
# Requirements: sudo for writing /etc; `opencode` reachable under $HOME/.opencode/bin.
# Run:  sudo ./install_opencode_remote.sh [BIND_IP]
#        BIND_IP optional; defaults to first non-loopback IPv4 from `hostname -I`.
#               override with OPENCODE_BIND_IP=... or pass explicitly.
# ---------------------------------------------------------------------------
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

SERVICE_NAME="opencode.service"
UNIT_FILE="/etc/systemd/system/${SERVICE_NAME}"
PASSWORD_ENV="/etc/opencode/password.env"
OPCODE_USER="opencode"
OPCODE_GROUP="opencode"
DEFAULT_PORT="${OPENCODE_PORT:-4096}"

# Prefer openssl when available; fall back to /dev/urandom so the script still
# works on minimal hosts. The final tr() sanitises both paths to alnum-only,
# which keeps the value shell- and URL-safe in every context below.
generate_random_password() {
  local raw=""
  if command -v openssl >/dev/null 2>&1; then
    raw="$(openssl rand -base64 32)"
  else
    raw="$(LC_ALL=C tr -dc 'A-Za-z0-9' </dev/urandom 2>/dev/null | head -c 32)"
  fi
  printf '%s' "$raw" | LC_ALL=C tr -dc 'A-Za-z0-9'
}

detect_bind_ip() {
  # First non-loopback IPv4 reported by `hostname -I`, or empty if none found.
  hostname -I 2>/dev/null \
    | awk '{ for (i = 1; i <= NF; i++) print $i }' \
    | grep -E '^([0-9]{1,3}\.){3}[0-9]{1,3}$' \
    | grep -v '^127\.' \
    | head -n 1 || true
}

require_root_or_sudo() {
  if [[ ${EUID:-$(id -u)} -eq 0 ]]; then return 0; fi
  if ! command -v sudo >/dev/null 2>&1; then
    echo "This script must run as root or with sudo available." >&2
    exit 1
  fi
  # Confirm we can actually use passwordless sudo, since the first real write
  # happens later in detection. Fail fast with a clear message instead of an
  # unexpected 'sudo: authenticate' prompt mid-run.
  if ! sudo -n true 2>/dev/null; then
    echo "Passwordless sudo is required (this script writes to /etc)." >&2
    echo "Run it either as root (./install_opencode_remote.sh) or via sudo without a password set up for NOPASSWD." >&2
    exit 1
  fi
}

# ---------------------------------------------------------------------------
# Pre-flight checks
# ---------------------------------------------------------------------------
# Resolve who owns the interactive session so we can find the opencode install
# under their home dir, even after sudo has reset $HOME to /root. SUDO_USER is
# only exported when run via sudo; when run as root directly it is unset.
resolve_session_user() {
  if [[ -n "${SUDO_USER:-}" ]]; then
    echo "$SUDO_USER"
  elif id "$(id -un)" >/dev/null 2>&1 && [[ ${EUID:-$(id -u)} -eq 0 ]]; then
    # Running as real root with no SUDO_USER: fall back to the uid->name map.
    getent passwd "$(id -u)" | awk -F: '{print $1}' || true
  fi
}

require_root_or_sudo
SESSION_USER="$(resolve_session_user)"

BIND_IP="${OPENCODE_BIND_IP:-${1:-}}"
if [[ -z "$BIND_IP" ]]; then
  BIND_IP="$(detect_bind_ip)"
fi
if [[ -z "$BIND_IP" ]]; then
  echo "Could not determine a private IP to bind." >&2
  echo "Pass one explicitly: ./install_opencode_remote.sh 192.168.x.y" >&2
  exit 1
fi

# Locate the opencode binary under ~/.opencode/bin/ for whoever we are right now.
# We include SUDO_USER AND the current uid so this works whether invoked with or
# without sudo (under sudo, effective user is root/SUDO_USER; plain ./script runs
# still need to find their own home dir). Deduped and checked in order of most
# likely match first.
mapfile -t OWNERS < <(printf '%s\n' "${SUDO_USER:-}" "$(id -un)" root | grep -v '^$' | awk '!seen[$0]++')

OPCODE_BIN=""
for owner in "${OWNERS[@]}"; do
  owner_home=""
  if command -v getent >/dev/null 2>&1 && h="$(getent passwd "$owner" 2>/dev/null | awk -F: '{print $6}')"; then
    owner_home="$h"
  fi
  [[ -z "$owner_home" ]] && continue
  b="$owner_home/.opencode/bin/opencode"
  if [[ -x "$b" ]]; then OPCODE_BIN="$b"; break; fi
done

if [[ -z "$OPCODE_BIN" ]]; then
  echo "OpenCode binary not found under ~/.opencode/bin/ for any of: ${OWNERS[*]}" >&2
  echo "Known installs: $(compgen -G '/home/*/.opencode/bin/opencode /root/.opencode/bin/opencode' 2>/dev/null || true)" >&2
  exit 1
fi

mkdir -p "$(dirname "$PASSWORD_ENV")"

# Ensure the unprivileged service user exists (idempotent).
if ! id "$OPCODE_USER" >/dev/null 2>&1; then
  sudo groupadd --system "$OPCODE_GROUP" 2>/dev/null || true
  sudo useradd   --system --gid "$OPCODE_GROUP" --home-dir /home/"$OPCODE_USER" \
                 --create-home --shell /usr/sbin/nologin "$OPCODE_USER"
fi

# ---------------------------------------------------------------------------
# Generate fresh password + write durable env drop-in (atomic-ish via temp file)
# ---------------------------------------------------------------------------
PASSWORD="$(generate_random_password)"
TMP_ENV="$(mktemp)"
printf 'OPENCODE_PASSWORD=%s\n' "$PASSWORD" > "$TMP_ENV"
sudo install -m 600 -o root -g root "$TMP_ENV" "$PASSWORD_ENV"
rm -f "$TMP_ENV"

# ---------------------------------------------------------------------------
# Build and install the systemd unit.
# Note: systemd does NOT expand ~ in ExecStart, so we install the absolute path
# resolved above via getent passwd at deploy time.
# ---------------------------------------------------------------------------
# NB: `read -d ''` returns exit code 1 at EOF without finding a NUL byte, which
# happens for every heredoc. The `|| true` prevents set -e from aborting here;
# the UNIT variable is fully populated by that point.
IFS= read -r -d '' UNIT <<EOF || true
[Unit]
Description=OpenCode remote server
After=network.target

[Service]
Type=simple
User=${OPCODE_USER}
Group=${OPCODE_GROUP}
EnvironmentFile=${PASSWORD_ENV}
ExecStart=${OPCODE_BIN} serve --port ${DEFAULT_PORT} --hostname ${BIND_IP}
Restart=on-failure
RestartSec=5

# Hardening: least-privilege defaults for a network-exposed service.
NoNewPrivileges=true
ProtectSystem=full
PrivateTmp=true

[Install]
WantedBy=multi-user.target
EOF

UNIT_TMP="$(mktemp)"
printf '%s\n' "$UNIT" > "$UNIT_TMP"
sudo install -m 644 -o root -g root "$UNIT_TMP" "$UNIT_FILE"
rm -f "$UNIT_TMP"

# ---------------------------------------------------------------------------
# Reload + enable + start
# ---------------------------------------------------------------------------
sudo systemctl daemon-reload
sudo systemctl enable --now "$SERVICE_NAME"

if ! sudo systemctl is-active --quiet "$SERVICE_NAME"; then
  echo "WARNING: $SERVICE_NAME did not report active." >&2
  sudo journalctl -xeu "$SERVICE_NAME" --no-pager | tail -n 30 >&2
  exit 1
fi

# ---------------------------------------------------------------------------
# Output
# ---------------------------------------------------------------------------
echo ""
echo "==============================================================
 OpenCode remote server installed and running
--------------------------------------------------------------
 Service : ${SERVICE_NAME}
 Bind    : http://${BIND_IP}:${DEFAULT_PORT}   (LAN only)
 User    : ${OPCODE_USER}
 Password: ${PASSWORD}          <-- save this; it signs everyone out on next run
 Env file: ${PASSWORD_ENV}  (root, mode 600)
 Unit    : ${UNIT_FILE}
--------------------------------------------------------------
 From any other device on the same LAN:
     export OPENCODE_PASSWORD='${PASSWORD}'
     opencode --server http://${BIND_IP}:${DEFAULT_PORT}
=============================================================="