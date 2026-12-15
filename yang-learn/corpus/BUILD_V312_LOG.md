# Corpus v312 build log — DEPTH tranche 309 (RS, FiftyGigabitEthernet interface-native profiles, second pass)

Plan: `yang-learn/CORPUS_V312_PLAN.md` (commit 21939d255,
committed BEFORE any v312 generation). RS-only tranche over the v124
FiftyGigabitEthernet interface-native ground — the SECOND RS pass over
that supply (the v282–v311 multi-pass precedent): hand-authored
deployment profiles P1245–P1250 train, P1251/P1252 holdout, each
rule a declarative predicate over one of the v124 range classes
disjoint from the v125 leaves, 15 questions per rule,
verdicts computed by the in-generator predicate and re-evaluated
independently by fresh checker code. Method: pyang facts only,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training. Supply disclosure
(plan §1): the v124 GO supply carries 113 classes (86 range / 27
enumeration); 69 of the 86 range classes are eligible under the
established selection rule (single range, width ≥6) — 24 covered
in v125, 45 remaining; this tranche takes the FIRST 24 of those 45
in `classes()` table order, leaving 21 eligible classes for a
third pass; the 17 excluded range classes (1 width<6, 16
multi-range/typedef) and all 27 enumeration classes keep their
v124 IV/SR/TE depth (derive_v312.py in hidden_files/v312probe/:
exactly 113 classes, 86 range / 27 enumeration, 77 SR/TE-eligible,
1 PRE_EXCLUDED, ALL_CLASSES_OK True; the v128/v132 skips were
machine-checked there too — v129 carries 24 RS leaves set-equal
to all 24 v128 range classes, v133 carries 10 set-equal to all
10 v132 range classes, so both supplies were fully RS-covered in
their first passes). Shape: standard — 6 train profiles × 4 rules
× 15 = 360 RS records, holdout 2 profiles × 4 rules × 15 = 120
records.

Baseline: train 210,259 / dev 13,415 / holdouts 43,442; coverage
75,194 raw / 39,780 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v312 (generated FIRST)

Generator: `gen_corpus_v312.py holdout`. Reservations: profiles
P1251/P1252 only.

- generated **120**: RS 120 (P1251 60 / P1252 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v312
- independent verification `verify_v312_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v312.py`, `verify_v312_common.py`,
`verify_v312_holdout.py` and `verify_v312_rs.py` were written
after the plan commit 21939d255 and are committed with this
batch (same as v20–v311 practice); no v312 generation preceded
the plan commit. The generator was adapted from
gen_corpus_v311.py (disclosed adaptations in CORPUS_V312_PLAN.md
§3) and diffed against it (normalizing the renamed tokens)
before any generation; the only differences are the intended
version/profile/supply/shape changes. One adaptation fix was
applied during that bring-up, before any generation: a duplicate
asserted replacement for the docstring title string (already
converted by the first replacement) was removed from adapt.py —
no code or data affected.

## Batch 2 — RS (`rs_50gi`)

Generator: `gen_corpus_v312.py rs_50gi`. Profiles P1245–P1250.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25 (exactly the
  split predicted in plan §3 for quota 24); verdicts allowed 238 /
  not_allowed 122
- independent verification `verify_v312_rs.py`: **360 checked,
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

- additions: train +335 / dev +25; holdout-v312 120
- corpus total after v312: **train 210,594** / dev 13,440 /
  holdouts 43,562
- coverage (strict, v3_coverage.py accounting): before v312
  75,194 raw / 39,780 normalized → after v312 additions
  **75,194 raw / 39,780 normalized** (flat — every RS
  rule-target leaf was already evidenced by v124; 97.6% of
  the 77,026 goal). This tranche's gain is RS depth over
  24 further classes, reported as such.
- manifest: `corpus/manifest_v312_addendum.json`
- git freeze check: no v1–v311 corpus file modified by this
  build (all v312 work in new files)
- MILESTONE: with v312 the FiftyGigabitEthernet interface-native
  tree has RS depth over 48 of its 69 eligible v124 range
  classes cumulatively (24 in v125, 24 here). What remains on
  this supply: 21 eligible range classes for a third RS pass
  (next frontier, in first-pass order), then the
  ospfv3-under-FiftyGigabitEthernet supplies in first-pass
  order (the isis-under-FiftyGigabitEthernet v128 and
  ipv6-under-FiftyGigabitEthernet v132 supplies were fully
  RS-covered in their first passes, v129/v133 — machine-checked
  in this run's derivation); L2LISP-subinterface /
  MFR-subinterface remain blocked (companion parents are
  reserved holdout lists). Blockers unchanged (B1,
  VRF_DEF_MUST, PCS_PARENT_MUST, NO_RENDERER); reserved pools
  stay holdout-only; training held, $0 spend.
