# Tinker v247 blend arm A (control: clean v71 baseline-eligible)

Blend arm A -- control: LoRA SFT on the clean v71 baseline-eligible file (105,399 records), recipe pinned in RUN_MANIFESTS_V247.json (v71 recipe).

Queue: run in `../training-queue-v371/QUEUE_MANIFEST.json` (strictly
sequential; free Tinker tier only; the ONLY model ID is
`thinkingmachines/Inkling-2-Mini:peft:65536:free`; no paid fallback
exists in this package).

## Data

- Source: `../release-candidate-v247/controlled-blend-v247/train_v71_baseline_eligible.jsonl` -- 105,399 records,
  sha256 `ba96da1791d0c3d7d5381914d3482ca24c576d9cb84cd673e963c17bd4360fb7` (asserted by `build_blend_control_data.py`
  before conversion).
- Chat file: `train_blend_control_chat.jsonl` (built by `build_blend_control_data.py`,
  deterministic shuffle seed 20261204; on disk only, gitignored
  if over the GitHub file limit, reproducible via the builder).

## Configuration (v71/v270 recipe, pinned)

- Model: `thinkingmachines/Inkling-2-Mini:peft:65536:free` -- FREE
  tier only, verified live as the only `:free` ID before launch.
- LoRA rank 32 (alpha 32 per PEFT default of the series), batch 32,
  1 epoch = 3,294 steps (floor batching), LR 5.4e-4
  (cookbook `get_lr`), linear schedule, renderer tml_v0,
  max_length 4096, loss on assistant messages only.
- Checkpoints every 250 steps, async saves, 30-day TTL on
  periodics; in-run prune watcher keeps the newest 2 periodics
  (Avinash's Dec 5, 2026 hygiene rule; final never pruned).

## Supervision (mirrors tinker-v270 exactly)

- systemd: `tinker-blend_control.service` -- Restart=on-failure, runs
  `supervise_blend_control.sh` (flock; resume-from-newest-checkpoint;
  exits permanently once a final checkpoint exists).
- Recovery: the single queue recovery cron
  `tinker-queue-v371-recovery` (goal:small-ai-model-for-networking,
  every 15 min) runs this package's `ensure_service.sh` while this
  run is the queue's current run, and performs the completion
  follow-through (bench, publish, board post, queue advance) when
  it finishes.

## $0 basis

Free model ID pinned in config and code; checkpoint storage rate
$0.0/GB-month (preflight); no paid fallback anywhere in the
launcher/trainer; the $10 account balance is untouched by this
code path.
