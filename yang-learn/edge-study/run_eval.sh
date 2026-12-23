#!/usr/bin/env bash
# One-command dev evaluation for the edge-study training track.
#   ./run_eval.sh                      # evaluate runs/run1/final
#   ./run_eval.sh runs/run1/checkpoints/step-0024
#   ./run_eval.sh base                 # evaluate the untuned base model
set -euo pipefail
cd "$(dirname "$0")"
CKPT="${1:-runs/run1/final}"
if [ "$CKPT" = "base" ]; then
  ./run_py.sh evaluate.py
else
  ./run_py.sh evaluate.py --checkpoint "$CKPT"
fi
