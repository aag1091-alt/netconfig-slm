#!/bin/bash
# Rebalanced rule+replay arm scoring sweep: 1 arm x 4 sets.
# Protocol identical to run_all_sampling.sh: greedy, seed 1234,
# tml_v0, max_tokens 768 (sample_bench defaults).
set -u
YL=~/workspace/projects/small-ai-model-for-networking/netconfig-slm/yang-learn
cd "$YL/skill-tranche/arm_results" || exit 1
PY="$YL/tinker-smoke/.venv/bin/python"
CONF="$YL/skill-tranche/baselines/inputs/confdev_input.jsonl"
REQ="$YL/skill-tranche/baselines/inputs/reqdev_input.jsonl"
COMP="$YL/skill-tranche/composition_dev/baselines/inputs/compdev_input.jsonl"
B214A="$YL/tinker-bench/bench214/benchmark.jsonl"
B214B="$YL/tinker-bench/bench214/held_out.jsonl"

arm=arm_replay
echo "=== $arm confdev $(date -Is) ==="
"$PY" run_sample_replay.py sample --arm "$arm" --input "$CONF" \
  --out "gens_confdev_${arm}.jsonl" > "run_confdev_${arm}.log" 2>&1
echo "confdev $arm rc=$?"
echo "=== $arm reqdev $(date -Is) ==="
"$PY" run_sample_replay.py sample --arm "$arm" --input "$REQ" \
  --out "gens_reqdev_${arm}.jsonl" > "run_reqdev_${arm}.log" 2>&1
echo "reqdev $arm rc=$?"
echo "=== $arm compdev $(date -Is) ==="
"$PY" run_sample_replay.py sample --arm "$arm" --input "$COMP" \
  --out "gens_compdev_${arm}.jsonl" > "run_compdev_${arm}.log" 2>&1
echo "compdev $arm rc=$?"
echo "=== $arm bench214 $(date -Is) ==="
"$PY" run_sample_replay.py sample --arm "$arm" --input "$B214A" "$B214B" \
  --out "gens_bench214_${arm}.jsonl" > "run_bench214_${arm}.log" 2>&1
echo "bench214 $arm rc=$?"
echo "ALL REPLAY SAMPLING DONE $(date -Is)"
wc -l gens_*_arm_replay.jsonl
