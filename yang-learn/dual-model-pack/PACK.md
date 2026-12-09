# Dual-Model Comparison Pack

Status: **prepared, not run.** This pack is data prep and harness code
only. No training, no sampling, and no publishing is launched by
anything in this directory. **A training launch — on either base —
needs Avinash's direct word in chat first** (standing rule, restated
Dec 9, 2026 when this pack was approved).

## Why this pack exists

On Dec 8, 2026 Avinash asked the obvious question about the current
flagship: Inkling 2 Mini is 26.4B total parameters (3.4B active per
token, MoE). Its compute per token is small-model class, but its
weight footprint (~53 GB bf16, ~15–20 GB quantized, 32 GB+ RAM to
serve) is not — it will never run on a switch, a small edge box, or
comfortably on a 24 GB laptop. A classic SLM is a dense 1–8B model.

So: does the yang-learn corpus actually need Inkling's capacity, or
does a true 3–4B dense SLM learn the same task? The only way to answer
that honestly is a controlled comparison — and on Dec 9, 2026 Avinash
approved building this pack: **train both bases on the same frozen
dataset, with the same splits and the same bench protocol, so the
base model is the only variable.**

## The frozen dataset (identical for both arms)

- Snapshot: corrected v143 natural-mixture snapshot
  (`yang-learn/tinker-snapshot-v143/corrected/train_v143_combined_corrected.jsonl`)
- Records: **141,884** train
- sha256: `5a569ad94dc3ed920869b8f0e8b13f56d4358a96ea4a711e8f4756d58aff591b`
  (verified at pack build time; see `snapshot_manifest.json`)
- Dev split: 7,500 records (`corpus/dev.jsonl` + `dev_v*_additions.jsonl`,
  v143-era versions only), zero prompt overlap with train
- Records are plain `{"prompt", "completion", "family", ...}` JSONL —
  model-agnostic text. Nothing in the data is Inkling-specific; each
  trainer applies its own rendering layer on top.
- Full identity, hashes, and mixture: `snapshot_manifest.json` and
  `yang-learn/tinker-snapshot-v143/corrected/MIXTURE_MANIFEST_CORRECTED.json`.

## The two arms

| | Arm A — Inkling (existing line) | Arm B — small dense (new) |
|---|---|---|
| Base | thinkingmachines/Inkling-2-Mini (26.4B MoE, 3.4B active) | Meta Llama 3.2 3B (default) or Microsoft Phi-4-mini 3.8B (alternate) |
| Route | Tinker, free model ID only | MLX LoRA on Avinash's M5 Mac (24 GB), 4-bit quantized base |
| Recipe | LoRA r32/alpha32, batch 32, LR 5.4e-4 linear, 1 epoch (the v98/v143 recipe) | LoRA r32 (mirrors Arm A), config in `train_mlx.yaml` |
| Status | v71 default (bench v1 206/217); v143 checkpoint experimental (bench214 204/214) | not trained; harness in this pack |

Candidate bases are US-lab models only. Qwen is excluded by Avinash's
standing rule (Dec 2, 2026: do not use Qwen as the base model going
forward). Tinker's live catalog (checked Dec 8, 2026) offers no
smaller US dense model at any price tier and Inkling is its only free
model ID — that is why Arm B leaves Tinker and runs locally under MLX.

## Bench protocol (pinned, identical for both arms)

- bench214 unsealed set: `yang-learn/tinker-bench/bench214/benchmark.jsonl`
  (206 cases, sha256 in `snapshot_manifest.json`)
- Greedy decoding, seed 1234, max_tokens 768
- Scorer: the existing `yang-learn/score_bench.py` — no new scorer.
  Arm B generations are written by `bench_local.py` in exactly the
  schema of `yang-learn/tinker-bench/gens_bench214_v143.jsonl` so the
  scorer grades both arms identically.
- The 8-case bench214 held-out slice (`bench214/held_out.jsonl`) is
  **sealed**: `bench_local.py` hard-refuses that path, and nothing in
  this pack reads, copies, or generates on it. It is referenced by
  count only.

## Pilot gate (Codex board #390)

No full retrain first. Arm B starts with a **pilot**: a deterministic,
family-stratified 20,000-record slice of the frozen snapshot
(`prep_data.py --mode pilot`, seed 1234; selection rule documented in
the script), one epoch, then bench214.

- Guard: bench214 is the gate. Reference points on the full 214-case
  accounting: v143 204/214, v71 203/214 (206-case unsealed subset:
  v143 200/206). A pilot is a 20k-slice run, so it is not expected to
  match the full-corpus numbers — the gate question is whether the
  small base is in a credible range and learns the output envelope,
  judged against the same retention-floor discipline used for the
  earlier continuation arms (a bench214 collapse, or loss of the JSON
  envelope discipline that bit v143, fails the pilot).
- Only a passing pilot justifies proposing a full Arm B run — and
  that proposal still needs Avinash's word before launching.

## Publishing shape (when and if results justify it)

- Arm A stays in the one canonical repo
  `huggingface.co/aag1091/netconfig-yang-inkling-2-mini`
  (v71 at root = default; v98/v143 as checkpoints) — unchanged.
- Arm B's adapter is tied to a different base architecture, so it
  cannot live as a checkpoint in the Inkling repo. It gets its **own
  repo**, cross-linked both ways, and **both model cards cite the
  same frozen snapshot sha256** so the comparison is traceable.
- The dataset itself is packaged separately in `dataset_release/`
  (train + dev only; sealed holdouts excluded by construction) so
  both models point at one citable data artifact.

## What is in this pack

| File | Purpose |
|---|---|
| `PACK.md` | This design document |
| `snapshot_manifest.json` | Verified frozen-snapshot identity (hashes, counts, bench identity) |
| `prep_data.py` | Snapshot → MLX-LM training files (full mode + 20k pilot mode) |
| `train_mlx.yaml` | mlx_lm.lora config for Arm B pilot (Llama 3.2 3B 4-bit, 24 GB) |
| `RUN_MLX.md` | Exact commands Avinash would run on the M5 |
| `bench_local.py` | Local greedy bench214 generation for an MLX model + adapter |
| `dataset_release/DATASET_CARD.md` | HF dataset card draft for the frozen snapshot |
| `dataset_release/package_dataset.py` | Builds train/dev JSONL for a dataset release (holdouts excluded by construction) |
