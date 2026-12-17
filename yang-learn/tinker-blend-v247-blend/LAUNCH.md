# Launch record — v247 blend arm B (blend) run

## Authorization

Avinash's direction, Dec 16, 2026 (chat + Muse Board #482):
the post-v371 three-run training queue, strictly sequential,
Run 2 = blend arm B on the pinned RUN_MANIFESTS_V247.json
recipe. Launched only after Run 1's (blend arm A, control)
completion follow-through finished: adapter downloaded +
verified, benched (board post 497), published to
`checkpoints/v247-control`, periodics cleaned up.

## Data

- Source: `../release-candidate-v247/controlled-blend-v247/
  train_v247_controlled_blend.jsonl` — 105,472 records, sha256
  `0b793bc9fddced025e3238aeb6c031d5d0f9f354db7cd7f36b0691d8dd0ea36e`
  (matches RUN_MANIFESTS_V247.json exactly; asserted again by
  `build_blend_blend_data.py` before conversion).
- Chat file: `train_blend_blend_chat.jsonl`, sha256
  `0e1cb9f76c1d76fb8288fa2b1ff85595d8ce9eda3dd016cc938f8aa07aad1823`,
  deterministic shuffle seed 20261204 (the pinned shared seed).

## Preflight — PREFLIGHT.md

- Server capabilities (live at queue setup, Dec 17, 2026): 37
  supported models; the only `:free` ID is the pinned
  `thinkingmachines/Inkling-2-Mini:peft:65536:free`.
- Pool after Run 1's follow-through cleanup: 59.1 GB
  (20 checkpoints). Prune-aware peak forecast 82.7 GB vs the
  ~100 GB pool — verdict OK.

## Launch timeline (UTC)

- 2026-12-17T13:01:23Z — `tinker-blend-v247-blend.service`
  installed, enabled, started via `ensure_service.sh` (REPAIRED
  unit-installed unit-enabled service-started); supervisor
  started fresh (no checkpoints found). Training session
  `9f382130-4e5a-54b1-9cee-02084eadc4b2`.
- Config verified from the run's own config.json: model
  `thinkingmachines/Inkling-2-Mini:peft:65536:free`, recipe
  `netconfig_yanglearn_tinker_blend_v247_blend`, renderer
  tml_v0, batch 32, max_length 4096, LR 0.00054 linear,
  train_on_what all_assistant_messages; prune watcher up
  (every 1, keep newest 2). Trainer confirms 3,296 steps.
- Step 0 train_mean_nll 4.4875 (LR 0.00054); step 1: 2.6699;
  step 2: 1.6588; step 9: 0.7946 — the expected fast initial
  drop. At the observed ~4–6 s/step the epoch takes roughly
  4–5 hours (estimate from observed pace only). The first
  checkpoint lands in
  `tinker-blend-v247-blend-logs/checkpoints.jsonl` at step 250.

## Supervision in place

- systemd: `tinker-blend-v247-blend.service` — active +
  enabled (default.target), Restart=on-failure, runs
  `supervise_blend_blend.sh` (flock;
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
