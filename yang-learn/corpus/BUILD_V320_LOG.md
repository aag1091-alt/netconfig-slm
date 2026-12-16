# Corpus v320 build log — DEPTH tranche 317 (RS, TwoHundredGigE interface-native profiles, third/final pass)

Plan: `yang-learn/CORPUS_V320_PLAN.md` (commit 39e68c77f,
committed BEFORE any v320 generation). RS-only tranche over the v134
TwoHundredGigE interface-native ground — the THIRD and FINAL RS pass over
that supply (the v282–v319 multi-pass precedent): hand-authored
deployment profiles P1300–P1304 train, P1305/P1306 holdout, each
rule a declarative predicate over one of the v134 range classes
disjoint from the v135+v319 leaves, 15 questions per rule,
verdicts computed by the in-generator predicate and re-evaluated
independently by fresh checker code. Method: pyang facts only,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training. Supply disclosure
(plan §1): the v134 GO supply carries 111 classes (84 range / 27
enumeration); 67 of the 84 range classes are eligible under the
established selection rule (single range, width ≥6) — 24 covered
in v135, 24 in v319, and this tranche takes ALL 19 that remain,
in `classes()` table order, exhausting the eligible supply; the
17 excluded range classes (1 width<6, 16
multi-range/typedef) and all 27 enumeration classes keep their
v134 IV/SR/TE depth (derive_v320.py in hidden_files/v320probe/:
exactly 111 classes, 84 range / 27 enumeration, 75 SR/TE-eligible,
1 PRE_EXCLUDED, ALL_CLASSES_OK True). Shape: only 19 eligible leaves remain,
so this tranche is 4 train profiles × 4 rules + 1 train profile
× 3 rules = 285 RS records and the holdout keeps the standard
2 profiles × 4 rules × 15 = 120 records — no leaf reused
and no ineligible leaf admitted to pad it to the standard shape.
The eight precedence-value leaves (uint8 0..7) carry
cap/floor/exactly rules only (no multiple predicate can stay
inside those ranges on the established 15-value pattern), and
the strict-priority pause-threshold leaf carries a multiple-of-9
rule (10×9=90 stays in range) — the v313 design, carried unchanged.

Baseline: train 212,404 / dev 13,580 / holdouts 44,327; coverage
75,194 raw / 39,780 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v320 (generated FIRST)

Generator: `gen_corpus_v320.py holdout`. Reservations: profiles
P1305/P1306 only.

- generated **120**: RS 120 (P1305 60 / P1306 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v320
- independent verification `verify_v320_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v320.py`, `verify_v320_common.py`,
`verify_v320_holdout.py` and `verify_v320_rs.py` were written
after the plan commit 39e68c77f and are committed with this
batch (same as v20–v319 practice); no v320 generation preceded
the plan commit. The generator was adapted from
gen_corpus_v313.py (disclosed adaptations in CORPUS_V320_PLAN.md
§3) and diffed against it (normalizing the renamed tokens)
before any generation; the only differences are the intended
version/profile/supply/shape changes. No adaptation fixes were
needed during bring-up.

## Batch 2 — RS (`rs_200g`)

Generator: `gen_corpus_v320.py rs_200g`. Profiles P1300–P1304.

- generated **285**; prompt dedupes **0**
- final **285**: splits train 265 / dev 20 (exactly the
  split predicted in plan §3 for quota 19); verdicts allowed 181 /
  not_allowed 104
- independent verification `verify_v320_rs.py`: **285 checked,
  0 errors** (first run clean)
- holdout re-verified after the train part landed:
  **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** (RS records carry no yangson arbitration;
  base ranges are pyang facts from the v134 classes() table)
- prompt dedupes: **0** (holdout 0, RS 0)
- relabels: 0; padding: none
- IV / SR/TE / PM / PV: not generated in this tranche — RS
  only; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +265 / dev +20; holdout-v320 120
- corpus total after v320: **train 212,669** / dev 13,600 /
  holdouts 44,447
- coverage (strict, v3_coverage.py accounting): before v320
  75,194 raw / 39,780 normalized → after v320 additions
  **75,194 raw / 39,780 normalized** (flat — every RS
  rule-target leaf was already evidenced by v134; 97.6% of
  the 77,026 goal). This tranche's gain is RS depth over
  19 further classes, reported as such.
- manifest: `corpus/manifest_v320_addendum.json`
- git freeze check: no v1–v319 corpus file modified by this
  build (all v320 work in new files)
- MILESTONE: with v320 the TwoHundredGigE interface-native
  tree has RS depth over ALL 67 of its eligible v134 range
  classes cumulatively (24 in v135, 24 in v319, 19 here), and the eligible RS
  supply of that tree under the established selection rule is
  EXHAUSTED. What remains on this
  supply: the 17 excluded range classes (1 width<6, 16
  multi-range/typedef) and the 27 enumeration classes (v134
  IV/SR/TE depth only); then
  the ospfv3-under-TwoHundredGigE supply (the
  isis-under-TwoHundredGigE v138 and ipv6-under-TwoHundredGigE
  v142 supplies were fully RS-covered in their first passes,
  v139/v143 — machine-checked in the v319 derivation);
  L2LISP-subinterface / MFR-subinterface remain blocked
  (companion parents are reserved holdout lists). Blockers
  unchanged (B1, VRF_DEF_MUST, PCS_PARENT_MUST, NO_RENDERER);
  reserved pools stay holdout-only; training held, $0 spend.
