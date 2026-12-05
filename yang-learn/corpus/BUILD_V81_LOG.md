# Corpus v81 build log — DEPTH tranche 79 (RS, radius-server + ldap + access-session profiles)

Plan: `yang-learn/CORPUS_V81_PLAN.md` (commit e28226fa, committed
BEFORE any v81 generation). RS only for the v80 radius-server /
ldap / access-session ground: authored profiles P247–P252 train,
P253/P254 holdout. Method: pyang facts only, fresh reserved holdout
first with zero overlap, independent verification per batch,
direct-to-main commits, no Co-Authored-By trailer, $0 spend, no
training.

Baseline: train 109,648 / dev 5,106 / holdouts 12,339; coverage
75,096 raw / 39,760 normalized (97.5% of the 77,026 goal).

## Batch 1 — Holdout-v81 (2026-12-05)

Generator: `gen_corpus_v81.py holdout`. RS profiles P253/P254 only
(plan §2 reservations; holdout profiles re-predicate 9 train leaves
with different predicates/thresholds — the v23 precedent, disclosed
in plan §1 because the 24-leaf supply exactly fills the train
slots).

- total **120**: revised_schema 120 (P253 60 / P254 60)
- prompt-overlap dedupes: **0** — zero-overlap gate inside the
  generator (against all v1–v80 train/dev files, parts_v3–v80,
  holdout-v3–v80, held_out_v3, bench v1) passed before writing
- independent verification: `verify_v81_holdout.py` (fresh code:
  split field, reservation — P253/P254 only, zero overlap vs all
  other files, every verdict re-evaluated from the prompt text):
  **120 checked, 0 errors** (first run clean)

Note: `gen_corpus_v81.py`, `verify_v81_holdout.py`,
`verify_v81_rs.py` and `verify_v81_common.py` were written after
the plan commit e28226fa and are committed with this batch (same
as v20–v80 practice); no v81 generation preceded the plan commit.
No generator bring-up fixes were needed — the holdout invocation
ran clean on the first attempt.
