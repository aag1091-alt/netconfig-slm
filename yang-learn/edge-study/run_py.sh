#!/usr/bin/env bash
# Study-track python runner.
#
# The training stack lives in the sibling edge-training venv (torch
# 2.16.0+cpu, transformers 5.27.1); peft + accelerate are vendored
# under ./vendor (pip --no-deps --target) because a nested venv does
# not chain the parent venv's site-packages. This wrapper is the one
# supported way to run every study script:
#
#   ./run_py.sh check_tokenizer.py
#   ./run_py.sh train_cpu_lora.py --smoke 3
#   ./run_py.sh train_cpu_lora.py
#   ./run_py.sh evaluate.py --checkpoint runs/run1/final
set -euo pipefail
cd "$(dirname "$0")"
ET_PY="$(pwd)/../edge-training/.venv/bin/python"
if [ ! -x "$ET_PY" ]; then
  echo "edge-training venv python not found at $ET_PY" >&2
  exit 2
fi
PYTHONPATH="$(pwd)/vendor${PYTHONPATH:+:$PYTHONPATH}" exec "$ET_PY" "$@"
