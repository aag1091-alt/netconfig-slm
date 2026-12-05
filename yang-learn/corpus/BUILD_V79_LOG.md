# Corpus v79 build log — DEPTH tranche 77 (RS, domain + hw-module + redundancy profiles)

Plan: `yang-learn/CORPUS_V79_PLAN.md` (commit 4a2f9437, committed
BEFORE any v79 generation). RS only for the v78 domain /
hw-module / redundancy ground: authored profiles P239–P244 train,
P245/P246 holdout. Method: pyang facts only, fresh reserved holdout
first with zero overlap, independent verification per batch,
direct-to-main commits, no Co-Authored-By trailer, $0 spend, no
training.

Baseline: train 108,883 / dev 5,028 / holdouts 12,089; coverage
75,092 raw / 39,756 normalized (97.5% of the 77,026 goal).

## Batch 1 — Holdout-v79 (2026-12-05)

Generator: `gen_corpus_v79.py holdout`. RS profiles P245/P246 only
(plan §2 reservations; holdout profiles touch only leaves unused in
train).

- total **120**: revised_schema 120 (P245 60 / P246 60)
- prompt-overlap dedupes: **0** — zero-overlap gate inside the
  generator (against all v1–v78 train/dev files, parts_v3–v78,
  holdout-v3–v78, held_out_v3, bench v1) passed before writing
- independent verification: `verify_v79_holdout.py` (fresh code:
  split field, reservation — P245/P246 only, zero overlap vs all
  other files, every verdict re-evaluated from the prompt text):
  **120 checked, 0 errors** (first run clean)

Note: `gen_corpus_v79.py`, `verify_v79_holdout.py`,
`verify_v79_rs.py` and `verify_v79_common.py` were written after
the plan commit 4a2f9437 and are committed with this batch (same
as v20–v78 practice); no v79 generation preceded the plan commit.
No generator bring-up fixes were needed — the holdout invocation
ran clean on the first attempt.

## Batch 2 — RS domain+hw-module+redundancy (2026-12-05)

Generator: `gen_corpus_v79.py rs_dhr`. Authored profiles
P239–P244 (plan §2), each rule a declarative predicate over one
v78-ground range leaf; all 24 train rules are globally
leaf-disjoint.

- generated **360** records; prompt dedupes **0**
- final **360**: revised_schema 360 (allowed 234 / not_allowed
  126); splits train 335 / dev 25 (exactly the plan's quota-24
  prediction)
- independent verification `verify_v79_rs.py` (fresh code: zero
  overlap vs prior files and holdout-v79, every verdict
  re-evaluated from the prompt text): **360 checked, 0 errors**
  (first run clean); holdout re-verified after the train part
  landed: 120 checked, 0 errors
