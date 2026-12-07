# Composition dev set (board #280)

Multi-edit composition **development** set for the
format-only vs rule-and-format experiment's retention check.
bench214 is the legacy YANG regression check only; the sealed
120-case v98 workflow holdout is the endpoint only. This set is
neither: 56 fresh cases in the v98 composition family (all 8
shapes, 2–4 edits), on a reservation disjoint from the v98
train split and — by construction — the sealed holdout.

- `RESERVATION.md` — the reservation (targets 1/0/13–20,
  bystanders 1/0/29/30, VLANs 1000–1099 excl. 1002–1005) and
  how disjointness is established. The holdout file is never
  opened by any script here.
- `build_composition_dev.py` — generator (seed 9817; gold
  after-states from the deterministic applier; yangson
  arbitration via the v98 machinery). Output: `dev.jsonl`
  (56 records, sha256
  `edd3bda8b44f93349b3c0de663b2838a8f941f2b09671b0e16782f1fc7587466`),
  `instances/compdev/` (before/after states), `build_stats.json`.
- `verify_composition_dev.py` — independent verifier (fresh
  code): prompt disjointness vs every non-holdout corpus split,
  reservation audit, programmatic disjointness vs the train
  split, holdout disjointness by construction, apply +
  preservation re-derived, yangson on all instances.
  `VERIFICATION_REPORT.json`: **PASS, 0 errors** (56/56 apply +
  preservation, 112/112 instances valid, zero intersections).
- `baselines/` — retention baselines at $0 (greedy, seed 1234,
  tml_v0, max_tokens 768; semantic state + preservation
  grading): v71 published **18/56 (32.1%)**, v98 candidate
  **56/56 (100%)**. Inputs, generations, run logs, scorer
  (`score_compdev_semantic.py`) and per-case grades
  (`scores_compdev_semantic.json`) are all here.

Role and pass bar are defined in `../EXPERIMENT_PLAN.md`
(Retention check section).
