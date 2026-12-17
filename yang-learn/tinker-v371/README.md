# Tinker v371 natural-mixture interval run (final corpus snapshot)

Natural-mixture interval train on the Step 0 final v371 snapshot (239,132 corrected records), v71/v270 recipe.

Queue: run in `../training-queue-v371/QUEUE_MANIFEST.json` (strictly
sequential; free Tinker tier only; the ONLY model ID is
`thinkingmachines/Inkling-2-Mini:peft:65536:free`; no paid fallback
exists in this package).

## Data

- Source: `../tinker-snapshot-v371/corrected/train_v371_combined_corrected.jsonl` -- 239,132 records,
  sha256 `d471afdca78afa7133d2c3c44d33f9edd699fa585239dbdbb32f75609aa0a1e7` (asserted by `build_v371_data.py`
  before conversion).
- Chat file: `train_v371_chat.jsonl` (built by `build_v371_data.py`,
  deterministic shuffle seed 20261216; on disk only, gitignored
  if over the GitHub file limit, reproducible via the builder).

## Configuration (v71/v270 recipe, pinned)

- Model: `thinkingmachines/Inkling-2-Mini:peft:65536:free` -- FREE
  tier only, verified live as the only `:free` ID before launch.
- LoRA rank 32 (alpha 32 per PEFT default of the series), batch 32,
  1 epoch = 7,472 steps (floor batching), LR 5.4e-4
  (cookbook `get_lr`), linear schedule, renderer tml_v0,
  max_length 4096, loss on assistant messages only.
- Checkpoints every 250 steps, async saves, 30-day TTL on
  periodics; in-run prune watcher keeps the newest 2 periodics
  (Avinash's Dec 5, 2026 hygiene rule; final never pruned).

## Supervision (mirrors tinker-v270 exactly)

- systemd: `tinker-v371.service` -- Restart=on-failure, runs
  `supervise_v371.sh` (flock; resume-from-newest-checkpoint;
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
