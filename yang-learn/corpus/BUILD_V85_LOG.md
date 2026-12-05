# Corpus v85 build log — DEPTH tranche 83 (RS, snmp + login + identity + user-name profiles)

Plan: `yang-learn/CORPUS_V85_PLAN.md` (commit 441338bf, committed
BEFORE any v85 generation). RS-only tranche over the v84
snmp/login/identity/user-name ground: hand-authored deployment
profiles P263–P268 train, P269/P270 holdout, each rule a
declarative predicate over one (or two) of the v84 range classes,
15 questions per rule, verdicts computed by the in-generator
predicate and re-evaluated independently by fresh checker code.
Method: pyang facts only, fresh reserved holdout first with zero
overlap, independent verification per batch, direct-to-main
commits, no Co-Authored-By trailer, $0 spend, no training. Supply
disclosure (plan §0/§1): the v84 GO supply carries 37 range
classes, so the 24 train rules use 25 distinct leaves with no
reuse anywhere in train; within-profile leaf-disjointness holds
in full.

Baseline: train 111,003 / dev 5,232 / holdouts 12,777; coverage
75,098 raw / 39,762 normalized (97.5% of the 77,026 goal).

## Batch 1 — Holdout-v85 (2026-12-05)

Generator: `gen_corpus_v85.py holdout`. Profiles P269/P270 only
(plan §2), generated BEFORE any train part.

- generated **120**: RS 120 (2 profiles × 4 rules × 15)
- prompt-overlap dedupes **0** — zero-overlap gate inside the
  generator (against all v1–v84 train/dev files, parts, holdouts,
  bench v1) passed before writing
- final **120**: revised_schema 120
- independent verification: `verify_v85_holdout.py` (fresh code:
  split field, reservation profiles only, zero overlap vs all
  other files, verdict re-evaluation by parsing the rule text
  and tested value(s) back out of the prompt via
  `verify_v85_common.evaluate_rs`): **120 checked, 0 errors**
  (first run clean)

Note: `gen_corpus_v85.py`, `verify_v85_holdout.py`,
`verify_v85_rs.py` and `verify_v85_common.py` were written after
the plan commit 441338bf and are committed with this batch (same
as v20–v84 practice); no v85 generation preceded the plan commit.
No generator bring-up fixes were needed — the holdout invocation
ran clean on the first attempt.

## Batch 2 — RS snmp+login+identity+user-name (2026-12-05)

Generator: `gen_corpus_v85.py rs_sliu`. Profiles P263–P268
(plan §2).

- generated **360** records (6 profiles × 4 rules × 15)
- prompt dedupes **0**
- final **360**: revised_schema 360; verdicts allowed 229 /
  not_allowed 131; splits train 335 / dev 25 (quota 24, exactly
  the planned split)
- independent verification `verify_v85_rs.py` (fresh code: zero
  overlap vs prior files and holdout-v85, no holdout profile,
  verdict re-evaluation from prompt text): **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: 120 checked, 0 errors

## Drops summary (whole build)

- yangson drops: n/a — RS records carry `validation: {tool: none}`
  (profile rules, not base schema; v23–v83 precedent)
- prompt-collision dedupes: holdout 0, RS 0
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche — IV/SR/TE
  snmp+login+identity+user-name depth was v84; PM breadth
  exhausted at v21, PV NO_RENDERER
