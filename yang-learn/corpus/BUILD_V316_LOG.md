# Corpus v316 build log — DEPTH tranche 313 (RS, ospfv3-under-FiftyGigabitEthernet profiles, fourth pass)

Plan: `yang-learn/CORPUS_V316_PLAN.md` (commit 726611ecb,
committed BEFORE any v316 generation). RS-only tranche over the v126
ospfv3-under-FiftyGigabitEthernet ground — the FOURTH RS pass over
that supply (the v282–v315 multi-pass precedent): hand-authored
deployment profiles P1277–P1282 train, P1283/P1284 holdout, each
rule a declarative predicate over one of the v126 range classes
disjoint from the v127+v314+v315 passes, 15 questions per rule,
verdicts computed by the in-generator predicate and re-evaluated
independently by fresh checker code. Method: pyang facts only,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training. Supply disclosure
(plan §1): the v126 GO supply carries 103 classes (99 range / 4
enumeration); 27 of the 99 range classes remain after the v127
first pass, the v314 second pass and the v315 third pass and ALL
27 are eligible under the established selection rule (single
range, width ≥6 — the derivation reports 0 excluded); this tranche
takes the FIRST 24 of the 27 in `classes()` table order
(derive_v316.py in hidden_files/v316probe/: exactly 103 classes,
99 range / 4 enumeration, 67 SR/TE-eligible, 0 PRE_EXCLUDED,
ALL_CLASSES_OK True). Rule design carried from v309 (the
identical ospfv3-under-FortyGigabitEthernet fourth-pass design)
unchanged — predicates, thresholds and question values are the
v309 design applied to the FiftyGigabitEthernet leaves.

Baseline: train 211,554 / dev 13,515 / holdouts 43,922; coverage
75,194 raw / 39,780 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v316 (generated FIRST)

Generator: `gen_corpus_v316.py holdout`. Reservations: profiles
P1283/P1284 only.

- generated **120**: RS 120 (P1283 60 / P1284 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v316
- independent verification `verify_v316_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v316.py`, `verify_v316_common.py`,
`verify_v316_holdout.py` and `verify_v316_rs.py` were written
after the plan commit 726611ecb and are committed with this
batch (same as v20–v315 practice); no v316 generation preceded
the plan commit. The generator was adapted from
gen_corpus_v315.py (disclosed adaptations in CORPUS_V316_PLAN.md
§3) and diffed against it (normalizing the renamed tokens)
before any generation; the only differences are the intended
version/profile/supply changes. No bring-up fixes were needed;
no labels changed.

## Batch 2 — RS (`rs_50ospf`)

Generator: `gen_corpus_v316.py rs_50ospf`. Profiles P1277–P1282.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25 (exactly the
  standard RS split for quota 24); verdicts allowed 231 /
  not_allowed 129
- independent verification `verify_v316_rs.py`: **360 checked,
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

- additions: train +335 / dev +25; holdout-v316 120
- corpus total after v316: **train 211,889** / dev 13,540 /
  holdouts 44,042
- coverage (strict, v3_coverage.py accounting): before v316
  75,194 raw / 39,780 normalized → after v316 additions
  **75,194 raw / 39,780 normalized** (flat — every RS
  rule-target leaf was already evidenced by v126; 97.6% of
  the 77,026 goal). This tranche's gain is RS depth over
  24 further classes, reported as such.
- manifest: `corpus/manifest_v316_addendum.json`
- git freeze check: no v1–v315 corpus file modified by this
  build (all v316 work in new files)
- MILESTONE: with v316 the ospfv3-under-FiftyGigabitEthernet
  tree has RS depth over 96 of its 99 range classes
  cumulatively (24 each in v127, v314, v315 and here); 3 eligible
  range classes remain for the final RS pass over this supply
  (the v310 precedent), then the ip-under-FiftyGigabitEthernet
  supply (v130, first RS pass v131) awaits its second pass after
  this supply's final pass, per the established supply
  order; the isis (v128) and ipv6 (v132) supplies having been
  fully RS-covered in their first passes (v129/v133,
  machine-checked in the v312 derivation);
  L2LISP-subinterface / MFR-subinterface remain blocked
  (companion parents are reserved holdout lists). Blockers
  unchanged (B1, VRF_DEF_MUST, PCS_PARENT_MUST, NO_RENDERER);
  reserved pools stay holdout-only; training held, $0 spend.
