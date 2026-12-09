#!/usr/bin/env bash
set -euo pipefail

BACKUP_DIR="$HOME/llama-sycl-backups"
TARGET_DIR="$HOME/.local/lib/llama"
TARGET_LIB="$TARGET_DIR/libggml-sycl.so"
BUILD_TMP="/tmp/llama-sycl-build"
ONEAPI_ENV="/opt/intel/oneapi/setvars.sh"
SERVICE_NAME="llama-server"

# Optional: pin a specific git tag/branch/commit in ggml-org/llama.cpp (e.g., v1.0.0).
# Leave empty to clone the default branch HEAD.
LLAMA_REF="${LLAMA_REF:-}"

resolve_llama_bin() {
    if command -v llama >/dev/null 2>&1; then
        command -v llama
    elif [[ -x "$HOME/.local/bin/llama" ]]; then
        echo "$HOME/.local/bin/llama"
    elif [[ -x "$HOME/.llama-app/llama" ]]; then
        echo "$HOME/.llama-app/llama"
    else
        echo ""
    fi
}

get_llama_ver() {
    local bin="$1"
    if [[ -z "$bin" || ! -x "$bin" ]]; then
        echo "none"
        return
    fi
    "$bin" --version 2>&1 | tr -s ' ' | sed -E 's/[^a-zA-Z0-9._-]+/_/g' | cut -c1-60
}

build_and_install_sycl_lib() {
    local ver_label="$1"
    echo "=== Building libggml-sycl.so (${ver_label}) from ggml-org/llama.cpp ==="
    rm -rf "$BUILD_TMP"
    if [[ -n "$LLAMA_REF" ]]; then
        git clone --depth 1 --branch "$LLAMA_REF" "https://github.com/ggml-org/llama.cpp.git" "$BUILD_TMP"
    else
        git clone --depth 1 "https://github.com/ggml-org/llama.cpp.git" "$BUILD_TMP"
    fi

    set +u
    source "$ONEAPI_ENV" --force
    set -u

    cmake -S "$BUILD_TMP" -B "$BUILD_TMP/build" \
        -DCMAKE_C_COMPILER=icx \
        -DCMAKE_CXX_COMPILER=icpx \
        -DMKL_DIR=/opt/intel/oneapi/mkl/latest/lib/cmake/mkl \
        -DGGML_SYCL=ON \
        -DGGML_SYCL_F16=ON \
        -DGGML_SYCL_DNN=OFF \
        -DGGML_BACKEND_DL=ON \
        -DGGML_BACKEND_SHARED=ON \
        -DGGML_NATIVE=OFF \
        -DCMAKE_BUILD_TYPE=Release

    cmake --build "$BUILD_TMP/build" --target ggml-sycl -j "$(nproc)"

    BUILT_LIB=$(find "$BUILD_TMP/build" -name "libggml-sycl.so" | head -n 1)
    if [[ -z "$BUILT_LIB" ]]; then
        echo "ERROR: libggml-sycl.so was not produced!"
        exit 1
    fi

    cp "$BUILT_LIB" "$TARGET_LIB"
    cp "$BUILT_LIB" "$BACKUP_DIR/libggml-sycl-${ver_label}.so.bak"
    rm -rf "$BUILD_TMP"
    echo "Installed $TARGET_LIB and backed up to $BACKUP_DIR/libggml-sycl-${ver_label}.so.bak"
}

mkdir -p "$BACKUP_DIR" "$TARGET_DIR"

LLAMA_BIN=$(resolve_llama_bin)
HAS_BIN=0
HAS_LIB=0
[[ -n "$LLAMA_BIN" ]] && HAS_BIN=1
[[ -f "$TARGET_LIB" ]] && HAS_LIB=1

if (( HAS_BIN == 0 || HAS_LIB == 0 )); then
    echo "=== Clean install mode (binary present: ${HAS_BIN}, SYCL lib present: ${HAS_LIB}) ==="

    if (( HAS_BIN == 0 )); then
        echo "=== 1. Installing llama via official llama.app installer ==="
        curl -LsSf https://llama.app/install.sh | sh
        sleep 1
        LLAMA_BIN=$(resolve_llama_bin)
        if [[ -z "$LLAMA_BIN" ]]; then
            echo "ERROR: llama binary not found after install.sh!"
            exit 1
        fi
    else
        echo "=== 1. llama binary already present at $LLAMA_BIN ==="
    fi

    NEW_VER=$(get_llama_ver "$LLAMA_BIN")
    echo "Installed binary version: $NEW_VER ($LLAMA_BIN)"

    if (( HAS_LIB == 0 )); then
        if [[ -f "$BACKUP_DIR/libggml-sycl-${NEW_VER}.so.bak" ]]; then
            echo "=== 2. Restoring cached SYCL library for $NEW_VER ==="
            cp "$BACKUP_DIR/libggml-sycl-${NEW_VER}.so.bak" "$TARGET_LIB"
        else
            echo "=== 2. Building SYCL library for clean install ==="
            build_and_install_sycl_lib "$NEW_VER"
        fi
    fi
else
    echo "=== Update mode ==="
    OLD_VER=$(get_llama_ver "$LLAMA_BIN")
    cp "$TARGET_LIB" "$BACKUP_DIR/libggml-sycl-${OLD_VER}.so.bak"
    echo "Backed up $TARGET_LIB -> $BACKUP_DIR/libggml-sycl-${OLD_VER}.so.bak"

    echo "=== 1. Running official llama.app installer ==="
    curl -LsSf https://llama.app/install.sh | sh
    sleep 1

    LLAMA_BIN=$(resolve_llama_bin)
    if [[ -z "$LLAMA_BIN" ]]; then
        echo "ERROR: llama binary not found after install.sh!"
        exit 1
    fi

    NEW_VER=$(get_llama_ver "$LLAMA_BIN")
    echo "Installed binary: $LLAMA_BIN"
    echo "Updated llama: $OLD_VER -> $NEW_VER"

    if [[ "$OLD_VER" == "$NEW_VER" && -f "$BACKUP_DIR/libggml-sycl-${NEW_VER}.so.bak" ]]; then
        echo "=== 2. llama version unchanged ($NEW_VER); restoring cached SYCL library ==="
        cp "$BACKUP_DIR/libggml-sycl-${NEW_VER}.so.bak" "$TARGET_LIB"
    else
        echo "=== 2. Rebuilding SYCL library for updated version ==="
        build_and_install_sycl_lib "$NEW_VER"
    fi
fi

echo "=== 3. Ensuring permissions & restarting ${SERVICE_NAME} ==="
sudo usermod -aG render,video "${SUDO_USER:-$USER}"
sudo systemctl daemon-reload
if systemctl list-unit-files "${SERVICE_NAME}.service" >/dev/null 2>&1; then
    sudo systemctl restart "$SERVICE_NAME"
    sleep 3
    echo "=== 4. Verifying SYCL GPU detection ==="
    journalctl -u "$SERVICE_NAME" -n 30 --no-pager | grep -i -E "sycl|level.?zero|arc|gpu|ggml|version" || true
else
    echo "=== 4. Skipping restart: ${SERVICE_NAME}.service not yet installed ==="
fi