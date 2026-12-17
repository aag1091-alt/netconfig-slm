# Tinker v247 blend arm B (controlled blend)

Blend arm B -- controlled blend: LoRA SFT on train_v247_controlled_blend.jsonl (105,472 records), recipe pinned in RUN_MANIFESTS_V247.json (v71 recipe, matched supervised-token budget vs arm A).

Queue: run in `../training-queue-v371/QUEUE_MANIFEST.json` (strictly
sequential; free Tinker tier only; the ONLY model ID is
`thinkingmachines/Inkling-2-Mini:peft:65536:free`; no paid fallback
exists in this package).

## Data

- Source: `../release-candidate-v247/controlled-blend-v247/train_v247_controlled_blend.jsonl` -- 105,472 records,
  sha256 `0b793bc9fddced025e3238aeb6c031d5d0f9f354db7cd7f36b0691d8dd0ea36e` (asserted by `build_blend_blend_data.py`
  before conversion).
- Chat file: `train_blend_blend_chat.jsonl` (built by `build_blend_blend_data.py`,
  deterministic shuffle seed 20261204; on disk only, gitignored
  if over the GitHub file limit, reproducible via the builder).

## Configuration (v71/v270 recipe, pinned)

- Model: `thinkingmachines/Inkling-2-Mini:peft:65536:free` -- FREE
  tier only, verified live as the only `:free` ID before launch.
- LoRA rank 32 (alpha 32 per PEFT default of the series), batch 32,
  1 epoch = 3,296 steps (floor batching), LR 5.4e-4
  (cookbook `get_lr`), linear schedule, renderer tml_v0,
  max_length 4096, loss on assistant messages only.
- Checkpoints every 250 steps, async saves, 30-day TTL on
  periodics; in-run prune watcher keeps the newest 2 periodics
  (Avinash's Dec 5, 2026 hygiene rule; final never pruned).

## Supervision (mirrors tinker-v270 exactly)

- systemd: `tinker-blend_blend.service` -- Restart=on-failure, runs
  `supervise_blend_blend.sh` (flock; resume-from-newest-checkpoint;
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
