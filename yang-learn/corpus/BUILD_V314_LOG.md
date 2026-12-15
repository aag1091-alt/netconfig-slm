# Corpus v314 build log — DEPTH tranche 311 (RS, ospfv3-under-FiftyGigabitEthernet profiles, second pass)

Plan: `yang-learn/CORPUS_V314_PLAN.md` (commit 12b7d0aa2,
committed BEFORE any v314 generation). RS-only tranche over the v126
ospfv3-under-FiftyGigabitEthernet ground — the SECOND RS pass over
that supply (the v282–v313 multi-pass precedent): hand-authored
deployment profiles P1261–P1266 train, P1267/P1268 holdout, each
rule a declarative predicate over one of the v126 range classes
disjoint from the v127 first pass, 15 questions per rule,
verdicts computed by the in-generator predicate and re-evaluated
independently by fresh checker code. Method: pyang facts only,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training. Supply disclosure
(plan §1): the v126 GO supply carries 103 classes (99 range / 4
enumeration); 75 of the 99 range classes remain after the v127
first pass and ALL 75 are eligible under the established
selection rule (single range, width ≥6 — the derivation reports
0 excluded); this tranche takes the FIRST 24 of the 75 in
`classes()` table order (derive_v314.py in hidden_files/v314probe/:
exactly 103 classes, 99 range / 4 enumeration, 67 SR/TE-eligible,
0 PRE_EXCLUDED, ALL_CLASSES_OK True). Rule design carried from
v307 (the identical ospfv3-under-FortyGigabitEthernet second-pass
design) unchanged — predicates, thresholds and question values
are the v307 design applied to the FiftyGigabitEthernet leaves.

Baseline: train 210,884 / dev 13,465 / holdouts 43,682; coverage
75,194 raw / 39,780 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v314 (generated FIRST)

Generator: `gen_corpus_v314.py holdout`. Reservations: profiles
P1267/P1268 only.

- generated **120**: RS 120 (P1267 60 / P1268 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v314
- independent verification `verify_v314_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v314.py`, `verify_v314_common.py`,
`verify_v314_holdout.py` and `verify_v314_rs.py` were written
after the plan commit 12b7d0aa2 and are committed with this
batch (same as v20–v313 practice); no v314 generation preceded
the plan commit. The generator was adapted from
gen_corpus_v127.py (disclosed adaptations in CORPUS_V314_PLAN.md
§3) and diffed against it (normalizing the renamed tokens)
before any generation; the only differences are the intended
version/profile/supply changes. No adaptation fixes were
needed during bring-up.

## Batch 2 — RS (`rs_50ospf`)

Generator: `gen_corpus_v314.py rs_50ospf`. Profiles P1261–P1266.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25 (exactly the
  standard RS split for quota 24); verdicts allowed 232 /
  not_allowed 128
- independent verification `verify_v314_rs.py`: **360 checked,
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

- additions: train +335 / dev +25; holdout-v314 120
- corpus total after v314: **train 211,219** / dev 13,490 /
  holdouts 43,802
- coverage (strict, v3_coverage.py accounting): before v314
  75,194 raw / 39,780 normalized → after v314 additions
  **75,194 raw / 39,780 normalized** (flat — every RS
  rule-target leaf was already evidenced by v126; 97.6% of
  the 77,026 goal). This tranche's gain is RS depth over
  24 further classes, reported as such.
- manifest: `corpus/manifest_v314_addendum.json`
- git freeze check: no v1–v313 corpus file modified by this
  build (all v314 work in new files)
- MILESTONE: with v314 the ospfv3-under-FiftyGigabitEthernet
  tree has RS depth over 48 of its 99 range classes
  cumulatively (24 in v127, 24 here); 51 eligible range classes
  remain for later RS passes over this supply, in first-pass
  order — next the third pass over this same supply (the
  v308 precedent), then the isis (v128) and ipv6 (v132)
  supplies having been fully RS-covered in their first passes
  (v129/v133, machine-checked in the v312 derivation); the
  ip-under-FiftyGigabitEthernet supply (v130, first RS pass
  v131) likewise awaits its second pass after this supply's
  remaining passes, per the established supply order;
  L2LISP-subinterface / MFR-subinterface remain blocked
  (companion parents are reserved holdout lists). Blockers
  unchanged (B1, VRF_DEF_MUST, PCS_PARENT_MUST, NO_RENDERER);
  reserved pools stay holdout-only; training held, $0 spend.
