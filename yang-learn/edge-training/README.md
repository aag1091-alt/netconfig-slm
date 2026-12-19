# Edge training harness — offline VLAN study

Reproducible training + CPU evaluation harness for small edge models
learning the **offline VLAN study contract**:

- Input record (JSONL): `{"id": ..., "prompt": ..., "target": {"plan": n}}`
- `n` is an integer in **[0, 8]**: 0 = no change; 8 = clarification with
  zero edits; otherwise a bit-sum (+1 data VLAN, +2 voice VLAN,
  +4 trunk addition).
- The model input is the **prompt only** — never the id, never the
  target. The surrounding software binds values and checks inventory
  and authorization; the model's only job is the plan integer.
- Loss is completion-only: prompt tokens are masked (-100); loss falls
  on the serialized target tokens (`{"plan": n}`) plus EOS.

Primary candidate: **SmolLM2-135M-Instruct**
(`HuggingFaceTB/SmolLM2-135M-Instruct`, public/ungated).
Second candidate: **FunctionGemma 270M** (`google/functiongemma-270m-it`)
— switchable via `--model functiongemma-270m`, but that repo is
**gated** (manual approval + Gemma license acceptance + HF token), so
it cannot be downloaded here until the license is accepted while
signed in to Hugging Face.

## Layout

| file | purpose |
|---|---|
| `common.py` | Contract: record schema validation, deterministic target serialization, output validation with rejection reasons, eval aggregation. Stdlib only. |
| `data_pipeline.py` | Tokenization into input_ids/labels with completion-only masking; truncation policy (`drop` = drop+count, `error` = raise; never silent). `render_model_input()` is the single prompt-only rendering path. |
| `train_unsloth.py` | Unsloth training (FastLanguageModel + LoRA) fed by `data_pipeline.py`. `--dry-run` prints resolved config + pipeline stats and needs no GPU/Unsloth. Real training preflight fails with a precise blocker (exit 2) if Unsloth or a CUDA GPU is missing. |
| `eval_cpu.py` | CPU-only eval: greedy generation per dev case, per-case latency + peak RSS, contract validation with rejection counts by reason, results JSON. Device is pinned to CPU. |
| `export_gguf.py` | GGUF export (Q8_0, Q4_K_M) via llama.cpp. Does nothing without `--export`; missing llama.cpp pieces produce a precise blocker message (exit 2), never a stack trace. |
| `models.json` | Model keys -> HF ids + access notes. |
| `data/toy_train.jsonl`, `data/toy_dev.jsonl` | Fresh toy smoke data written for this harness (train covers every plan 0-8 plus one deliberately over-long record; dev covers 7/0/5/8/2). Not study data. |
| `tests/test_edge_training.py` | 18 tests: schema, serialization, masking, truncation accounting, prompt-only input, output rejection reasons, eval-results schema. Runs under pytest or as a plain script. |
| `setup.sh`, `requirements.txt`, `requirements-train.txt` | CPU stack setup (this dir's `.venv`); training stack is CUDA-only and listed separately. |

## Setup

```bash
cd yang-learn/edge-training
./setup.sh            # creates .venv with CPU torch + transformers + pytest
```

## Run

```bash
# tests (either way)
.venv/bin/python -m pytest tests/test_edge_training.py -q
.venv/bin/python tests/test_edge_training.py

# training dry-run: config + pipeline stats, no GPU needed
.venv/bin/python train_unsloth.py --dry-run --train-file data/toy_train.jsonl
.venv/bin/python train_unsloth.py --dry-run --train-file data/toy_train.jsonl --max-len 128
#   -> at max-len 128 the toy-train-010-overlong record is dropped AND named
#      in dropped_too_long; nothing is ever dropped silently.

# real training (CUDA machine only; NOT run in this environment)
pip install -r requirements-train.txt
.venv/bin/python train_unsloth.py --train-file <real_train.jsonl> --output-dir runs/run1

# CPU evaluation (base model or a checkpoint path)
.venv/bin/python eval_cpu.py --model smollm2-135m \
    --dev-file data/toy_dev.jsonl --output results_smollm2_base.json \
    --max-new-tokens 32

# GGUF export (needs a llama.cpp checkout; gated behind --export)
.venv/bin/python export_gguf.py --export --model-path runs/run1 \
    --llama-cpp-dir ~/llama.cpp --output-dir exports/run1
```

## What actually ran on this VM (2026-12-18)

Environment: **no GPU** (`nvidia-smi` absent; `torch.cuda.is_available()`
is False in both the project venv and the system), 4 vCPUs, ~8 GB RAM.
Project venv: torch 2.16.0+cpu, transformers 5.27.1, pytest 9.2.0.

- **Tests: 18/18 pass** (pytest in the project venv, and the plain
  runner under system python; the real-SmolLM2-tokenizer masking test
  runs for real in the venv).
- **Training dry-run: works** — config printed; toy train pipeline at
  max_len 1024 keeps 10/10 (lengths 57-261 tokens, 6 supervised tokens
  per example); at max_len 128 keeps 9/10 with the over-long record
  dropped and counted by id.
- **CPU eval smoke: ran end-to-end** on the *untuned base* SmolLM2-135M
  over the 5 toy dev cases (greedy, max 32 new tokens):
  contract-valid 0/5, exact match 0/5, rejections: 5x unparseable
  (the untuned base model answers in prose, never emitting the JSON
  object), mean latency 7.64 s/case, peak RSS 666.9 MB. Full per-case
  detail is in the results JSON the command writes.
  The base model has not been trained on this contract, so low validity
  is expected — the run proves the harness (loading, prompt-only input,
  generation, contract validation, rejection counting, latency/memory
  logging), not model quality.
- **Training itself: NOT run** (by instruction, and it could not run
  here anyway: no Unsloth, no CUDA GPU). `train_unsloth.py` without
  `--dry-run` stops at preflight with a precise blocker and exit 2.
- **GGUF export: NOT run** — no llama.cpp checkout exists on this VM;
  `export_gguf.py --export` stops with a precise message naming the
  missing `convert_hf_to_gguf.py` / `llama-quantize` and how to provide
  them (exit 2). Without `--export` it refuses to do anything.
- **FunctionGemma: not downloaded** — HF repo is gated (manual license
  acceptance required); documented in `models.json`.

## Unproven / limits

- No GPU training has been exercised anywhere yet; the Unsloth path is
  code-reviewed and dry-run-verified only.
- GGUF export (Q8_0 / Q4_K_M) is implemented but unexecuted until a
  llama.cpp checkout is available.
- FunctionGemma access is blocked on license acceptance (Avinash, while
  signed in to HF) — after that, `--model functiongemma-270m` should
  work through the same pipeline; its tokenizer/masking path is covered
  by the same tests only for SmolLM2 today.
- CPU eval latency on this shared VM is ~seconds per case for a 135M
  model; treat the numbers as harness-verification figures, not
  deployment benchmarks.
