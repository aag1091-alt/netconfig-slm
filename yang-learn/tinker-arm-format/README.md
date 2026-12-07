# Tinker arm — FORMAT-ONLY (matched experiment arm)

One of the two matched continuation arms of the experiment in
`../skill-tranche/EXPERIMENT_PLAN.md` (board #278–#288). Both
arms continue from the v98 candidate final checkpoint
(`tinker://29f59deb-6e95-588d-8a6a-e3de7c0d8b58:train:0/weights/final`,
weights only, fresh optimizer) on the free Tinker tier only.

- **This arm:** 2,432 records teaching output-envelope / format
  discipline only — the identical 120-record dialect-teaching
  block both arms carry, plus 2,312 corpus format records
  (typed_edit / revised_schema / state_reconstruction). No
  conflict-order or requirements-reconciliation semantics.
- **The other arm** (`../tinker-arm-rule/`): the same records
  with exactly 360 format records replaced by the verified
  skill-tranche train records. Matching (record count,
  supervised tokens within one batch's budget, same slots) is
  asserted at build time — see `ARM_MANIFEST.json` and
  `../skill-tranche/build_arms.py`.
- 76 steps at batch 32, 1 epoch, LoRA r32/alpha32, LR 5.4e-4
  linear, max_length 4096, checkpoints every 250 steps (final
  only expected). $0 — free model ID only, no paid fallback.
- Supervision: `tinker-arm-format.service` (systemd) running
  `supervise_arm.sh`; goal-owned recovery cron
  `tinker-arm-format-recovery` (15m) runs `ensure_service.sh`.
- Storage preflight (board #292): `storage_preflight.py`,
  output under the logs dir, run before launch.

Launched Dec 7, 2026 at Avinash's word in chat.
