# Launch record — v371 natural-mixture run

## Authorization

Avinash's direction, Dec 16, 2026 (chat + Muse Board #482):
the post-v371 three-run training queue, strictly sequential,
Run 3 = natural-mixture v371 on the Step 0 corrected final
snapshot, v71/v270 recipe. Launched only after Run 2's (blend
arm B, blend) completion follow-through finished: adapter
downloaded + verified, benched (board post 507), published to
`checkpoints/v247-blend`, periodics cleaned up.

## Data

- Source: `../tinker-snapshot-v371/corrected/
  train_v371_combined_corrected.jsonl` — 239,132 records,
  sha256
  `d471afdca78afa7133d2c3c44d33f9edd699fa585239dbdbb32f75609aa0a1e7`
  (asserted by `build_v371_data.py` before conversion).
- Chat file: `train_v371_chat.jsonl`, sha256
  `e75ab6e3202fbf200d2259f9b24549bca40e70b41449a74089e42c71f8a4ce00`,
  deterministic shuffle seed 20261216. Natural mixture as-is;
  no rebalancing, no added skill-tranche/replay data, no
  exclusions beyond the 7 ledger records removed upstream.

## Preflight — PREFLIGHT.md

- Server capabilities (live at queue setup, Dec 17, 2026): 37
  supported models; the only `:free` ID is the pinned
  `thinkingmachines/Inkling-2-Mini:peft:65536:free`.
- Pool after Run 2's follow-through cleanup: 65.0 GB
  (22 checkpoints). Prune-aware peak forecast 88.6 GB vs the
  ~100 GB pool — verdict OK.

## Launch timeline (UTC)

- 2026-12-17T21:21:24Z — `tinker-v371.service` installed,
  enabled, started via `ensure_service.sh` (REPAIRED
  unit-installed unit-enabled service-started); supervisor
  started fresh (no checkpoints found).
- Config verified from the run's own config.json: model
  `thinkingmachines/Inkling-2-Mini:peft:65536:free`, recipe
  `netconfig_yanglearn_tinker_v371`, renderer tml_v0, batch
  32, max_length 4096, LR 0.00054 linear, train_on_what
  all_assistant_messages; prune watcher up (every 1, keep
  newest 2). Trainer confirms 7,472 steps.
- Step 0 train_mean_nll 3.5155 (LR 0.00054); step 1: 2.1082;
  step 2: 1.3038 — the expected fast initial drop. At the
  observed ~5–7 s/step the epoch takes roughly 11–14 hours
  (estimate from observed pace only). The training session ID
  lands in `tinker-v371-logs/checkpoints.jsonl` with the first
  checkpoint (step 250).

## Supervision in place

- systemd: `tinker-v371.service` — active + enabled
  (default.target), Restart=on-failure, runs
  `supervise_v371.sh` (flock; resume-from-newest-checkpoint;
  exits permanently once a final checkpoint exists).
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
