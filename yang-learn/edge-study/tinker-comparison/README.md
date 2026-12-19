# Edge study v1 — Tinker comparison (reference run)

A SEPARATE, clearly labeled comparison arm for the offline VLAN
edge study: the identical frozen 768 v1 train prompts and the same
192-case diagnostic dev protocol as the local CPU SmolLM2 study,
but fine-tuned on the free Tinker backbone instead. It exists to
give the study a second-backbone reference point. It does not
replace the local run, its checkpoint is not published anywhere,
and it is not a default for anything.

## Backbone and recipe

- Model: `thinkingmachines/Inkling-2-Mini:peft:65536:free` — the
  only `:free` ID in the live catalog at run time (45 models
  listed; confirmed by `preflight.py` immediately before the run).
  Free tier only: no paid fallback exists in any script here; a
  rejected free ID or a payment-shaped error aborts the run.
- One epoch LoRA fine-tune, standing v71 recipe: LoRA rank 32
  (server alpha default = rank), batch 32 (768 records = 24
  steps), LR 5.4e-4 linear decay, tml_v0 renderer, max_length
  4096, loss on the assistant completion only. Seed 1234
  (train-file shuffle and dev sampling).
- Data: `../data/train.jsonl` (768) / `../data/dev.jsonl` (192),
  sha256-verified against the digests in `../results/corpus.json`
  (train `d0f051c8…`, dev `abbe1260…`); `../yang-files.sha256`
  covers the YANG modules only. Model inputs are the prompt only —
  never id, target, or gold fields (`build_data.py` guards this).
  No dev data, balanced variant, or any other data was mixed in.

## Result (2026-12-18)

- Preflight: free ID confirmed live; no active foreign sessions
  and no training run active within the prior 15 minutes.
- Training: 24/24 steps. First-step loss (train_mean_nll) 2.3094,
  final-step 0.00045. Session and checkpoint paths are in
  `RUN_MANIFEST.json`.
- Dev (greedy, seed 1234, same scoring as the local study):
  **172/192 exact plan match**, 20 wrong-plan, **0 rejections** —
  every output was an in-contract `{"plan": n}`. Per-case
  predictions with output hashes are in `predictions_dev.jsonl`;
  the breakdown by gold plan is in `results_summary.json`.
  Per PROFILE.md this dev set is diagnostic only (it carries known
  synthetic shortcuts) and was not used to select any checkpoint.

## Files

- `launch.py` — credential route + stage dispatch
  (`preflight|train|eval|all`).
- `preflight.py` — live catalog + competing-job checks.
- `build_data.py` — hash/contract verification; builds
  `train_chat.jsonl` and `dev_inputs.jsonl`.
- `train_tinker.py` — the fine-tune; writes `RUN_MANIFEST.json`.
- `eval_dev.py` — dev sampling + contract scoring; writes
  `gens_dev.jsonl`, `predictions_dev.jsonl`,
  `results_summary.json`.
- `cred_cmd_wrapper.py` — TINKER_CREDENTIAL_CMD hop (surrogate
  only; the real key never leaves the vault).
- `run-logs/` — cookbook metrics/checkpoints for the run
  (`code.diff` excluded: cookbook-generated, ~112 MB).

Reproduce: `python3 build_data.py && python3 launch.py all`
with the tinker-smoke venv and the custom.tinker connection.
