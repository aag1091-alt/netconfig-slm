# Running Arm B on the M5 Mac — prepared, not run

**Status: PREPARED, NOT RUN.** Nothing below has been executed.
Training launches only on Avinash's direct word in chat (standing
rule). These are the exact commands for when that word comes.

Target machine: the M5 Mac (24 GB unified memory, Apple Silicon).
Everything runs locally and free — this is the zero-cost route Codex
board #390 required for the small-base experiment.

## 0. Get the code and data

The frozen snapshot file itself is ~190 MB and is not in git (GitHub
file-size limit); it is byte-identically reproducible from the
committed corpus sources with
`yang-learn/tinker-snapshot-v143/build_snapshot_data.py` followed by
`tinker-snapshot-v143/corrected/build_corrected_snapshot.py`, or by
copying the file from the Muse VM. Verify before anything else:

```bash
cd netconfig-slm/yang-learn/tinker-snapshot-v143/corrected
shasum -a 256 train_v143_combined_corrected.jsonl
# expect: 5a569ad94dc3ed920869b8f0e8b13f56d4358a96ea4a711e8f4756d58aff591b
wc -l train_v143_combined_corrected.jsonl   # expect: 141884
```

If the hash differs, stop — do not train on a different dataset than
Arm A used.

## 1. Install MLX-LM

```bash
python3 -m venv ~/venvs/mlx-lm && source ~/venvs/mlx-lm/bin/activate
pip install -U mlx-lm
```

## 2. Prepare the pilot data

```bash
cd netconfig-slm/yang-learn/dual-model-pack
python3 prep_data.py --mode pilot --out-dir ~/workspace/mlx-data-pilot
# expect: train.jsonl 20000 lines, valid.jsonl 7500 lines
wc -l ~/workspace/mlx-data-pilot/train.jsonl ~/workspace/mlx-data-pilot/valid.jsonl
```

(Full-corpus prep, only if a pilot passes and a full run is approved:
`python3 prep_data.py --mode full --out-dir ~/workspace/mlx-data-full`,
and set `iters: 35471` = ceil(141884 / 4) in the yaml copy used.)

## 3. Train the pilot (one epoch over the 20k slice)

```bash
python -m mlx_lm lora --config train_mlx.yaml
```

Config summary: Llama 3.2 3B Instruct 4-bit base, LoRA rank 32 /
scale 32.0 (mirrors the Inkling arms' r32/alpha32), LR 5.4e-4,
batch 4, 5,000 iters = 1 epoch over 20,000 records, max seq 4096,
assistant-only loss (mask_prompt), grad checkpointing on, seed 1234.
Adapters land in `~/workspace/mlx-runs/llama32-3b-pilot/adapters`.

LR note: 5.4e-4 mirrors the Tinker recipe deliberately — the recipe
is part of the controlled comparison. If the loss diverges or spikes
early on the small dense base, stop, drop `learning_rate` to `1.0e-4`,
restart, and **record the deviation** in the run notes; an unrecorded
recipe change silently breaks the comparison.

## 4. Bench the pilot (bench214, unsealed 206 only)

```bash
cd netconfig-slm/yang-learn/dual-model-pack
python3 bench_local.py \
  --model mlx-community/Llama-3.2-3B-Instruct-4bit \
  --adapter-path ~/workspace/mlx-runs/llama32-3b-pilot/adapters \
  --out ~/workspace/mlx-runs/llama32-3b-pilot/gens_bench214.jsonl

cd ../..   # repo root
python3 yang-learn/score_bench.py \
  ~/workspace/mlx-runs/llama32-3b-pilot/gens_bench214.jsonl \
  ~/workspace/mlx-runs/llama32-3b-pilot/scores_bench214.json
```

Greedy, seed 1234, max_tokens 768 — the pinned protocol. The bench214
held-out slice is sealed; `bench_local.py` refuses it by construction.

## 5. Fuse / export the adapter (only after a passing full run)

```bash
python -m mlx_lm fuse \
  --model mlx-community/Llama-3.2-3B-Instruct-4bit \
  --adapter-path ~/workspace/mlx-runs/<run>/adapters \
  --save-path ~/workspace/mlx-runs/<run>/fused
```

Publishing (own HF repo for the small-base adapter, cross-linked with
the canonical Inkling repo, both cards citing the snapshot sha256) is
a separate step under the standing publish rule — see PACK.md. The
un-fused adapter directory is what gets uploaded for a PEFT-style
release; the fused model is for local use.
