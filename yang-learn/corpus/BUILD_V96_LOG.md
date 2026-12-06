# Corpus v96 build log — DEPTH tranche 94 (RS, ospfv3-under-GigabitEthernet profiles)

Plan: `yang-learn/CORPUS_V96_PLAN.md` (commit 96c7d837, committed
BEFORE any v96 generation). RS-only tranche over the v95 ospfv3
ground: hand-authored deployment profiles P303–P308 train,
P309/P310 holdout, each rule a declarative predicate over one of
the v95 range classes, 15 questions per rule, verdicts computed
by the in-generator predicate and re-evaluated independently by
fresh checker code. Method: pyang facts only, fresh reserved
holdout first with zero overlap, independent verification per
batch, direct-to-main commits, no Co-Authored-By trailer, $0 spend,
no training. Supply disclosure (plan §0/§1): the v95 GO supply
carries 99 range classes, so the 24 train rules use 24 distinct
leaves with no reuse anywhere in train; within-profile
leaf-disjointness holds in full. All 24 chosen leaves were
re-verified in the wide pyang supply before generation: present,
ranges identical to the plan §1 list, must/when empty on every leaf.

Baseline: train 117,161 / dev 5,624 / holdouts 14,585; coverage
75,111 raw / 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — Holdout-v96 (2026-12-05)

Generator: `gen_corpus_v96.py holdout`. Profiles P309/P310 only
(plan §2), generated BEFORE any train part.

- generated **120**: RS 120 (2 profiles × 4 rules × 15)
- prompt-overlap dedupes **0** — zero-overlap gate inside the
  generator (against all v1–v95 train/dev files, parts, holdouts,
  bench v1) passed before writing
- final **120**: revised_schema 120
- independent verification: `verify_v96_holdout.py` (fresh code:
  split field, reservation profiles only, zero overlap vs all
  other files, verdict re-evaluation by parsing the rule text
  and tested value back out of the prompt via
  `verify_v96_common.evaluate_rs`): **120 checked, 0 errors**
  (first run clean)

Note: `gen_corpus_v96.py`, `verify_v96_holdout.py`,
`verify_v96_rs.py` and `verify_v96_common.py` were written after
the plan commit 96c7d837 and are committed with this batch (same
as v20–v95 practice); no v96 generation preceded the plan commit.
No bring-up fixes were needed: the generator and verifiers ran
clean on their first invocations.

## Batch 2 — RS ospfv3 (2026-12-05)

Generator: `gen_corpus_v96.py rs_gi`. Profiles P303–P308
(plan §2).

- generated **360** records (6 profiles × 4 rules × 15)
- prompt dedupes **0**
- final **360**: revised_schema 360; verdicts allowed 233 /
  not_allowed 127; splits train 335 / dev 25 (quota 24, exactly
  the planned split)
- independent verification `verify_v96_rs.py` (fresh code: zero
  overlap vs prior files and holdout-v96, no holdout profile,
  verdict re-evaluation from prompt text): **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: 120 checked, 0 errors

## Drops summary (whole build)

- yangson drops: n/a — RS records carry `validation: {tool: none}`
  (profile rules, not base schema; v23–v94 precedent)
- prompt-collision dedupes: holdout 0, RS 0
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV/SR/TE ospfv3-under-Gi depth was v95; PM breadth exhausted
  at v21, PV NO_RENDERER
