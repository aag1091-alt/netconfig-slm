# Corpus v313 build log — DEPTH tranche 310 (RS, FiftyGigabitEthernet interface-native profiles, third/final pass)

Plan: `yang-learn/CORPUS_V313_PLAN.md` (commit dffd341aa,
committed BEFORE any v313 generation). RS-only tranche over the v124
FiftyGigabitEthernet interface-native ground — the THIRD and FINAL RS pass over
that supply (the v282–v312 multi-pass precedent): hand-authored
deployment profiles P1253–P1258 train, P1259/P1260 holdout, each
rule a declarative predicate over one of the v124 range classes
disjoint from the v125+v312 leaves, 15 questions per rule,
verdicts computed by the in-generator predicate and re-evaluated
independently by fresh checker code. Method: pyang facts only,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training. Supply disclosure
(plan §1): the v124 GO supply carries 113 classes (86 range / 27
enumeration); 69 of the 86 range classes are eligible under the
established selection rule (single range, width ≥6) — 24 covered
in v125, 24 in v312, and this tranche takes ALL 21 that remain,
in `classes()` table order, exhausting the eligible supply; the 17 excluded range classes (1 width<6, 16
multi-range/typedef) and all 27 enumeration classes keep their
v124 IV/SR/TE depth (derive_v313.py in hidden_files/v313probe/:
exactly 113 classes, 86 range / 27 enumeration, 77 SR/TE-eligible,
1 PRE_EXCLUDED, ALL_CLASSES_OK True). Shape (plan §1, the
v290/v292/v299 final-pass precedent): only 21 eligible leaves remain,
so this tranche is 5 train profiles × 4 rules + 1 train profile
× 1 rule = 315 RS records and the holdout keeps the standard
2 profiles × 4 rules × 15 = 120 records — no leaf reused
and no ineligible leaf admitted to pad it to the standard shape.
The eight precedence-value leaves (uint8 0..7) carry
cap/floor/exactly rules only (no multiple predicate can stay
inside those ranges on the established 15-value pattern), and
the strict-priority pause-threshold leaf carries a multiple-of-9
rule (10×9=90 stays in range) — the v299 design, carried unchanged.

Baseline: train 210,594 / dev 13,440 / holdouts 43,562; coverage
75,194 raw / 39,780 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v313 (generated FIRST)

Generator: `gen_corpus_v313.py holdout`. Reservations: profiles
P1259/P1260 only.

- generated **120**: RS 120 (P1259 60 / P1260 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v313
- independent verification `verify_v313_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v313.py`, `verify_v313_common.py`,
`verify_v313_holdout.py` and `verify_v313_rs.py` were written
after the plan commit dffd341aa and are committed with this
batch (same as v20–v312 practice); no v313 generation preceded
the plan commit. The generator was adapted from
gen_corpus_v312.py (disclosed adaptations in CORPUS_V313_PLAN.md
§3) and diffed against it (normalizing the renamed tokens)
before any generation; the only differences are the intended
version/profile/supply/shape changes. No adaptation fixes were
needed during bring-up.

## Batch 2 — RS (`rs_50gi`)

Generator: `gen_corpus_v313.py rs_50gi`. Profiles P1253–P1258.

- generated **315**; prompt dedupes **0**
- final **315**: splits train 290 / dev 25 (exactly the
  split predicted in plan §3 for quota 21); verdicts allowed 201 /
  not_allowed 114
- independent verification `verify_v313_rs.py`: **315 checked,
  0 errors** (first run clean)
- holdout re-verified after the train part landed:
  **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** (RS records carry no yangson arbitration;
  base ranges are pyang facts from the v124 classes() table)
- prompt dedupes: **0** (holdout 0, RS 0)
- relabels: 0; padding: none
- IV / SR/TE / PM / PV: not generated in this tranche — RS
  only; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +290 / dev +25; holdout-v313 120
- corpus total after v313: **train 210,884** / dev 13,465 /
  holdouts 43,682
- coverage (strict, v3_coverage.py accounting): before v313
  75,194 raw / 39,780 normalized → after v313 additions
  **75,194 raw / 39,780 normalized** (flat — every RS
  rule-target leaf was already evidenced by v124; 97.6% of
  the 77,026 goal). This tranche's gain is RS depth over
  21 further classes, reported as such.
- manifest: `corpus/manifest_v313_addendum.json`
- git freeze check: no v1–v312 corpus file modified by this
  build (all v313 work in new files)
- MILESTONE: with v313 the FiftyGigabitEthernet interface-native
  tree has RS depth over ALL 69 of its eligible v124 range
  classes cumulatively (24 in v125, 24 in v312, 21 here), and the eligible RS
  supply of that tree under the established selection rule is
  EXHAUSTED. What remains on this
  supply: the 17 excluded range classes (1 width<6, 16
  multi-range/typedef) and the 27 enumeration classes (v124
  IV/SR/TE depth only); then
  the other FiftyGigabitEthernet protocol supplies in
  first-pass order — next the ospfv3-under-FiftyGigabitEthernet
  supply (v126, first RS pass v127) for its second pass, the
  isis (v128) and ipv6 (v132) supplies having been fully
  RS-covered in their first passes (v129/v133, machine-checked
  in the v312 derivation); L2LISP-subinterface /
  MFR-subinterface remain blocked (companion parents are
  reserved holdout lists). Blockers unchanged (B1,
  VRF_DEF_MUST, PCS_PARENT_MUST, NO_RENDERER); reserved pools
  stay holdout-only; training held, $0 spend.
