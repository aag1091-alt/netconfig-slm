# Corpus v323 build log — DEPTH tranche 320 (RS, ospfv3-under-TwoHundredGigE profiles, fourth pass)

Plan: `yang-learn/CORPUS_V323_PLAN.md` (commit db5eb17eb,
committed BEFORE any v323 generation). RS-only tranche over the v136
ospfv3-under-TwoHundredGigE ground — the FOURTH RS pass over
that supply (the v314–v317 / v321 multi-pass precedent): hand-authored
deployment profiles P1323–P1328 train, P1329/P1330 holdout, each
rule a declarative predicate over one of the v136 range classes
disjoint from the v137+v321+v322 leaves, 15 questions per rule,
verdicts computed by the in-generator predicate and re-evaluated
independently by fresh checker code. Method: pyang facts only,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training. Supply disclosure
(plan §1): the v136 GO supply carries 103 classes (99 range / 4
enumeration); 99 of the range classes are eligible under the
established selection rule (single range, width ≥6) — 24 covered
in v137, 24 in v321 and 24 in v322, and this tranche takes the FIRST 24 of the 27 that
remain, in `classes()` table order, leaving 3 eligible classes
for the final pass; all 4 enumeration classes keep their
v136 IV/SR/TE depth (derive_v323.py in hidden_files/v323probe/:
exactly 103 classes, 99 range / 4 enumeration, 67 SR/TE-eligible,
0 PRE_EXCLUDED, ALL_CLASSES_OK True). Shape: standard — 6 train
profiles × 4 rules × 15 = 360 RS records, holdout 2 profiles ×
4 rules × 15 = 120 records.

Baseline: train 213,339 / dev 13,650 / holdouts 44,687; coverage
75,194 raw / 39,780 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v323 (generated FIRST)

Generator: `gen_corpus_v323.py holdout`. Reservations: profiles
P1329/P1330 only.

- generated **120**: RS 120 (P1329 60 / P1330 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v323
- independent verification `verify_v323_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v323.py`, `verify_v323_common.py`,
`verify_v323_holdout.py` and `verify_v323_rs.py` were written
after the plan commit db5eb17eb and are committed with this
batch (same as v20–v322 practice); no v323 generation preceded
the plan commit. The generator was adapted from
gen_corpus_v322.py (disclosed adaptations in CORPUS_V323_PLAN.md
§3) and diffed against it (normalizing the renamed tokens)
before any generation; the only differences are the intended
version/profile/supply/shape changes. No bring-up fixes were
needed before generation.

## Batch 2 — RS (`rs_200ospf`)

Generator: `gen_corpus_v323.py rs_200ospf`. Profiles P1323–P1328.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25 (exactly the
  split predicted in plan §3 for quota 24); verdicts allowed 231 /
  not_allowed 129
- independent verification `verify_v323_rs.py`: **360 checked,
  0 errors** (first run clean)
- holdout re-verified after the train part landed:
  **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** (RS records carry no yangson arbitration;
  base ranges are pyang facts from the v136 classes() table)
- prompt dedupes: **0** (holdout 0, RS 0)
- relabels: 0; padding: none
- IV / SR/TE / PM / PV: not generated in this tranche — RS
  only; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +335 / dev +25; holdout-v323 120
- corpus total after v323: **train 213,674** / dev 13,675 /
  holdouts 44,807
- coverage (strict, v3_coverage.py accounting): before v323
  75,194 raw / 39,780 normalized → after v323 additions
  **75,194 raw / 39,780 normalized** (flat — every RS
  rule-target leaf was already evidenced by v136; 97.6% of
  the 77,026 goal). This tranche's gain is RS depth over
  24 further classes, reported as such.
- manifest: `corpus/manifest_v323_addendum.json`
- git freeze check: no v1–v322 corpus file modified by this
  build (all v323 work in new files)
- MILESTONE: with v323 the ospfv3-under-TwoHundredGigE
  tree has RS depth over 96 of its 99 range classes
  cumulatively (24 in v137, 24 in v321, 24 in v322, 24 here), and 3 eligible range
  classes remain for the final RS pass over this supply
  (next frontier, in first-pass order); the 4 enumeration
  classes keep their v136 IV/SR/TE depth; then the
  isis-under-TwoHundredGigE v138 and ipv6-under-TwoHundredGigE
  v142 supplies were fully RS-covered in their first passes,
  v139/v143 — machine-checked in the v319 derivation, so after
  this supply the TwoHundredGigE protocol supplies follow in
  first-pass order; L2LISP-subinterface / MFR-subinterface remain blocked
  (companion parents are reserved holdout lists). Blockers
  unchanged (B1, VRF_DEF_MUST, PCS_PARENT_MUST, NO_RENDERER);
  reserved pools stay holdout-only; no training launched in
  this generation tranche, $0 spend. Corpus growth since the
  last trained snapshot (v270, 195,635 train): +18,039 train
  records.
