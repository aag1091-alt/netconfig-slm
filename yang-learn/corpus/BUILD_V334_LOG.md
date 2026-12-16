# Corpus v334 build log — DEPTH tranche 331 (RS, FastEthernet interface-native profiles, third pass, final)

Plan: `yang-learn/CORPUS_V334_PLAN.md` (commit 36152f99e,
committed BEFORE any v334 generation). RS-only tranche over the v154
FastEthernet interface-native ground — the THIRD and FINAL RS pass
over that supply (the v282–v333 multi-pass precedent): hand-authored
deployment profiles P1392–P1397 train, P1398/P1399 holdout, each
rule a declarative predicate over one of the v154 range classes
disjoint from the v155+v333 leaves, 15 questions per rule,
verdicts computed by the in-generator predicate and re-evaluated
independently by fresh checker code. Method: pyang facts only,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training. Supply disclosure
(plan §1): the v154 GO supply carries 113 classes (86 range / 27
enumeration); 69 of the 86 range classes are eligible under the
established selection rule (single range, width ≥6) — 24 covered
in v155, 24 in v333, ALL 21 remaining here; the 17 excluded range
classes (1 width<6, 16 multi-range/typedef) and all 27 enumeration
classes keep their v154 IV/SR/TE depth (derive_v334.py in
hidden_files/v334probe/: exactly 113 classes, 86 range / 27
enumeration, 77 SR/TE-eligible, 1 PRE_EXCLUDED, ALL_CLASSES_OK True;
highest profile id in use before this tranche = P1391,
machine-checked in the same derivation). Shape: disclosed in the
plan following the v292 final-pass precedent — 21 rules fill five
4-rule profiles plus one final 1-rule profile = 315 RS records
(not the standard 360; no leaf reused and no ineligible leaf
admitted to pad it), holdout 2 profiles × 4 rules × 15 = 120
records.

Baseline: train 215,974 / dev 13,850 / holdouts 45,857; coverage
75,194 raw / 39,780 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v334 (generated FIRST)

Generator: `gen_corpus_v334.py holdout`. Reservations: profiles
P1398/P1399 only.

- generated **120**: RS 120 (P1398 60 / P1399 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v334
- independent verification `verify_v334_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v334.py`, `verify_v334_common.py`,
`verify_v334_holdout.py` and `verify_v334_rs.py` were written
after the plan commit 36152f99e and are committed with this
batch (same as v20–v333 practice); no v334 generation preceded
the plan commit. The generator was adapted from
gen_corpus_v333.py (disclosed adaptations in CORPUS_V334_PLAN.md
§3) and diffed against it (normalizing the renamed tokens)
before any generation; the only differences are the intended
version/profile/supply/shape changes. No adaptation fixes were
needed during bring-up.

## Batch 2 — RS (`rs_fe`)

Generator: `gen_corpus_v334.py rs_fe`. Profiles P1392–P1397.

- generated **315**; prompt dedupes **0**
- final **315**: splits train 290 / dev 25 (exactly the
  split predicted in plan §3 for quota 21); verdicts allowed 201 /
  not_allowed 114 (identical counts to v292's RS batch, as
  expected — the predicate/question-value patterns are carried
  from v292 in the same rule slots, new list type authored to
  the same design)
- independent verification `verify_v334_rs.py`: **315 checked,
  0 errors** (first run clean)
- holdout re-verified after the train part landed:
  **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** (RS records carry no yangson arbitration;
  base ranges are pyang facts from the v154 classes() table)
- prompt dedupes: **0** (holdout 0, RS 0)
- relabels: 0; padding: none
- IV / SR/TE / PM / PV: not generated in this tranche — RS
  only; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +290 / dev +25; holdout-v334 120
- corpus total after v334: **train 216,264** / dev 13,875 /
  holdouts 45,977
- coverage (strict, v3_coverage.py accounting): before v334
  75,194 raw / 39,780 normalized → after v334 additions
  **75,194 raw / 39,780 normalized** (flat — every RS
  rule-target leaf was already evidenced by v154; 97.6% of
  the 77,026 goal). This tranche's gain is RS depth over
  21 further classes, reported as such.
- manifest: `corpus/manifest_v334_addendum.json`
- git freeze check: no v1–v333 corpus file modified by this
  build (all v334 work in new files)
- MILESTONE: with v334 the FastEthernet interface-native
  tree has RS depth over 69 of its 86 v154 range classes
  cumulatively (24 in v155, 24 in v333, 21 here) — every range
  class eligible under the established selection rule now has
  RS depth, and the eligible RS supply of this tree is
  EXHAUSTED. What remains on this supply: the 17 width<6 /
  multi-range / typedef-chained leaves (excluded until a
  rule covers them) and the 27 enumeration classes (v154
  IV/SR/TE depth only). Next frontier: the remaining
  FastEthernet supplies in first-pass order (ospfv3-under-
  FastEthernet and the other protocol supplies of the
  FastEthernet tree), then the other first-pass supplies;
  L2LISP-subinterface /
  MFR-subinterface remain blocked
  (companion parents are reserved holdout lists).
  Blockers unchanged (B1, VRF_DEF_MUST, PCS_PARENT_MUST,
  NO_RENDERER); reserved pools stay holdout-only; no training
  launched in this generation tranche, $0 spend. Corpus growth
  since the last trained snapshot (v270, 195,635 train):
  +20,629 train records.
