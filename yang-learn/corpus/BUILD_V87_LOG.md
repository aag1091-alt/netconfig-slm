# Corpus v87 build log — DEPTH tranche 85 (RS, archive + exception + memory + process + scheduler + service profiles)

Plan: `yang-learn/CORPUS_V87_PLAN.md` (commit 66845258, committed
BEFORE any v87 generation). RS-only tranche over the v86
archive/exception/memory/process/scheduler/service ground:
hand-authored deployment profiles P271–P276 train, P277/P278
holdout, each rule a declarative predicate over one (or two) of
the v86 range classes, 15 questions per rule, verdicts computed
by the in-generator predicate and re-evaluated independently by
fresh checker code. Method: pyang facts only, fresh reserved
holdout first with zero overlap, independent verification per
batch, direct-to-main commits, no Co-Authored-By trailer, $0
spend, no training. Supply disclosure (plan §0/§1): the v86 GO
supply carries 35 range classes, so the 24 train rules use 25
distinct leaves with no reuse anywhere in train;
within-profile leaf-disjointness holds in full.

Baseline: train 111,741 / dev 5,311 / holdouts 13,023; coverage
75,100 raw / 39,764 normalized (97.5% of the 77,026 goal).

## Batch 1 — Holdout-v87 (2026-12-05)

Generator: `gen_corpus_v87.py holdout`. Profiles P277/P278 only
(plan §2), generated BEFORE any train part.

- generated **120**: RS 120 (2 profiles × 4 rules × 15)
- prompt-overlap dedupes **0** — zero-overlap gate inside the
  generator (against all v1–v86 train/dev files, parts, holdouts,
  bench v1) passed before writing
- final **120**: revised_schema 120
- independent verification: `verify_v87_holdout.py` (fresh code:
  split field, reservation profiles only, zero overlap vs all
  other files, verdict re-evaluation by parsing the rule text
  and tested value(s) back out of the prompt via
  `verify_v87_common.evaluate_rs`): **120 checked, 0 errors**
  (first run clean)

Note: `gen_corpus_v87.py`, `verify_v87_holdout.py`,
`verify_v87_rs.py` and `verify_v87_common.py` were written after
the plan commit 66845258 and are committed with this batch (same
as v20–v86 practice); no v87 generation preceded the plan commit.
No generator bring-up fixes were needed — the holdout invocation
ran clean on the first attempt.
