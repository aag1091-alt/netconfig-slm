# Corpus v328 build log — DEPTH tranche 325 (RS, ospfv3-under-FourHundredGigE profiles, second pass)

Plan: `yang-learn/CORPUS_V328_PLAN.md` (commit b5166b709,
committed BEFORE any v328 generation). RS-only tranche over the v146
ospfv3-under-FourHundredGigE ground — the SECOND RS pass over
that supply (the v321–v324 multi-pass precedent): hand-authored
deployment profiles P1353–P1358 train, P1359/P1360 holdout, each
rule a declarative predicate over one of the v146 range classes
disjoint from the v147 leaves, 15 questions per rule,
verdicts computed by the in-generator predicate and re-evaluated
independently by fresh checker code. Method: pyang facts only,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training. Supply disclosure
(plan §1): the v146 GO supply carries 103 classes (99 range / 4
enumeration); 99 of the range classes are eligible under the
established selection rule (single range, width ≥6) — 24 covered
in v147, and this tranche takes the FIRST 24 of the 75 that
remain, in `classes()` table order, leaving 51 eligible classes
for later passes; all 4 enumeration classes keep their
v146 IV/SR/TE depth (derive_v328.py in hidden_files/v328probe/:
exactly 103 classes, 99 range / 4 enumeration, 67 SR/TE-eligible,
0 PRE_EXCLUDED, ALL_CLASSES_OK True; the 24 selected relative
paths are identical to the v321 second-pass selection after
list-type normalization). Shape: standard — 6 train
profiles × 4 rules × 15 = 360 RS records, holdout 2 profiles ×
4 rules × 15 = 120 records.

Baseline: train 214,454 / dev 13,735 / holdouts 45,212; coverage
75,194 raw / 39,780 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v328 (generated FIRST)

Generator: `gen_corpus_v328.py holdout`. Reservations: profiles
P1359/P1360 only.

- generated **120**: RS 120 (P1359 60 / P1360 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v328
- independent verification `verify_v328_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v328.py`, `verify_v328_common.py`,
`verify_v328_holdout.py` and `verify_v328_rs.py` were written
after the plan commit b5166b709 and are committed with this
batch (same as v20–v327 practice); no v328 generation preceded
the plan commit. The generator was adapted from
gen_corpus_v321.py (disclosed adaptations in CORPUS_V328_PLAN.md
§3) and diffed against it (normalizing the renamed tokens)
before any generation; the only differences are the intended
version/profile/supply/shape changes (the finalize blocker tail
is the single normalized-diff hunk). No adaptation fixes were
needed during bring-up.

## Batch 2 — RS (`rs_400ospf`)

Generator: `gen_corpus_v328.py rs_400ospf`. Profiles P1353–P1358.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25 (exactly the
  split predicted in plan §3 for quota 24); verdicts allowed 232 /
  not_allowed 128 (identical counts to v321's RS batch, as
  expected — same predicates and question values, new list type)
- independent verification `verify_v328_rs.py`: **360 checked,
  0 errors** (first run clean)
- holdout re-verified after the train part landed:
  **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** (RS records carry no yangson arbitration;
  base ranges are pyang facts from the v146 classes() table)
- prompt dedupes: **0** (holdout 0, RS 0)
- relabels: 0; padding: none
- IV / SR/TE / PM / PV: not generated in this tranche — RS
  only; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +335 / dev +25; holdout-v328 120
- corpus total after v328: **train 214,789** / dev 13,760 /
  holdouts 45,332
- coverage (strict, v3_coverage.py accounting): before v328
  75,194 raw / 39,780 normalized → after v328 additions
  **75,194 raw / 39,780 normalized** (flat — every RS
  rule-target leaf was already evidenced by v146; 97.6% of
  the 77,026 goal). This tranche's gain is RS depth over
  24 further classes, reported as such.
- manifest: `corpus/manifest_v328_addendum.json`
- git freeze check: no v1–v327 corpus file modified by this
  build (all v328 work in new files)
- MILESTONE: with v328 the ospfv3-under-FourHundredGigE
  tree has RS depth over 48 of its 99 range classes
  cumulatively (24 in v147, 24 here), and 51 eligible range
  classes remain for later RS passes over this supply
  (next frontier, in first-pass order); the 4 enumeration
  classes keep their v146 IV/SR/TE depth; the
  isis-under-FourHundredGigE (v148/v149) and
  ipv6-under-FourHundredGigE (v152/v153) supplies were fully
  RS-covered in their first passes, so after this supply's
  remaining passes the FourHundredGigE protocol supplies
  follow in first-pass order (ip-under-FourHundredGigE
  second/final pass); L2LISP-subinterface /
  MFR-subinterface remain blocked
  (companion parents are reserved holdout lists). Blockers
  unchanged (B1, VRF_DEF_MUST, PCS_PARENT_MUST, NO_RENDERER);
  reserved pools stay holdout-only; no training
  launched in this generation tranche, $0 spend. Corpus growth
  since the last trained snapshot (v270, 195,635 train):
  +19,154 train records.
