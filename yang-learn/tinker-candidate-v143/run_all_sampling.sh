#!/bin/bash
# v143 bench sampling driver — pinned protocol (greedy, seed 1234,
# tml_v0, free tier only), mirroring the v71/v98 evaluation runs.
set -u
BENCH=~/workspace/projects/small-ai-model-for-networking/netconfig-slm/yang-learn/tinker-bench
PY=~/workspace/projects/small-ai-model-for-networking/netconfig-slm/yang-learn/tinker-smoke/.venv/bin/python
cd "$BENCH" || exit 1
run() {  # name, then run_bench args...
  local name=$1; shift
  echo "=== $name $(date -Is) ==="
  "$PY" run_bench.py sample --arm v143 "$@" > "run_${name}_v143.log" 2>&1
  echo "$name exit=$? $(tail -1 run_${name}_v143.log)"
}
run bench214  --input bench214/benchmark.jsonl bench214/held_out.jsonl --out gens_bench214_v143.jsonl
run benchfull --input ../corpus/benchmark.jsonl ../held_out.jsonl --out gens_bench_v143.jsonl
run holdout98 --input ../corpus/holdout_v98.jsonl --out gens_holdout98_v143.jsonl
run compdev   --input ../skill-tranche/composition_dev/baselines/inputs/compdev_input.jsonl --out ../skill-tranche/composition_dev/baselines/gens_compdev_v143.jsonl
run confdev   --input ../skill-tranche/baselines/inputs/confdev_input.jsonl --out ../skill-tranche/baselines/gens_confdev_v143.jsonl
run reqdev    --input ../skill-tranche/baselines/inputs/reqdev_input.jsonl --out ../skill-tranche/baselines/gens_reqdev_v143.jsonl
run nce_trans --input nce_trans_input.jsonl --max-tokens 2560 --out gens_nce_trans_v143.jsonl
run nce_conf  --input nce_conf_input.jsonl --max-tokens 2560 --out gens_nce_conf_v143.jsonl
echo "ALL DONE $(date -Is)"
