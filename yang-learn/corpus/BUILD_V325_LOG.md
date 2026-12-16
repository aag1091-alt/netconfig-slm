# Corpus v325 build log — DEPTH tranche 322 (RS, ip-under-TwoHundredGigE profiles, second pass, final partial)

Plan: `yang-learn/CORPUS_V325_PLAN.md` (commit f75cd440f,
committed BEFORE any v325 generation). RS-only tranche over the v140
ip-under-TwoHundredGigE ground — the SECOND and FINAL RS pass over
that supply (the v282–v324 multi-pass precedent): hand-authored
deployment profiles P1333–P1335 train, P1336/P1337 holdout, each
rule a declarative predicate over one of the v140 range classes
disjoint from the v141 leaves, 15 questions per rule,
verdicts computed by the in-generator predicate and re-evaluated
independently by fresh checker code. Method: pyang facts only,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training. Supply disclosure
(plan §1): the v140 GO supply carries 35 classes (35 range / 0
enumeration); 34 of the 35 range classes have RS depth after
this tranche (24 v141 + 10 here) — this tranche takes ALL
10 of the classes that remained eligible under the
established selection rule (single range, width ≥6) after v141,
in `classes()` table order; the one remaining range class
(igmp/version, uint8 1..3, width<6) keeps its v140 IV/SR/TE
depth (derive_v325.py in hidden_files/v325probe/: exactly 35
classes, 35 range / 0 enumeration, 27 SR/TE-eligible, 0
PRE_EXCLUDED, ALL_CLASSES_OK True). Shape disclosure (plan §1,
the v318 final-pass precedent): only 10 eligible leaves remain,
so this tranche is 3 train profiles (4+4+2 rules) × 15 = 150 RS
records and the holdout keeps the standard 2 profiles × 4 rules
× 15 = 120 records — no leaf reused
and no ineligible leaf admitted to pad it to the standard shape.

Baseline: train 213,674 / dev 13,680 / holdouts 44,852; coverage
75,194 raw / 39,780 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v325 (generated FIRST)

Generator: `gen_corpus_v325.py holdout`. Reservations: profiles
P1336/P1337 only.

- generated **120**: RS 120 (P1336 60 / P1337 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v325
- independent verification `verify_v325_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v325.py`, `verify_v325_common.py`,
`verify_v325_holdout.py` and `verify_v325_rs.py` were written
after the plan commit f75cd440f and are committed with this
batch (same as v20–v324 practice); no v325 generation preceded
the plan commit. The generator was adapted from
gen_corpus_v318.py (disclosed adaptations in CORPUS_V325_PLAN.md
§3) and diffed against it (normalizing the renamed tokens)
before any generation; the only differences are the intended
version/profile/supply/shape changes. No adaptation fixes were
needed during bring-up.

## Batch 2 — RS (`rs_200ip`)

Generator: `gen_corpus_v325.py rs_200ip`. Profiles P1333–P1335.

- generated **150**; prompt dedupes **0**
- final **150**: splits train 140 / dev 10 (exactly the
  split predicted in plan §3 for quota 10); verdicts allowed 99 /
  not_allowed 51
- independent verification `verify_v325_rs.py`: **150 checked,
  0 errors** (first run clean)
- holdout re-verified after the train part landed:
  **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** (RS records carry no yangson arbitration;
  base ranges are pyang facts from the v140 classes() table)
- prompt dedupes: **0** (holdout 0, RS 0)
- relabels: 0; padding: none
- IV / SR/TE / PM / PV: not generated in this tranche — RS
  only; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +140 / dev +10; holdout-v325 120
- corpus total after v325: **train 213,854** / dev 13,690 /
  holdouts 44,972
- coverage (strict, v3_coverage.py accounting): before v325
  75,194 raw / 39,780 normalized → after v325 additions
  **75,194 raw / 39,780 normalized** (flat — every RS
  rule-target leaf was already evidenced by v140; 97.6% of
  the 77,026 goal). This tranche's gain is RS depth over
  10 further classes, reported as such.
- manifest: `corpus/manifest_v325_addendum.json`
- git freeze check: no v1–v324 corpus file modified by this
  build (all v325 work in new files)
- MILESTONE: with v325 the ip-under-TwoHundredGigE
  tree has RS depth over ALL 34 of its 35 v140 range classes
  cumulatively (24 in v141, 10 here), and the eligible RS
  supply of that tree under the established selection rule is
  EXHAUSTED. What remains on this
  supply: the width<6 igmp/version range class (v140 IV/SR/TE
  depth only). With v325 every TwoHundredGigE supply in
  the established order (native v134, ospfv3 v136, isis v138,
  ip v140, ipv6 v142) has now had its eligible RS supply
  exhausted or was fully RS-covered in its first pass; the
  next tranche follows the established supply order to the
  next supply with eligible remainder — the
  FourHundredGigE interface-native supply (v144, first RS
  pass v145) for its second pass; L2LISP-subinterface /
  MFR-subinterface remain blocked
  (companion parents are reserved holdout lists).
  Blockers unchanged (B1, VRF_DEF_MUST, PCS_PARENT_MUST,
  NO_RENDERER); reserved pools stay holdout-only; no training
  launched in this generation tranche, $0 spend. Corpus growth
  since the last trained snapshot (v270, 195,635 train):
  +18,219 train records.
