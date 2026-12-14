# Launch record — v270 full-corpus run

## Authorization

Avinash's direct word in chat, Dec 13, 2026 (PT): "Publish the
damn model so I can start testing it" — on the finalized v270
corpus (all 24 interface types at full IV/SR/TE/RS depth;
195,642 train records). The corrected snapshot (195,635
records, sha256
`f336bf2b19e1df17a71bab6ca617a5526924b55a5758f32bf6d0702fa0895a1f`)
was re-verified by sha256 immediately before this launch and
asserted again inside `build_v270_data.py`.

## Snapshot (yang-learn/tinker-snapshot-v270/)

- Combined: v247 release-candidate freeze (189,393 records,
  sha256 `52340ec0…d238`, asserted) + train_v248..v270
  additions (6,249) = **195,642 records**, sha256
  `0337233371a33ad92c6d92a0ab775e355bd46acd0a58ec528cbe5703f1d7dde8`.
- Corrected: minus exactly the 7 candidate-v98
  EXCLUSION_LEDGER records (dropped ID set asserted equal to
  the ledger ID set — no v248..v270 record dropped) =
  **195,635 records**, 278,920,325 bytes, sha256
  `f336bf2b19e1df17a71bab6ca617a5526924b55a5758f32bf6d0702fa0895a1f`,
  verified by an independent second filter pass.
- Leakage (prompt-sha256, hash-only for holdouts; bench214
  sealed 8 not read): pre-correction dev 2 / bench v1 3 (the
  known v1-era collisions, both ledger sets), holdouts 0,
  bench214 0, NetConfEval 0/0. Post-correction: **zero overlap
  vs every set** (dev 12,380; holdouts 38,251; bench v1 209;
  bench214 206; NetConfEval 1,665 + 1,680).
- Within-train duplicate prompt+completion pairs kept with
  multiplicities (Codex #414): 28 groups pre-correction, 26 in
  the corrected file. Mixture: 9,970,528 supervised tokens;
  typed_edit 97.3% keys-form by supervised tokens.

## Preflight — PREFLIGHT.md

- Server capabilities (live): 45 supported models; the only
  `:free` ID is the pinned
  `thinkingmachines/Inkling-2-Mini:peft:65536:free`.
- First storage pass BLOCKED: pool 82.7 GB, prune-aware peak
  forecast 106.4 GB vs the ~100 GB pool. Resolved under
  Avinash's Dec 5, 2026 hygiene rule: the v143 run's 4 periodic
  checkpoints (steps 4000/4250 pairs, 11,819,741,552 bytes)
  deleted via `cleanup_v143_periodics.py` — its adapter is
  downloaded + published + verified, the rule's preconditions.
  v143 final pair and all other sessions untouched.
- Second pass OK: pool 70.9 GB (24 checkpoints), prune-aware
  peak 94.6 GB, storage rate $0.0/GB-month, est. cost $0.0.

## Launch timeline (UTC)

- 2026-12-14T03:33:38Z — `tinker-v270.service` installed,
  enabled, started via `ensure_service.sh` (REPAIRED
  unit-installed unit-enabled service-started); supervisor
  started fresh (no checkpoints found).
- Step 0 train_mean_nll 3.5693 (LR 0.00054); step 1: 1.9115;
  step 2: 1.4374; step 3: 0.9418 — the expected fast initial
  drop on the natural mixture.
- First checkpoint (step 250) landed ~03:57Z:
  - training session: `64d1deb0-cb1a-5d81-aaf2-19225e136aca`
  - state: `tinker://64d1deb0-cb1a-5d81-aaf2-19225e136aca:train:0/weights/000250`
  - sampler: `tinker://64d1deb0-cb1a-5d81-aaf2-19225e136aca:train:0/sampler_weights/000250`
  - sizes verified in the account listing (weights
    4,432,387,779 bytes; sampler 1,477,483,006 bytes).
- At last check (04:01Z): step 302, train_mean_nll 0.2244,
  metrics advancing at ~5.7 s/step (free-tier throttling
  pauses included). At that pace the 6,113-step epoch takes
  roughly 9–10 hours (estimate from observed pace only).

## Run configuration (from tinker-v270-logs/config.json)

- model_name: `thinkingmachines/Inkling-2-Mini:peft:65536:free`
  (the ONLY model ID in the code path — no paid fallback)
- recipe_name: `netconfig_yanglearn_tinker_v270`
- renderer: tml_v0; train_on_what: all_assistant_messages
- batch 32, max_length 4096, LoRA rank 32, 1 epoch
- learning_rate 0.00054 (cookbook `get_lr` for the free ID,
  same as the v71/v98/v143 runs), lr_schedule linear
- total steps 6,113 — the cookbook's floor batching of
  195,635 / 32 (the 27-record partial batch is dropped by the
  dataset builder), confirmed by the run's own progress field
- save_every 250, async_periodic_saves true, TTL 30 days on
  periodics; prune watcher live (PRUNE_EVERY=1, keep newest 2,
  final never pruned)

## Supervision in place

- systemd: `tinker-v270.service` — active + enabled
  (default.target), Restart=on-failure, runs
  `supervise_v270.sh` (flock; resume-from-newest-checkpoint;
  exits permanently once a final checkpoint exists).
- Recovery cron: `tinker-v270-recovery`, every 15 min,
  owner goal:small-ai-model-for-networking; runs
  `ensure_service.sh` and reports only on REPAIRED /
  TRAINER_RUNNING_UNMANAGED / TRAINING_COMPLETE / FAILED.
  Remove it after verified completion (follow-up stage).

## $0 basis

Free model ID pinned in config and code; checkpoint storage
rate $0.0/GB-month and estimated monthly cost $0.0 (preflight
and post-launch reads); no paid fallback anywhere in the
launcher/trainer. The Tinker API exposes no account-balance
read; the $10.00 balance is consumed only by paid model IDs /
paid storage, neither reachable from this code path — the
same $0 basis as the v71/v98/v143 runs. Post-launch listing:
26 checkpoints (24 keep set + the v270 step-250 pair).

Bench and Hugging Face publishing are later stages, not part
of this launch.
