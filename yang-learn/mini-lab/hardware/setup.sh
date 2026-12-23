#!/usr/bin/env bash
# Build llama.cpp (pinned to b6800, the version used in the draft) and fetch
# the exact model file from the paper: SmolLM2-135M-Instruct Q4_K_M (105,454,144 bytes).
# Works on Jetson Orin Nano (JetPack 6.x) and Raspberry Pi (64-bit OS).
set -euo pipefail

HERE="$(cd "$(dirname "$0")" && pwd)"
WORK="${WORK:-$HOME/edge-bench-work}"
LLAMA_TAG="b6800"
MODEL_URL="https://huggingface.co/unsloth/SmolLM2-135M-Instruct-GGUF/resolve/main/SmolLM2-135M-Instruct-Q4_K_M.gguf"
MODEL_BYTES=105454144

mkdir -p "$WORK/models"
ARCH="$(uname -m)"
IS_JETSON=0; [ -f /etc/nv_tegra_release ] && IS_JETSON=1
echo "Platform: $ARCH  jetson=$IS_JETSON  work dir: $WORK"

if [ "$ARCH" != "aarch64" ] && [ "$ARCH" != "x86_64" ]; then
  echo "WARNING: $ARCH detected. On a Raspberry Pi 3B, install the 64-bit Raspberry Pi OS (Lite) first;"
  echo "         32-bit builds are much slower and the numbers would not be comparable."
fi

echo "== Installing build tools (needs sudo)"
sudo apt-get update -y
sudo apt-get install -y git cmake build-essential curl python3

# Pi 3B has 1 GB RAM: compiling with 4 jobs can run out of memory.
MEM_KB=$(awk '/MemTotal/ {print $2}' /proc/meminfo)
JOBS=$(nproc)
if [ "$MEM_KB" -lt 2000000 ]; then
  JOBS=1
  echo "Low memory (${MEM_KB} kB): building with 1 job. Expect 30-60 min on a Pi 3B."
  SWAP_KB=$(awk '/SwapTotal/ {print $2}' /proc/meminfo)
  [ "$SWAP_KB" -lt 1000000 ] && echo "TIP: increase swap to 1-2 GB (sudo dphys-swapfile) if the build gets killed."
fi

echo "== Fetching llama.cpp $LLAMA_TAG"
if [ ! -d "$WORK/llama.cpp" ]; then
  git clone --depth 1 --branch "$LLAMA_TAG" https://github.com/ggml-org/llama.cpp "$WORK/llama.cpp"
fi
cd "$WORK/llama.cpp"

echo "== CPU build"
cmake -B build-cpu -DCMAKE_BUILD_TYPE=Release -DGGML_NATIVE=ON -DLLAMA_CURL=OFF -DGGML_CUDA=OFF
cmake --build build-cpu -j"$JOBS" --target llama-embedding llama-bench llama-server

if [ "$IS_JETSON" = 1 ]; then
  export PATH="/usr/local/cuda/bin:$PATH"
  if command -v nvcc >/dev/null; then
    echo "== CUDA build (Orin = sm_87)"
    cmake -B build-cuda -DCMAKE_BUILD_TYPE=Release -DGGML_NATIVE=ON -DLLAMA_CURL=OFF \
          -DGGML_CUDA=ON -DCMAKE_CUDA_ARCHITECTURES=87
    cmake --build build-cuda -j"$JOBS" --target llama-embedding llama-bench llama-server
  else
    echo "nvcc not found: skipping GPU build (install the CUDA toolkit from JetPack to enable it)."
  fi
fi

echo "== Downloading model"
M="$WORK/models/SmolLM2-135M-Instruct-Q4_K_M.gguf"
[ -f "$M" ] || curl -L --fail -o "$M" "$MODEL_URL"
GOT=$(stat -c %s "$M")
if [ "$GOT" != "$MODEL_BYTES" ]; then
  echo "ERROR: model is $GOT bytes, expected $MODEL_BYTES"; exit 1
fi
sha256sum "$M" | tee "$WORK/models/model.sha256"

echo
echo "Setup done. Next: python3 $HERE/bench.py --work $WORK --label <name>"
