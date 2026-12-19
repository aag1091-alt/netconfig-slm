#!/usr/bin/env bash
# Create the edge-training venv (CPU stack) inside this directory.
# The venv, model caches and run outputs are gitignored.
set -euo pipefail
cd "$(dirname "$0")"

python3 -m venv .venv
.venv/bin/pip install --upgrade pip
# CPU-only torch wheel (the default PyPI wheel bundles CUDA libraries).
.venv/bin/pip install torch --index-url https://download.pytorch.org/whl/cpu
.venv/bin/pip install -r requirements.txt

echo
echo "venv ready: $(.venv/bin/python -c 'import torch; print("torch", torch.__version__, "cuda_available", torch.cuda.is_available())')"
echo "next: .venv/bin/python tests/test_edge_training.py"
