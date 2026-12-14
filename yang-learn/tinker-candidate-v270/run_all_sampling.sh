#!/bin/bash
# v270 bench sampling driver — pinned protocol (greedy, seed 1234,
# tml_v0, free tier only), mirroring the v71/v98/v143 evaluation
# runs. Suites per the v270 follow-up directive: bench214, bench v1
# full, composition dev, skill-tranche dev sets, NetConfEval
# translation + conflict. Sealed/reserved holdouts are NOT read
# (no holdout98 sampling in this run).
set -u
BENCH=~/workspace/projects/small-ai-model-for-networking/netconfig-slm/yang-learn/tinker-bench
PY=~/workspace/projects/small-ai-model-for-networking/netconfig-slm/yang-learn/tinker-smoke/.venv/bin/python
cd "$BENCH" || exit 1
run() {  # name, then run_bench args...
  local name=$1; shift
  echo "=== $name $(date -Is) ==="
  "$PY" run_bench.py sample --arm v270 "$@" > "run_${name}_v270.log" 2>&1
  echo "$name exit=$? $(tail -1 run_${name}_v270.log)"
}
run bench214  --input bench214/benchmark.jsonl bench214/held_out.jsonl --out gens_bench214_v270.jsonl
run benchfull --input ../corpus/benchmark.jsonl ../held_out.jsonl --out gens_bench_v270.jsonl
run compdev   --input ../skill-tranche/composition_dev/baselines/inputs/compdev_input.jsonl --out ../skill-tranche/composition_dev/baselines/gens_compdev_v270.jsonl
run confdev   --input ../skill-tranche/baselines/inputs/confdev_input.jsonl --out ../skill-tranche/baselines/gens_confdev_v270.jsonl
run reqdev    --input ../skill-tranche/baselines/inputs/reqdev_input.jsonl --out ../skill-tranche/baselines/gens_reqdev_v270.jsonl
run nce_trans --input nce_trans_input.jsonl --max-tokens 2560 --out gens_nce_trans_v270.jsonl
run nce_conf  --input nce_conf_input.jsonl --max-tokens 2560 --out gens_nce_conf_v270.jsonl
echo "ALL DONE $(date -Is)"
