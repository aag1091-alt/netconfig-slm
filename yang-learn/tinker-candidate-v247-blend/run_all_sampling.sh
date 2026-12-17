#!/bin/bash
# v247blend bench sampling driver — pinned protocol (greedy, seed 1234,
# tml_v0, free tier only), mirroring the v71/v98/v143/v270/v247control
# evaluation runs. Suites: bench214, bench v1 full, composition dev,
# skill-tranche dev sets, NetConfEval translation + conflict.
# Sealed/reserved holdouts are NOT read.
set -u
BENCH=~/workspace/projects/small-ai-model-for-networking/netconfig-slm/yang-learn/tinker-bench
PY=~/workspace/projects/small-ai-model-for-networking/netconfig-slm/yang-learn/tinker-smoke/.venv/bin/python
cd "$BENCH" || exit 1
run() {  # name, then run_bench args...
  local name=$1; shift
  echo "=== $name $(date -Is) ==="
  "$PY" run_bench.py sample --arm v247blend "$@" > "run_${name}_v247blend.log" 2>&1
  echo "$name exit=$? $(tail -1 run_${name}_v247blend.log)"
}
run bench214  --input bench214/benchmark.jsonl bench214/held_out.jsonl --out gens_bench214_v247blend.jsonl
run benchfull --input ../corpus/benchmark.jsonl ../held_out.jsonl --out gens_bench_v247blend.jsonl
run compdev   --input ../skill-tranche/composition_dev/baselines/inputs/compdev_input.jsonl --out ../skill-tranche/composition_dev/baselines/gens_compdev_v247blend.jsonl
run confdev   --input ../skill-tranche/baselines/inputs/confdev_input.jsonl --out ../skill-tranche/baselines/gens_confdev_v247blend.jsonl
run reqdev    --input ../skill-tranche/baselines/inputs/reqdev_input.jsonl --out ../skill-tranche/baselines/gens_reqdev_v247blend.jsonl
run nce_trans --input nce_trans_input.jsonl --max-tokens 2560 --out gens_nce_trans_v247blend.jsonl
run nce_conf  --input nce_conf_input.jsonl --max-tokens 2560 --out gens_nce_conf_v247blend.jsonl
echo "ALL DONE $(date -Is)"
