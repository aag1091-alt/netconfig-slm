# Corpus v292 build log — DEPTH tranche 289 (RS, GigabitEthernet interface-native profiles, third pass, final)

Plan: `yang-learn/CORPUS_V292_PLAN.md` (commit db89f3679, committed
BEFORE any v292 generation). RS-only tranche over the v93
GigabitEthernet interface-native ground — the THIRD and FINAL RS
pass over that supply (the v282–v291 multi-pass precedent):
hand-authored deployment profiles P1113–P1118 train, P1119/P1120
holdout, each rule a declarative predicate over one of the v93
range classes disjoint from the v94 first-pass and v291
second-pass leaves, 15 questions per rule, verdicts computed by
the in-generator predicate and re-evaluated independently by
fresh checker code. Method: pyang facts only, fresh reserved
holdout first with zero overlap, independent verification per
batch, direct-to-main commits, no Co-Authored-By trailer, $0
spend, no training. Shape disclosure (plan header): only 21
eligible range classes remain, so the train part is five
4-rule profiles plus one final 1-rule profile = 315 records
(not the standard 360; no leaf reused and no ineligible leaf
admitted to pad it — the v290 final-partial precedent).
Supply disclosure (plan §1): the v93 GO supply carries 113
classes (86 range / 27 enumeration); 69 of the 86 range classes
have RS depth after this tranche (24 v94 + 24 v291 + 21 here) —
every class eligible under the established selection rule
(single range, width ≥6); the remaining 17 range leaves are
width<6 / multi-range / typedef-chained (excluded until a rule
covers them), and the 27 enumeration classes keep their v93
IV/SR/TE depth (derive_v292.py in hidden_files/v292probe/:
exactly 113 classes, 86 range / 27 enumeration, 77
SR/TE-eligible, 1 PRE_EXCLUDED, ALL_CLASSES_OK True).

Baseline: train 205,174 / dev 13,025 / holdouts 41,267; coverage
75,194 raw / 39,780 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v292 (generated FIRST)

Generator: `gen_corpus_v292.py holdout`. Reservations: profiles
P1119/P1120 only.

- generated **120**: RS 120 (P1119 60 / P1120 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v292
- independent verification `verify_v292_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v292.py`, `verify_v292_common.py`,
`verify_v292_holdout.py` and `verify_v292_rs.py` were written
after the plan commit db89f3679 and are committed with this
batch (same as v20–v291 practice); no v292 generation preceded
the plan commit. The generator was adapted from
gen_corpus_v291.py (disclosed adaptations in CORPUS_V292_PLAN.md
§3) and diffed against it (normalizing the renamed tokens)
before any generation; the only differences are the intended
version/profile/supply/shape changes.

## Batch 2 — RS (`rs_gi`)

Generator: `gen_corpus_v292.py rs_gi`. Profiles P1113–P1118.

- generated **315**; prompt dedupes **0**
- final **315**: splits train 290 / dev 25 (exactly the
  split predicted in plan §3 for quota 21); verdicts allowed 201 /
  not_allowed 114
- independent verification `verify_v292_rs.py`: **315 checked,
  0 errors** (first run clean)
- holdout re-verified after the train part landed:
  **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** (RS records carry no yangson arbitration;
  base ranges are pyang facts from the v93 classes() table)
- prompt dedupes: **0** (holdout 0, RS 0)
- relabels: 0; padding: none
- IV / SR/TE / PM / PV: not generated in this tranche — RS
  only; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +290 / dev +25; holdout-v292 120
- corpus total after v292: **train 205,464** / dev 13,050 /
  holdouts 41,387
- coverage (strict, v3_coverage.py accounting): before v292
  75,194 raw / 39,780 normalized → after v292 additions
  **75,194 raw / 39,780 normalized** (flat — every RS
  rule-target leaf was already evidenced by v93; 97.6% of
  the 77,026 goal). This tranche's gain is RS depth over
  21 further classes, reported as such.
- manifest: `corpus/manifest_v292_addendum.json`
- git freeze check: no v1–v291 corpus file modified by this
  build (all v292 work in new files)
- MILESTONE: with v292 the GigabitEthernet interface-native
  tree has RS depth over 69 of the 86 v93 range classes
  cumulatively (24 in v94, 24 in v291, 21 here) — every range
  class eligible under the established selection rule now has
  RS depth, and the eligible RS supply of this tree is
  EXHAUSTED. What remains on this supply: the 17 width<6 /
  multi-range / typedef-chained leaves (excluded until a
  rule covers them) and the 27 enumeration classes (v93
  IV/SR/TE depth only); other first-pass supplies likewise
  carry eligible RS remainders, then cross-family
  compositions; L2LISP-subinterface / MFR-subinterface
  remain blocked (companion parents are reserved holdout
  lists). Blockers unchanged (B1, VRF_DEF_MUST,
  PCS_PARENT_MUST, NO_RENDERER); reserved pools stay
  holdout-only; training held, $0 spend.
