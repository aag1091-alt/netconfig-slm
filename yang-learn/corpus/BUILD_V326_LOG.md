# Corpus v326 build log — DEPTH tranche 323 (RS, FourHundredGigE interface-native profiles, second pass)

Plan: `yang-learn/CORPUS_V326_PLAN.md` (commit 406ac9de9,
committed BEFORE any v326 generation). RS-only tranche over the v144
FourHundredGigE interface-native ground — the SECOND RS pass over
that supply (the v282–v325 multi-pass precedent): hand-authored
deployment profiles P1338–P1343 train, P1344/P1345 holdout, each
rule a declarative predicate over one of the v144 range classes
disjoint from the v145 leaves, 15 questions per rule,
verdicts computed by the in-generator predicate and re-evaluated
independently by fresh checker code. Method: pyang facts only,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training. Supply disclosure
(plan §1): the v144 GO supply carries 111 classes (84 range / 27
enumeration); 67 of the 84 range classes are eligible under the
established selection rule (single range, width ≥6) — 24 covered
in v145, 43 remaining; this tranche takes the FIRST 24 of those 43
in `classes()` table order, leaving 19 eligible classes for a
third pass; the 17 excluded range classes (1 width<6, 16
multi-range/typedef) and all 27 enumeration classes keep their
v144 IV/SR/TE depth (derive_v326.py in hidden_files/v326probe/:
exactly 111 classes, 84 range / 27 enumeration, 75 SR/TE-eligible,
1 PRE_EXCLUDED, ALL_CLASSES_OK True). Shape: standard — 6 train
profiles × 4 rules × 15 = 360 RS records, holdout 2 profiles ×
4 rules × 15 = 120 records.

Baseline: train 213,854 / dev 13,690 / holdouts 44,972; coverage
75,194 raw / 39,780 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v326 (generated FIRST)

Generator: `gen_corpus_v326.py holdout`. Reservations: profiles
P1344/P1345 only.

- generated **120**: RS 120 (P1344 60 / P1345 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v326
- independent verification `verify_v326_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v326.py`, `verify_v326_common.py`,
`verify_v326_holdout.py` and `verify_v326_rs.py` were written
after the plan commit 406ac9de9 and are committed with this
batch (same as v20–v325 practice); no v326 generation preceded
the plan commit. The generator was adapted from
gen_corpus_v319.py (disclosed adaptations in CORPUS_V326_PLAN.md
§3) and diffed against it (normalizing the renamed tokens)
before any generation; the only differences are the intended
version/profile/supply/shape changes. No adaptation fixes were
needed during bring-up. Environment note: pyang/yangson were
reinstalled from the local pip cache this run (the VM's system
packages had been cleared); no corpus method changed.


## Batch 2 — RS (`rs_400g`)

Generator: `gen_corpus_v326.py rs_400g`. Profiles P1338–P1343.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25 (exactly the
  split predicted in plan §3 for quota 24); verdicts allowed 238 /
  not_allowed 122 (identical counts to v319's RS batch, as
  expected — same predicates and question values, new list type)
- independent verification `verify_v326_rs.py`: **360 checked,
  0 errors** (first run clean)
- holdout re-verified after the train part landed:
  **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** (RS records carry no yangson arbitration;
  base ranges are pyang facts from the v144 classes() table)
- prompt dedupes: **0** (holdout 0, RS 0)
- relabels: 0; padding: none
- IV / SR/TE / PM / PV: not generated in this tranche — RS
  only; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +335 / dev +25; holdout-v326 120
- corpus total after v326: **train 214,189** / dev 13,715 /
  holdouts 45,092
- coverage (strict, v3_coverage.py accounting): before v326
  75,194 raw / 39,780 normalized → after v326 additions
  **75,194 raw / 39,780 normalized** (flat — every RS
  rule-target leaf was already evidenced by v144; 97.6% of
  the 77,026 goal). This tranche's gain is RS depth over
  24 further classes, reported as such.
- manifest: `corpus/manifest_v326_addendum.json`
- git freeze check: no v1–v325 corpus file modified by this
  build (all v326 work in new files)
- MILESTONE: with v326 the FourHundredGigE interface-native
  tree has RS depth over 48 of its 67 eligible v144 range
  classes cumulatively (24 in v145, 24 here). What remains on
  this supply: 19 eligible range classes for a third RS pass
  (next frontier, in first-pass order), then the
  ospfv3-under-FourHundredGigE supply (the
  isis-under-FourHundredGigE and ipv6-under-FourHundredGigE
  supplies' first-pass RS coverage to be machine-checked when
  their turn comes); L2LISP-subinterface /
  MFR-subinterface remain blocked
  (companion parents are reserved holdout lists).
  Blockers unchanged (B1, VRF_DEF_MUST, PCS_PARENT_MUST,
  NO_RENDERER); reserved pools stay holdout-only; no training
  launched in this generation tranche, $0 spend. Corpus growth
  since the last trained snapshot (v270, 195,635 train):
  +18,554 train records.
