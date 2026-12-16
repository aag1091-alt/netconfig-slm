# Corpus v331 build log — DEPTH tranche 328 (RS, ospfv3-under-FourHundredGigE profile, fifth pass, final partial)

Plan: `yang-learn/CORPUS_V331_PLAN.md` (commit 3fd9b63b8,
committed BEFORE any v331 generation). RS-only tranche over the v146
ospfv3-under-FourHundredGigE ground — the FIFTH and FINAL RS pass over
that supply (the v282–v330 multi-pass precedent): hand-authored
deployment profile P1377 train, P1378 holdout, each
rule a declarative predicate over one of the v146 range classes
disjoint from the v147+v328+v329+v330 leaves, 15 questions per rule,
verdicts computed by the in-generator predicate and re-evaluated
independently by fresh checker code. Method: pyang facts only,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training. Supply disclosure
(plan §1): the v146 GO supply carries 103 classes (99 range / 4
enumeration); 99 of the 99 range classes have RS depth after
this tranche (24 v147 + 24 v328 + 24 v329 + 24 v330 + 3 here) — this tranche takes ALL
3 of the classes that remained eligible under the
established selection rule (single range, width ≥6) after v147+v328+v329+v330,
in `classes()` table order; the 4 enumeration classes keep their v146 IV/SR/TE
depth (derive_v331.py in hidden_files/v331probe/: exactly 103
classes, 99 range / 4 enumeration, 67 SR/TE-eligible, 0
PRE_EXCLUDED, ALL_CLASSES_OK True; the 3 selected relative
paths are identical to the v324 fifth/final-pass selection after
list-type normalization). Shape disclosure (plan §1,
the v290/v296/v303/v317 final-partial precedent): only 3 eligible leaves remain,
so this tranche is 1 train profile × 3 rules × 15 = 45 RS records
and 1 holdout profile × 3 rules × 15 = 45 records — no leaf reused
and no ineligible leaf admitted to pad it to the standard shape.

Baseline: train 215,459 / dev 13,810 / holdouts 45,572; coverage
75,194 raw / 39,780 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v331 (generated FIRST)

Generator: `gen_corpus_v331.py holdout`. Reservations: profile
P1378 only.

- generated **45**: RS 45 (P1378 45)
- prompt-overlap drops **0**
- final **45**: split held_out_v331
- independent verification `verify_v331_holdout.py`: **45
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v331.py`, `verify_v331_common.py`,
`verify_v331_holdout.py` and `verify_v331_rs.py` were written
after the plan commit 3fd9b63b8 and are committed with this
batch (same as v20–v330 practice); no v331 generation preceded
the plan commit. The generator was adapted from
gen_corpus_v324.py (disclosed adaptations in CORPUS_V331_PLAN.md
§3) and diffed against it (normalizing the renamed tokens)
before any generation; the only differences are the intended
version/profile/supply/shape changes (the v324 paths-comment
pass list, which read v324 in place of v323, is corrected to
v330 in the v331 comment). No adaptation fixes were
needed during bring-up.

## Batch 2 — RS (`rs_400ospf`)

Generator: `gen_corpus_v331.py rs_400ospf`. Profile P1377.

- generated **45**; prompt dedupes **0**
- final **45**: splits train 40 / dev 5 (exactly the
  split predicted in plan §3 for quota 3); verdicts allowed 30 /
  not_allowed 15
- independent verification `verify_v331_rs.py`: **45 checked,
  0 errors** (first run clean)
- holdout re-verified after the train part landed:
  **45 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** (RS records carry no yangson arbitration;
  base ranges are pyang facts from the v146 classes() table)
- prompt dedupes: **0** (holdout 0, RS 0)
- relabels: 0; padding: none
- IV / SR/TE / PM / PV: not generated in this tranche — RS
  only; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +40 / dev +5; holdout-v331 45
- corpus total after v331: **train 215,499** / dev 13,815 /
  holdouts 45,617
- coverage (strict, v3_coverage.py accounting): before v331
  75,194 raw / 39,780 normalized → after v331 additions
  **75,194 raw / 39,780 normalized** (flat — every RS
  rule-target leaf was already evidenced by v146; 97.6% of
  the 77,026 goal). This tranche's gain is RS depth over
  3 further classes, reported as such.
- manifest: `corpus/manifest_v331_addendum.json`
- git freeze check: no v1–v330 corpus file modified by this
  build (all v331 work in new files)
- MILESTONE: with v331 the ospfv3-under-FourHundredGigE
  tree has RS depth over ALL 99 of its 99 v146 range classes
  cumulatively (24 in v147, 24 in v328, 24 in v329, 24 in v330, 3 here), and the eligible RS
  supply of that tree under the established selection rule is
  EXHAUSTED. What remains on this
  supply: the 4 enumeration classes (v146 IV/SR/TE depth
  only); the
  isis-under-FourHundredGigE (v148/v149) and
  ipv6-under-FourHundredGigE (v152/v153) supplies were fully
  RS-covered in their first passes, so the next frontier is
  the ip-under-FourHundredGigE second/final pass (v150 supply,
  first RS pass v151), in first-pass order;
  L2LISP-subinterface /
  MFR-subinterface remain blocked
  (companion parents are reserved holdout lists). Blockers
  unchanged (B1, VRF_DEF_MUST, PCS_PARENT_MUST, NO_RENDERER);
  reserved pools stay holdout-only; no training
  launched in this generation tranche, $0 spend. Corpus growth
  since the last trained snapshot (v270, 195,635 train):
  +19,864 train records.
