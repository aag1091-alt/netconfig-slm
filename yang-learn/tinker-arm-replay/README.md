# Tinker arm — REBALANCED RULE+REPLAY (follow-on to the matched arms)

Follow-on arm to the experiment in `../skill-tranche/EXPERIMENT_PLAN.md`,
designed by Codex board #298 after both matched arms failed the
bench214 legacy guard on typed_edit breadth collapse
(`../skill-tranche/ARM_RESULTS.md`). Like the arms, it continues
from the v98 candidate final checkpoint
(`tinker://29f59deb-6e95-588d-8a6a-e3de7c0d8b58:train:0/weights/final`,
weights only, fresh optimizer) on the free Tinker tier only.

- **This arm:** 2,432 records — the completed rule-and-format
  arm's recipe with its non-target filler replaced by legacy
  typed_edit replay. The 360 rule records (180 conflict-order +
  180 requirements-reconciliation) and the identical 120-record
  dialect-teaching block are kept intact, in identical slots.
  The 1,952 filler slots carry TRAIN-only plain-legacy
  typed_edit records (REPLAY_MANIFEST strata: positive edits
  with no `keys` map; negative cases with the string error-code
  envelope). Only 656 unique such records exist in the frozen
  train pool, so the pool is repeated under supervised-token
  matching — the arm's total matches the rule arm's 236,556
  exactly. Full rationale and counts:
  `REBALANCED_MANIFEST.json`, builder
  `../skill-tranche/build_rebalanced.py`.
- 76 steps at batch 32, 1 epoch, LoRA r32/alpha32, LR 5.4e-4
  linear, max_length 4096, checkpoints every 250 steps (final
  only expected). $0 — free model ID only, no paid fallback.
- Supervision: `tinker-arm-replay.service` (systemd) running
  `supervise_arm.sh`; goal-owned recovery cron
  `tinker-arm-replay-recovery` (15m) runs `ensure_service.sh`.
- Storage preflight (board #292): `storage_preflight.py`, run
  before launch; no deletions.
- Scoring: identical protocol to the arms (greedy, seed 1234,
  tml_v0, max_tokens 768, scorers unmodified) on conflict dev,
  requirements dev, composition dev (floor 54/56) and the
  bench214 guard (candidate 203; drop > 2 fails). Sealed
  holdouts are read only if every adoption gate passes, in
  EXPERIMENT_PLAN.md's order.

Launched Dec 7, 2026 under Avinash's standing publishing rule
(substantial data + bench holds up -> publish on Muse's
judgment); the arm is the prepared next experiment in that flow.
