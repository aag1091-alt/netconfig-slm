# Corpus v324 build log — DEPTH tranche 321 (RS, ospfv3-under-TwoHundredGigE profile, fifth pass, final partial)

Plan: `yang-learn/CORPUS_V324_PLAN.md` (commit 8d1204d8f,
committed BEFORE any v324 generation). RS-only tranche over the v136
ospfv3-under-TwoHundredGigE ground — the FIFTH and FINAL RS pass over
that supply (the v282–v323 multi-pass precedent): hand-authored
deployment profile P1331 train, P1332 holdout, each
rule a declarative predicate over one of the v136 range classes
disjoint from the v137+v321+v322+v323 leaves, 15 questions per rule,
verdicts computed by the in-generator predicate and re-evaluated
independently by fresh checker code. Method: pyang facts only,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training. Supply disclosure
(plan §1): the v136 GO supply carries 103 classes (99 range / 4
enumeration); 99 of the 99 range classes have RS depth after
this tranche (24 v137 + 24 v321 + 24 v322 + 24 v323 + 3 here) — this tranche takes ALL
3 of the classes that remained eligible under the
established selection rule (single range, width ≥6) after v137+v321+v322+v323,
in `classes()` table order; the 4 enumeration classes keep their v136 IV/SR/TE
depth (derive_v324.py in hidden_files/v324probe/: exactly 103
classes, 99 range / 4 enumeration, 67 SR/TE-eligible, 0
PRE_EXCLUDED, ALL_CLASSES_OK True). Shape disclosure (plan §1,
the v290/v296/v303/v317 final-partial precedent): only 3 eligible leaves remain,
so this tranche is 1 train profile × 3 rules × 15 = 45 RS records
and 1 holdout profile × 3 rules × 15 = 45 records — no leaf reused
and no ineligible leaf admitted to pad it to the standard shape.

Baseline: train 213,674 / dev 13,675 / holdouts 44,807; coverage
75,194 raw / 39,780 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v324 (generated FIRST)

Generator: `gen_corpus_v324.py holdout`. Reservations: profile
P1332 only.

- generated **45**: RS 45 (P1332 45)
- prompt-overlap drops **0**
- final **45**: split held_out_v324
- independent verification `verify_v324_holdout.py`: **45
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v324.py`, `verify_v324_common.py`,
`verify_v324_holdout.py` and `verify_v324_rs.py` were written
after the plan commit 8d1204d8f and are committed with this
batch (same as v20–v323 practice); no v324 generation preceded
the plan commit. The generator was adapted from
gen_corpus_v323.py (disclosed adaptations in CORPUS_V324_PLAN.md
§3) and diffed against it (normalizing the renamed tokens)
before any generation; the only differences are the intended
version/profile/supply/shape changes. No bring-up fixes were
needed before generation.

## Batch 2 — RS (`rs_200ospf`)

Generator: `gen_corpus_v324.py rs_200ospf`. Profile P1331.

- generated **45**; prompt dedupes **0**
- final **45**: splits train 40 / dev 5 (exactly the
  split predicted in plan §3 for quota 3); verdicts allowed 30 /
  not_allowed 15
- independent verification `verify_v324_rs.py`: **45 checked,
  0 errors** (first run clean)
- holdout re-verified after the train part landed:
  **45 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** (RS records carry no yangson arbitration;
  base ranges are pyang facts from the v136 classes() table)
- prompt dedupes: **0** (holdout 0, RS 0)
- relabels: 0; padding: none
- IV / SR/TE / PM / PV: not generated in this tranche — RS
  only; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +40 / dev +5; holdout-v324 45
- corpus total after v324: **train 213,714** / dev 13,680 /
  holdouts 44,852
- coverage (strict, v3_coverage.py accounting): before v324
  75,194 raw / 39,780 normalized → after v324 additions
  **75,194 raw / 39,780 normalized** (flat — every RS
  rule-target leaf was already evidenced by v136; 97.6% of
  the 77,026 goal). This tranche's gain is RS depth over
  3 further classes, reported as such.
- manifest: `corpus/manifest_v324_addendum.json`
- git freeze check: no v1–v323 corpus file modified by this
  build (all v324 work in new files)
- MILESTONE: with v324 the ospfv3-under-TwoHundredGigE
  tree has RS depth over ALL 99 of its 99 v136 range classes
  cumulatively (24 in v137, 24 in v321, 24 in v322, 24 in v323, 3 here), and the eligible RS
  supply of that tree under the established selection rule is
  EXHAUSTED. What remains on this
  supply: the 4 enumeration classes (v136 IV/SR/TE depth
  only); then
  the ip-under-TwoHundredGigE supply (v140, first RS pass v141 over 24 of its 35 range leaves) awaits its second pass, per the established supply
  order (the v318 precedent: ip-under-FiftyGigabitEthernet's second/final pass followed its ospfv3 supply's exhaustion); the isis-under-TwoHundredGigE (v138) and ipv6-under-TwoHundredGigE (v142) supplies were fully RS-covered in their first passes (v139/v143 — machine-checked in the v319 derivation);
  L2LISP-subinterface / MFR-subinterface remain blocked
  (companion parents are reserved holdout lists). Blockers
  unchanged (B1, VRF_DEF_MUST, PCS_PARENT_MUST, NO_RENDERER);
  reserved pools stay holdout-only; no training launched in
  this generation tranche, $0 spend. Corpus growth since the
  last trained snapshot (v270, 195,635 train): +18,079 train
  records.
