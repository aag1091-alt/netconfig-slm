# Corpus v322 build log — DEPTH tranche 319 (RS, ospfv3-under-TwoHundredGigE profiles, third pass)

Plan: `yang-learn/CORPUS_V322_PLAN.md` (commit a0ac5df3b,
committed BEFORE any v322 generation). RS-only tranche over the v136
ospfv3-under-TwoHundredGigE ground — the THIRD RS pass over
that supply (the v314–v317 / v321 multi-pass precedent): hand-authored
deployment profiles P1315–P1320 train, P1321/P1322 holdout, each
rule a declarative predicate over one of the v136 range classes
disjoint from the v137+v321 leaves, 15 questions per rule,
verdicts computed by the in-generator predicate and re-evaluated
independently by fresh checker code. Method: pyang facts only,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training. Supply disclosure
(plan §1): the v136 GO supply carries 103 classes (99 range / 4
enumeration); 99 of the range classes are eligible under the
established selection rule (single range, width ≥6) — 24 covered
in v137 and 24 in v321, and this tranche takes the FIRST 24 of the 51 that
remain, in `classes()` table order, leaving 27 eligible classes
for later passes; all 4 enumeration classes keep their
v136 IV/SR/TE depth (derive_v322.py in hidden_files/v322probe/:
exactly 103 classes, 99 range / 4 enumeration, 67 SR/TE-eligible,
0 PRE_EXCLUDED, ALL_CLASSES_OK True). Shape: standard — 6 train
profiles × 4 rules × 15 = 360 RS records, holdout 2 profiles ×
4 rules × 15 = 120 records.

Baseline: train 213,004 / dev 13,625 / holdouts 44,567; coverage
75,194 raw / 39,780 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v322 (generated FIRST)

Generator: `gen_corpus_v322.py holdout`. Reservations: profiles
P1321/P1322 only.

- generated **120**: RS 120 (P1321 60 / P1322 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v322
- independent verification `verify_v322_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v322.py`, `verify_v322_common.py`,
`verify_v322_holdout.py` and `verify_v322_rs.py` were written
after the plan commit a0ac5df3b and are committed with this
batch (same as v20–v321 practice); no v322 generation preceded
the plan commit. The generator was adapted from
gen_corpus_v321.py (disclosed adaptations in CORPUS_V322_PLAN.md
§3) and diffed against it (normalizing the renamed tokens)
before any generation; the only differences are the intended
version/profile/supply/shape changes. One bring-up fix disclosed
here: the mechanical v321→v322 token shift also rewrote
phrases that must keep referencing v321 (frozen-set ranges,
precedent lists, the second-pass supply note, the finalize
blocker text); all 11 were corrected before any generation,
no labels changed.

## Batch 2 — RS (`rs_200ospf`)

Generator: `gen_corpus_v322.py rs_200ospf`. Profiles P1315–P1320.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25 (exactly the
  split predicted in plan §3 for quota 24); verdicts allowed 231 /
  not_allowed 129
- independent verification `verify_v322_rs.py`: **360 checked,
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

- additions: train +335 / dev +25; holdout-v322 120
- corpus total after v322: **train 213,339** / dev 13,650 /
  holdouts 44,687
- coverage (strict, v3_coverage.py accounting): before v322
  75,194 raw / 39,780 normalized → after v322 additions
  **75,194 raw / 39,780 normalized** (flat — every RS
  rule-target leaf was already evidenced by v136; 97.6% of
  the 77,026 goal). This tranche's gain is RS depth over
  24 further classes, reported as such.
- manifest: `corpus/manifest_v322_addendum.json`
- git freeze check: no v1–v321 corpus file modified by this
  build (all v322 work in new files)
- MILESTONE: with v322 the ospfv3-under-TwoHundredGigE
  tree has RS depth over 72 of its 99 range classes
  cumulatively (24 in v137, 24 in v321, 24 here), and 27 eligible range
  classes remain for later RS passes over this supply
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
  this generation tranche, $0 spend.
