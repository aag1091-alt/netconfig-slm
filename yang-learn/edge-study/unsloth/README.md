# Edge study — Unsloth training package (SmolLM2-135M retrain)

The GPU-ready training package for the offline VLAN edge study
(`yang-learn/edge-study/`, frozen at commit `92b51cec`). It exists so the
SmolLM2-135M retrain can start the moment a free CUDA GPU is available,
and so its result can be compared head-to-head with the study's other
arms — the local CPU LoRA run and the Tinker Inkling comparison — under
one data prep, one contract, and one dev protocol.

**This VM has no GPU.** Everything CPU-side in this package has been run
and verified here (see "Verified on CPU" below). The actual Unsloth
training run has NOT happened yet: it needs a free CUDA GPU (a Colab T4
is enough — 768 short records, one epoch). Nothing in this package
uploads data, publishes a model, or costs money.

## The study in one paragraph

Synthetic cases for one standalone C9350-48P (IOS XE 26.2.1, offline
previews only). Each record is `{id, prompt, target}` with
`target = {"plan": n}`, n an integer 0–8: 0 = no change, 8 = ask with
zero edits, otherwise a bit-sum (+1 data VLAN, +2 voice VLAN, +4 trunk
addition). The model input is the prompt alone — never the id, target,
or any gold field. Dev (192 cases) is diagnostic only and is never mixed
into training. See `../PROFILE.md`.

## Layout

| File | What it does |
|---|---|
| `prep_data.py` | Builds and verifies the training format from the frozen study data (see below). CPU-only. |
| `data_prepared/` | Committed output of `prep_data.py`: `train_prepared.jsonl` (768), `dev_prepared.jsonl` (192, eval only), `PREP_REPORT.json`. |
| `train_unsloth.py` | Unsloth FastLanguageModel + LoRA + SFTTrainer, one epoch. `--dry-run` validates on CPU; without CUDA it refuses cleanly (exit 2, one-line reason). |
| `train_unsloth.ipynb` | Colab-ready notebook mirroring the script (install → clone → train → eval). |
| `eval_unsloth.py` | Study dev protocol: greedy decoding, exact plan match, rejection classification, false asks / denied-edit violations, per-case predictions with SHA-256 hashes. Runs on CPU or CUDA, against a checkpoint or the base model. |
| `COMPARISON.md` | The head-to-head table across arms; rows are filled only from result files on this branch. |
| `tests/test_unsloth_package.py` | CPU test suite (contract, prep, masks, dry-run, no-CUDA refusal, output classification, eval smoke). |

## Data prep — what was verified on the real data

`prep_data.py` renders each record with the model's **actual chat
template** (`apply_chat_template`, one user message = the raw prompt,
`add_generation_prompt=True`; the template's own default system block is
included, exactly as the tokenizer ships it). The completion is the
deterministic serialization `{"plan": n}` plus EOS. Loss is
completion-only: prompt tokens are masked with −100.

Verified results (full detail in `data_prepared/PREP_REPORT.json`):

- Source files match the SHA-256 digests in `../results/corpus.json`
  (train `d0f051c8…`, dev `abbe1260…`); counts exactly 768 / 192; ids
  unique and disjoint across splits; zero exact prompt overlap.
- Mask/render check on **all 768** records: decoding the masked span
  reproduces the rendered prompt exactly; decoding the supervised span
  reproduces `{"plan": n}` + EOS exactly; no record id or serialized
  target appears inside its rendered prompt. **0 failures.**
- Token lengths (SmolLM2 tokenizer): prompts 291–307 (p50 300), full
  sequences 297–313 (p50 306, max 313). Supervised tokens: exactly 6 per
  example (5 for the JSON + EOS), 4,608 total.
- **Truncation: zero** at `max_len = 320` (the study-wide cap; observed
  max is 313). The prep fails loudly rather than ever dropping a record.

## Training config (recorded for comparability)

- Model: `HuggingFaceTB/SmolLM2-135M-Instruct` (ungated).
- LoRA **r=16, alpha=32**, dropout 0, bias none, all-linear target
  modules — **aligned to the study CPU run's `../run_config.json`**,
  which landed on this branch after this package's first draft (the
  draft had used the brief's r32/alpha32 placeholder; it was aligned
  before any GPU run so the comparison stays controlled).
- One epoch, seed **1234**, LR 1e-3 linear to 0 (no warmup), grad clip
  1.0, batch 4 × grad-accum 4 = effective 16, max_len 320, full
  precision (no 4-bit — the model is tiny and 4-bit would confound the
  size/accuracy study).
- The run writes `run_manifest.json` (config + seed + prepared-data
  SHA-256) next to the adapter.

## Commands

Local (this VM, CPU-only — prep, tests, dry-run, eval all work):

```bash
VENV=../../edge-training/.venv/bin/python   # transformers + torch CPU + pytest
$VENV prep_data.py                          # rebuild + re-verify data_prepared/
$VENV -m pytest tests/test_unsloth_package.py -q
$VENV train_unsloth.py --dry-run            # resolved config + dataset stats
$VENV train_unsloth.py                      # -> exit 2, one-line CUDA blocker (expected here)
$VENV eval_unsloth.py --checkpoint HuggingFaceTB/SmolLM2-135M-Instruct --tag base-smollm2-135m
```

On a free CUDA GPU (e.g. Colab — or open `train_unsloth.ipynb`):

```bash
pip install unsloth
pip install --no-deps trl peft accelerate datasets
python train_unsloth.py --output-dir runs/unsloth-smollm2-135m
python eval_unsloth.py --checkpoint runs/unsloth-smollm2-135m --tag unsloth-smollm2-135m
```

## Verified on CPU vs awaiting a GPU

Verified here (Dec 18, 2026): dataset prep end-to-end with every check
passing; `train_unsloth.py --dry-run`; the no-CUDA refusal (exit 2,
single precise line, no stack trace); the pytest suite (see
`COMPARISON.md` / commit message for the count); `eval_unsloth.py`
against the base model.

NOT yet verified: the Unsloth training path itself. `unsloth` is not
installed on this VM (it requires CUDA), so `train_unsloth.py` is
written against the documented Unsloth API — **version assumption:
unsloth 2025.x** (`FastLanguageModel.from_pretrained`,
`FastLanguageModel.get_peft_model`) with **trl ≥ 0.19** (`SFTTrainer` /
`SFTConfig` consuming a pre-tokenized `input_ids`+`labels` dataset with
an explicit data collator). The masking lives in the prepared data, not
in the trainer, so a TRL API drift cannot silently change the loss.
First GPU run should keep the `--dry-run` output next to it and confirm
the printed config matches before training starts.

## The remaining requirement for the retrain

One free CUDA GPU for roughly the length of a 768-record, one-epoch,
135M-parameter LoRA run (minutes on a T4), via Colab or any NVIDIA
machine where the install commands above can run. That is the only
missing piece; data, masks, config, eval, and the comparison scaffold
are done.
