# Tinker v270 full-corpus run

LoRA SFT of Inkling 2 Mini on the final corrected v270 snapshot —
the full yang-learn corpus through v270 (all 24 interface types
at full IV/SR/TE/RS depth; CEM-ACR at v270 was the last
single-level interface list type with arbitrable ground on the
current probe map). Fourth full-corpus run in the series, after
v71 (105,406 records, published default), the v98 candidate
(118,325 records, published experimental) and v143 (141,884
records, published experimental).

## Authorization and data

- Launched Dec 13, 2026 (PT) at Avinash's direct word in chat:
  "Publish the damn model so I can start testing it."
- Data: `../tinker-snapshot-v270/corrected/
  train_v270_combined_corrected.jsonl` — 195,635 records,
  sha256 `f336bf2b19e1df17a71bab6ca617a5526924b55a5758f32bf6d0702fa0895a1f`
  (asserted again by `build_v270_data.py` before conversion;
  the sha256 was verified by an independent second filter pass
  in the snapshot builder). Construction: the v247
  release-candidate freeze (189,393 records, sha256
  `52340ec06c66fa6eb4c721f65a7ed0e837d2bb291eb12ef5370bca6a5693d238`)
  + train_v248..v270 additions (6,249) = 195,642, minus the 7
  candidate-v98 EXCLUSION_LEDGER records = 195,635. Natural
  mixture as-is: NO rebalancing, NO added skill-tranche/replay
  data, NO exclusions beyond the 7 ledger records; within-train
  duplicate prompt+completion pairs kept with multiplicities
  (Codex #414). Post-correction prompt overlap vs dev, corpus
  holdouts (38,251), bench v1, bench214 unsealed and NetConfEval
  is ZERO for every set (see the corrected snapshot manifest).
  (The Dec 7 replay arm proved engineered mixes break the
  output dialect; typed_edit in this snapshot is 97.3%
  keys-form by supervised tokens per the corrected mixture
  manifest; 9,970,528 supervised tokens of 41,601,666 total.)
- Chat file: `train_v270_chat.jsonl` (195,635 lines, sha256
  `79c1bcb313df36983648ebdd5ce286e182adcb3144091162ef9f3f30ba8b6f79`),
  deterministic shuffle seed 20261213; see DATA_MANIFEST.json.
  The chat file is 130 MB — over GitHub's file limit, so it
  lives on disk only (gitignored), reproducible via
  `build_v270_data.py`.

## Configuration (identical recipe to the v143 run)

- Model: `thinkingmachines/Inkling-2-Mini:peft:65536:free` —
  the FREE Tinker tier, the only model ID in the code path; no
  paid fallback exists. Verified live before launch as the
  only `:free` ID among 45 supported models.
- LoRA rank 32, batch 32, 1 epoch = 6,113 steps (195,635 / 32,
  cookbook floor batching, same remainder handling as v143),
  LR 5.4e-4 (cookbook `get_lr`), linear schedule, renderer
  tml_v0, max_length 4096, loss on assistant messages only.
- Checkpoints every 250 steps, async saves, 30-day TTL on
  periodics; in-run prune watcher keeps the newest 2 periodics
  (Avinash's Dec 5, 2026 hygiene rule; final never pruned).
- Storage preflight: PREFLIGHT.md — first pass BLOCKED
  (106.4 GB prune-aware peak vs ~100 GB pool), resolved by
  deleting the v143 run's 4 periodic checkpoints under the
  same Dec 5 rule (its adapter is downloaded + published +
  verified); second pass OK (94.6 GB peak). Storage rate
  $0.0/GB-month.

## Supervision

- systemd: `tinker-v270.service` — active + enabled
  (default.target), Restart=on-failure, runs
  `supervise_v270.sh` (flock; resume-from-newest-checkpoint;
  exits permanently once a final checkpoint exists).
- Recovery cron: `tinker-v270-recovery`, every 15 min,
  owner goal:small-ai-model-for-networking; runs
  `ensure_service.sh` and reports only on REPAIRED /
  TRAINER_RUNNING_UNMANAGED / TRAINING_COMPLETE / FAILED.
  Remove it after verified completion.

## $0 basis

Free model ID pinned in config and code; checkpoint storage
rate $0.0/GB-month (preflight); no paid fallback anywhere in
the launcher/trainer; the $10 account balance is untouched by
this code path (the Tinker API exposes no balance read; the
balance is consumed only by paid model IDs / paid storage).

Bench and Hugging Face publishing are later stages, not part
of this launch.
