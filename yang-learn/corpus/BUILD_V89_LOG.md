# Corpus v89 build log — DEPTH tranche 87 (RS, errdisable + pnp + system + mac + service-template + mac-address-table + username profiles)

Plan: `yang-learn/CORPUS_V89_PLAN.md` (commit 217580e6, committed
BEFORE any v89 generation). RS-only tranche over the v88
errdisable/pnp/system/mac/service-template/mac-address-table/
username ground: hand-authored deployment profiles P279–P284
train, P285/P286 holdout, each rule a declarative predicate over
one (or two) of the v88 range classes, 15 questions per rule,
verdicts computed by the in-generator predicate and re-evaluated
independently by fresh checker code. Method: pyang facts only,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training. Supply disclosure
(plan §0/§1): the v88 GO supply carries 36 range classes, so the
24 train rules use 25 distinct leaves with no reuse anywhere in
train; within-profile leaf-disjointness holds in full.

Baseline: train 112,638 / dev 5,392 / holdouts 13,307; coverage
75,104 raw / 39,768 normalized (97.5% of the 77,026 goal).

## Batch 1 — Holdout-v89 (2026-12-05)

Generator: `gen_corpus_v89.py holdout`. Profiles P285/P286 only
(plan §2), generated BEFORE any train part.

- generated **120**: RS 120 (2 profiles × 4 rules × 15)
- prompt-overlap dedupes **0** — zero-overlap gate inside the
  generator (against all v1–v88 train/dev files, parts, holdouts,
  bench v1) passed before writing
- final **120**: revised_schema 120
- independent verification: `verify_v89_holdout.py` (fresh code:
  split field, reservation profiles only, zero overlap vs all
  other files, verdict re-evaluation by parsing the rule text
  and tested value(s) back out of the prompt via
  `verify_v89_common.evaluate_rs`): **120 checked, 0 errors**
  (first run clean)

Note: `gen_corpus_v89.py`, `verify_v89_holdout.py`,
`verify_v89_rs.py` and `verify_v89_common.py` were written after
the plan commit 217580e6 and are committed with this batch (same
as v20–v88 practice); no v89 generation preceded the plan commit.
No generator bring-up fixes were needed — the holdout invocation
ran clean on the first attempt.

## Batch 2 — RS errdisable+pnp+system+mac+service-template+mac-address-table+username (2026-12-05)

Generator: `gen_corpus_v89.py rs_sys`. Profiles P279–P284
(plan §2).

- generated **360** records (6 profiles × 4 rules × 15)
- prompt dedupes **0**
- final **360**: revised_schema 360; verdicts allowed 225 /
  not_allowed 135; splits train 335 / dev 25 (quota 24, exactly
  the planned split)
- independent verification `verify_v89_rs.py` (fresh code: zero
  overlap vs prior files and holdout-v89, no holdout profile,
  verdict re-evaluation from prompt text): **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: 120 checked, 0 errors
