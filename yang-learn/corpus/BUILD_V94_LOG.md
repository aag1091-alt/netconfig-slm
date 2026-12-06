# Corpus v94 build log — DEPTH tranche 92 (RS, GigabitEthernet interface-native profiles)

Plan: `yang-learn/CORPUS_V94_PLAN.md` (commit f53ebd98, committed
BEFORE any v94 generation). RS-only tranche over the v93
GigabitEthernet ground: hand-authored deployment profiles P295–P300
train, P301/P302 holdout, each rule a declarative predicate over one
of the v93 range classes, 15 questions per rule, verdicts computed
by the in-generator predicate and re-evaluated independently by
fresh checker code. Method: pyang facts only, fresh reserved
holdout first with zero overlap, independent verification per
batch, direct-to-main commits, no Co-Authored-By trailer, $0 spend,
no training. Supply disclosure (plan §0/§1): the v93 GO supply
carries 86 range classes, so the 24 train rules use 24 distinct
leaves with no reuse anywhere in train; within-profile
leaf-disjointness holds in full.

Baseline: train 115,472 / dev 5,546 / holdouts 14,133; coverage
75,111 raw / 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — Holdout-v94 (2026-12-05)

Generator: `gen_corpus_v94.py holdout`. Profiles P301/P302 only
(plan §2), generated BEFORE any train part.

- generated **120**: RS 120 (2 profiles × 4 rules × 15)
- prompt-overlap dedupes **0** — zero-overlap gate inside the
  generator (against all v1–v93 train/dev files, parts, holdouts,
  bench v1) passed before writing
- final **120**: revised_schema 120
- independent verification: `verify_v94_holdout.py` (fresh code:
  split field, reservation profiles only, zero overlap vs all
  other files, verdict re-evaluation by parsing the rule text
  and tested value back out of the prompt via
  `verify_v94_common.evaluate_rs`): **120 checked, 0 errors**
  (first run clean)

Note: `gen_corpus_v94.py`, `verify_v94_holdout.py`,
`verify_v94_rs.py` and `verify_v94_common.py` were written after
the plan commit f53ebd98 and are committed with this batch (same
as v20–v93 practice); no v94 generation preceded the plan commit.
One bring-up fix, disclosed: the first holdout invocation carried
the v91 template's scenario-group prefixes (rs91/hrs91) in the
`scenario_group` field only — the generator constants were
corrected to rs94/hrs94 and the holdout regenerated before this
commit; prompts, values and verdicts were unchanged (re-verified
0 errors after regeneration).

## Batch 2 — RS GigabitEthernet (2026-12-05)

Generator: `gen_corpus_v94.py rs_gi`. Profiles P295–P300
(plan §2).

- generated **360** records (6 profiles × 4 rules × 15)
- prompt dedupes **0**
- final **360**: revised_schema 360; verdicts allowed 231 /
  not_allowed 129; splits train 335 / dev 25 (quota 24, exactly
  the planned split)
- independent verification `verify_v94_rs.py` (fresh code: zero
  overlap vs prior files and holdout-v94, no holdout profile,
  verdict re-evaluation from prompt text): **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: 120 checked, 0 errors

## Drops summary (whole build)

- yangson drops: n/a — RS records carry `validation: {tool: none}`
  (profile rules, not base schema; v23–v91 precedent)
- prompt-collision dedupes: holdout 0, RS 0
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV/SR/TE GigabitEthernet depth was v93; PM breadth exhausted
  at v21, PV NO_RENDERER
