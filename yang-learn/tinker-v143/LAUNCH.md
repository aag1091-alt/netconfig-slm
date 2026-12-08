# Launch record — v143 full-corpus run

## Authorization

Avinash's direct word in chat, Dec 7, 2026 (PT): "Launch the
full-corpus run on the final snapshot" — after the
coverage-sufficiency call and the frozen corrected snapshot
(141,884 records, sha256
`5a569ad94dc3ed920869b8f0e8b13f56d4358a96ea4a711e8f4756d58aff591b`,
re-verified by sha256sum immediately before this launch and
asserted again inside `build_v143_data.py`).

## Preflight (Codex board #292) — PREFLIGHT.md

- Pool before launch: 22 checkpoints, 65,008,578,527 bytes
  (60.54 GiB), storage rate $0.0/GB-month.
- Keep set intact (59,098,707,760 bytes in labeled sessions):
  v71 final pair; v98 session (final + 4 resume periodic
  pairs); smoke final pair; format-arm, rule-arm, replay-arm
  final pairs; plus the stray step-2750 resume pair.
- Unpruned forecast peak 171.4 GB — over the ~100 GB pool, so
  the in-run prune watcher is load-bearing. Prune-aware
  forecast (keep newest 2, PRUNE_EVERY=1): 88.6 GB peak.
  Verdict: OK.

## Launch timeline (UTC)

- 2026-12-08T03:48Z — `tinker-v143.service` installed,
  enabled, started via `ensure_service.sh` (REPAIRED
  unit-installed unit-enabled service-started).
- Attempt 1: step 0 train_mean_nll 3.1221 (LR 0.00054);
  reached step 119 (NLL 0.2561).
- ~04:00Z — VM runtime replacement wiped
  /etc/systemd/system (unit file gone) and SIGKILLed the
  trainer mid-line — the exact failure mode the supervision
  pattern exists for. No checkpoint existed yet (step 119 <
  250), so nothing was resumable; attempt-1 metrics preserved
  as `tinker-v143-logs/metrics.jsonl.attempt1_killed_step119`.
- ~04:03Z — restored via `ensure_service.sh` (REPAIRED
  service-started); fresh restart under systemd. Step 0 NLL
  3.1221 again — identical first batch, confirming the
  seed-fixed data order (seed 20261207).
- First checkpoint (step 250) landed ~04:27Z:
  - training session: `e8122b3b-2215-5d2f-a6aa-6ea8b6f4b10c`
  - state: `tinker://e8122b3b-2215-5d2f-a6aa-6ea8b6f4b10c:train:0/weights/000250`
  - sampler: `tinker://e8122b3b-2215-5d2f-a6aa-6ea8b6f4b10c:train:0/sampler_weights/000250`
- At last check (~04:31Z): step 278, train_mean_nll 0.1657,
  metrics advancing at ~4.6 s/step.

## Run configuration (from tinker-v143-logs/config.json)

- model_name: `thinkingmachines/Inkling-2-Mini:peft:65536:free`
  (the ONLY model ID in the code path — no paid fallback)
- recipe_name: `netconfig_yanglearn_tinker_v143`
- renderer: tml_v0; train_on_what: all_assistant_messages
- batch 32, max_length 4096, LoRA rank 32, 1 epoch
- learning_rate 0.00054 (cookbook `get_lr` for the free ID,
  same as the v71/v98 runs), lr_schedule linear
- total steps 4,433 — the cookbook's floor batching of
  141,884 / 32, the same remainder handling as the v98 run
  (3,697 batches from 118,325 records); the 28-record partial
  batch is dropped by the dataset builder
- save_every 250, async_periodic_saves true, TTL 30 days on
  periodics; prune watcher live (PRUNE_EVERY=1, keep newest 2,
  final never pruned)
- At the observed ~4.6 s/step the epoch takes roughly 5.7
  hours from the restart (estimate from observed pace only;
  free-tier throttling pauses can extend it)

## Supervision in place

- systemd: `tinker-v143.service` — active + enabled
  (default.target), Restart=on-failure, runs
  `supervise_v143.sh` (flock; resume-from-newest-checkpoint;
  exits permanently once a final checkpoint exists).
- Recovery cron: `tinker-v143-recovery`, every 15 min,
  owner goal:small-ai-model-for-networking; runs
  `ensure_service.sh` and reports only on REPAIRED /
  TRAINER_RUNNING_UNMANAGED / TRAINING_COMPLETE / FAILED.

## $0 basis

Free model ID pinned in config and code; checkpoint storage
rate $0.0/GB-month (preflight); no paid fallback anywhere in
the launcher/trainer; the $10 account balance is untouched by
this code path.
