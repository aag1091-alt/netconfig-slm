# Corpus v83 build log — DEPTH tranche 81 (RS, clock profiles)

Plan: `yang-learn/CORPUS_V83_PLAN.md` (commit 0e002881, committed
BEFORE any v83 generation). RS-only tranche over the v82 clock
ground: hand-authored deployment profiles P255–P260 train,
P261/P262 holdout, each rule a declarative predicate over one (or
two) of the 8 v82 range classes, 15 questions per rule, verdicts
computed by the in-generator predicate and re-evaluated
independently by fresh checker code. Method: pyang facts only,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training. Supply disclosure
(plan §0/§1): only 8 range classes exist in the v82 GO supply, so
leaves are reused ACROSS profiles with different predicates,
thresholds and question values (v70/v75 pattern, extended);
within-profile leaf-disjointness holds in full. Timezone hours
RS values are drawn from 0..23, inside the −23..23 base range
(plan scope note).

Baseline: train 110,101 / dev 5,147 / holdouts 12,491; coverage
75,096 raw / 39,760 normalized (97.5% of the 77,026 goal).

## Batch 1 — Holdout-v83 (2026-12-05)

Generator: `gen_corpus_v83.py holdout`. Profiles P261/P262 only
(plan §2), generated BEFORE any train part.

- generated **120**: RS 120 (2 profiles × 4 rules × 15)
- prompt-overlap dedupes **0** — zero-overlap gate inside the
  generator (against all v1–v82 train/dev files, parts, holdouts,
  bench v1) passed before writing
- final **120**: revised_schema 120
- independent verification: `verify_v83_holdout.py` (fresh code:
  split field, reservation profiles only, zero overlap vs all
  other files, verdict re-evaluation by parsing the rule text
  and tested value(s) back out of the prompt via
  `verify_v83_common.evaluate_rs`): **120 checked, 0 errors**
  (first run clean)

Note: `gen_corpus_v83.py`, `verify_v83_holdout.py`,
`verify_v83_rs.py` and `verify_v83_common.py` were written after
the plan commit 0e002881 and are committed with this batch (same
as v20–v82 practice); no v83 generation preceded the plan commit.
No generator bring-up fixes were needed — the holdout invocation
ran clean on the first attempt.

## Batch 2 — RS clock (2026-12-05)

Generator: `gen_corpus_v83.py rs_clk`. Profiles P255–P260
(plan §2).

- generated **360** records (6 profiles × 4 rules × 15)
- prompt dedupes **0**
- final **360**: revised_schema 360; verdicts allowed 231 /
  not_allowed 129; splits train 335 / dev 25 (quota 24, exactly
  the planned v81-pattern split)
- independent verification `verify_v83_rs.py` (fresh code: zero
  overlap vs prior files and holdout-v83, no holdout profile,
  verdict re-evaluation from prompt text): **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: 120 checked, 0 errors
