# Launch record — v247 blend arm A (control) run

## Authorization

Avinash's direction, Dec 16, 2026 (chat + Muse Board #482):
the post-v371 three-run training queue, strictly sequential,
Run 1 = blend arm A on the pinned RUN_MANIFESTS_V247.json recipe.

## Data

- Source: `../release-candidate-v247/controlled-blend-v247/
  train_v71_baseline_eligible.jsonl` — 105,399 records, sha256
  `ba96da1791d0c3d7d5381914d3482ca24c576d9cb84cd673e963c17bd4360fb7`
  (matches RUN_MANIFESTS_V247.json exactly; asserted again by
  `build_blend_control_data.py` before conversion).
- Chat file: `train_blend_control_chat.jsonl`, sha256
  `ee9cdde0afdfef84a5126242376f7a7d4549704d470ebb465a6ea1a1bfccbe50`,
  deterministic shuffle seed 20261204 (the pinned shared seed).

## Preflight — PREFLIGHT.md

- Server capabilities (live): 37 supported models; the only
  `:free` ID is the pinned
  `thinkingmachines/Inkling-2-Mini:peft:65536:free`.
- First listing BLOCKED: pool 88.6 GB resident. Resolved under
  Avinash's Dec 5, 2026 hygiene rule: the completed v270 and
  v98 runs' 12 periodic checkpoints deleted via
  `../training-queue-v371/cleanup_completed_periodics.py`
  (35,459,224,656 bytes; both adapters downloaded + published +
  verified; both final pairs untouched).
- Second pass OK: pool 53.2 GB (18 checkpoints), prune-aware
  peak forecast 76.8 GB vs the ~100 GB pool, storage rate
  $0.0/GB-month, est. cost $0.0.

## Launch timeline (UTC)

- 2026-12-17T05:34:37Z — `tinker-blend-v247-control.service`
  installed, enabled, started via `ensure_service.sh` (REPAIRED
  unit-installed unit-enabled service-started); supervisor
  started fresh (no checkpoints found).
- Config verified from the run's own config.json: model
  `thinkingmachines/Inkling-2-Mini:peft:65536:free`, recipe
  `netconfig_yanglearn_tinker_blend_v247_control`, renderer
  tml_v0, batch 32, max_length 4096, LR 0.00054 linear,
  train_on_what all_assistant_messages; prune watcher up
  (every 1, keep newest 2).
- Step 0 train_mean_nll 4.6439 (LR 0.00054); step 1: 2.3323;
  step 2: 1.4329; step 6: 0.4859 — the expected fast initial
  drop. Progress field confirms 3,294 total steps. At the
  observed ~5–7 s/step the epoch takes roughly 5 hours
  (estimate from observed pace only). The training session ID
  lands in `tinker-blend-v247-control-logs/checkpoints.jsonl`
  with the first checkpoint (step 250).

## Supervision in place

- systemd: `tinker-blend-v247-control.service` — active +
  enabled (default.target), Restart=on-failure, runs
  `supervise_blend_control.sh` (flock;
  resume-from-newest-checkpoint; exits permanently once a final
  checkpoint exists).
- Recovery cron: `tinker-queue-v371-recovery`, every 15 min,
  owner goal:small-ai-model-for-networking; runs the current
  run's `ensure_service.sh` and, on completion, the follow-through
  in `../training-queue-v371/followthrough/FOLLOWTHROUGH.md`
  (bench, publish, board, report, advance queue; self-removes
  when the queue is done).

## $0 basis

Free model ID pinned in config and code; checkpoint storage
rate $0.0/GB-month and estimated monthly cost $0.0 (preflight);
no paid fallback anywhere in the launcher/trainer. The Tinker
API exposes no account-balance read; the $10.00 balance is
consumed only by paid model IDs / paid storage, neither
reachable from this code path.
