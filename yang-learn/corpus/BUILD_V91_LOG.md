# Corpus v91 build log — DEPTH tranche 89 (RS, tail-tree profiles)

Plan: `yang-learn/CORPUS_V91_PLAN.md` (commit f279319f, committed
BEFORE any v91 generation). RS-only tranche over the v90 tail-tree
ground: hand-authored deployment profiles P287–P292 train,
P293/P294 holdout, each rule a declarative predicate over one (or
two) of the v90 range classes, 15 questions per rule, verdicts
computed by the in-generator predicate and re-evaluated
independently by fresh checker code. Method: pyang facts only,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training. Supply disclosure
(plan §0/§1): the v90 GO supply carries 40 range classes, so the
24 train rules use 25 distinct leaves with no reuse anywhere in
train; within-profile leaf-disjointness holds in full.

Baseline: train 113,676 / dev 5,469 / holdouts 13,633; coverage
75,111 raw / 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — Holdout-v91 (2026-12-05)

Generator: `gen_corpus_v91.py holdout`. Profiles P293/P294 only
(plan §2), generated BEFORE any train part.

- generated **120**: RS 120 (2 profiles × 4 rules × 15)
- prompt-overlap dedupes **0** — zero-overlap gate inside the
  generator (against all v1–v90 train/dev files, parts, holdouts,
  bench v1) passed before writing
- final **120**: revised_schema 120
- independent verification: `verify_v91_holdout.py` (fresh code:
  split field, reservation profiles only, zero overlap vs all
  other files, verdict re-evaluation by parsing the rule text
  and tested value(s) back out of the prompt via
  `verify_v91_common.evaluate_rs`): **120 checked, 0 errors**
  (first run clean)

Note: `gen_corpus_v91.py`, `verify_v91_holdout.py`,
`verify_v91_rs.py` and `verify_v91_common.py` were written after
the plan commit f279319f and are committed with this batch (same
as v20–v90 practice); no v91 generation preceded the plan commit.
No generator bring-up fixes were needed — the holdout invocation
ran clean on the first attempt.

## Batch 2 — RS tail trees (2026-12-05)

Generator: `gen_corpus_v91.py rs_tail`. Profiles P287–P292
(plan §2).

- generated **360** records (6 profiles × 4 rules × 15)
- prompt dedupes **0**
- final **360**: revised_schema 360; verdicts allowed 220 /
  not_allowed 140; splits train 335 / dev 25 (quota 24, exactly
  the planned split)
- independent verification `verify_v91_rs.py` (fresh code: zero
  overlap vs prior files and holdout-v91, no holdout profile,
  verdict re-evaluation from prompt text): **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: 120 checked, 0 errors
