# Corpus v315 build log — DEPTH tranche 312 (RS, ospfv3-under-FiftyGigabitEthernet profiles, third pass)

Plan: `yang-learn/CORPUS_V315_PLAN.md` (commit 1381dddd2,
committed BEFORE any v315 generation). RS-only tranche over the v126
ospfv3-under-FiftyGigabitEthernet ground — the THIRD RS pass over
that supply (the v282–v314 multi-pass precedent): hand-authored
deployment profiles P1269–P1274 train, P1275/P1276 holdout, each
rule a declarative predicate over one of the v126 range classes
disjoint from the v127+v314 passes, 15 questions per rule,
verdicts computed by the in-generator predicate and re-evaluated
independently by fresh checker code. Method: pyang facts only,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training. Supply disclosure
(plan §1): the v126 GO supply carries 103 classes (99 range / 4
enumeration); 51 of the 99 range classes remain after the v127
first pass and the v314 second pass and ALL 51 are eligible under
the established selection rule (single range, width ≥6 — the
derivation reports 0 excluded); this tranche takes the FIRST 24
of the 51 in `classes()` table order (derive_v315.py in
hidden_files/v315probe/: exactly 103 classes, 99 range / 4
enumeration, 67 SR/TE-eligible, 0 PRE_EXCLUDED, ALL_CLASSES_OK
True). Rule design carried from v308 (the identical
ospfv3-under-FortyGigabitEthernet third-pass design) unchanged —
predicates, thresholds and question values are the v308 design
applied to the FiftyGigabitEthernet leaves.

Baseline: train 211,219 / dev 13,490 / holdouts 43,802; coverage
75,194 raw / 39,780 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v315 (generated FIRST)

Generator: `gen_corpus_v315.py holdout`. Reservations: profiles
P1275/P1276 only.

- generated **120**: RS 120 (P1275 60 / P1276 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v315
- independent verification `verify_v315_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v315.py`, `verify_v315_common.py`,
`verify_v315_holdout.py` and `verify_v315_rs.py` were written
after the plan commit 1381dddd2 and are committed with this
batch (same as v20–v314 practice); no v315 generation preceded
the plan commit. The generator was adapted from
gen_corpus_v314.py (disclosed adaptations in CORPUS_V315_PLAN.md
§3) and diffed against it (normalizing the renamed tokens)
before any generation; the only differences are the intended
version/profile/supply changes. One bring-up fix: the docstring
tranche number (311 → 312) was corrected before any generation;
no labels changed.

## Batch 2 — RS (`rs_50ospf`)

Generator: `gen_corpus_v315.py rs_50ospf`. Profiles P1269–P1274.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25 (exactly the
  standard RS split for quota 24); verdicts allowed 231 /
  not_allowed 129
- independent verification `verify_v315_rs.py`: **360 checked,
  0 errors** (first run clean)
- holdout re-verified after the train part landed:
  **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** (RS records carry no yangson arbitration;
  base ranges are pyang facts from the v126 classes() table)
- prompt dedupes: **0** (holdout 0, RS 0)
- relabels: 0; padding: none
- IV / SR/TE / PM / PV: not generated in this tranche — RS
  only; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +335 / dev +25; holdout-v315 120
- corpus total after v315: **train 211,554** / dev 13,515 /
  holdouts 43,922
- coverage (strict, v3_coverage.py accounting): before v315
  75,194 raw / 39,780 normalized → after v315 additions
  **75,194 raw / 39,780 normalized** (flat — every RS
  rule-target leaf was already evidenced by v126; 97.6% of
  the 77,026 goal). This tranche's gain is RS depth over
  24 further classes, reported as such.
- manifest: `corpus/manifest_v315_addendum.json`
- git freeze check: no v1–v314 corpus file modified by this
  build (all v315 work in new files)
- MILESTONE: with v315 the ospfv3-under-FiftyGigabitEthernet
  tree has RS depth over 72 of its 99 range classes
  cumulatively (24 in v127, 24 in v314, 24 here); 27 eligible
  range classes remain for later RS passes over this supply, in
  first-pass order — next the fourth pass over this same supply
  (the v309 precedent), then the ip-under-FiftyGigabitEthernet
  supply (v130, first RS pass v131) awaits its second pass after
  this supply's remaining passes, per the established supply
  order; the isis (v128) and ipv6 (v132) supplies having been
  fully RS-covered in their first passes (v129/v133,
  machine-checked in the v312 derivation);
  L2LISP-subinterface / MFR-subinterface remain blocked
  (companion parents are reserved holdout lists). Blockers
  unchanged (B1, VRF_DEF_MUST, PCS_PARENT_MUST, NO_RENDERER);
  reserved pools stay holdout-only; training held, $0 spend.
