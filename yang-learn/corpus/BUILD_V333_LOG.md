# Corpus v333 build log — DEPTH tranche 330 (RS, FastEthernet interface-native profiles, second pass)

Plan: `yang-learn/CORPUS_V333_PLAN.md` (commit 6e2a11355,
committed BEFORE any v333 generation). RS-only tranche over the v154
FastEthernet interface-native ground — the SECOND RS pass over
that supply (the v282–v332 multi-pass precedent): hand-authored
deployment profiles P1384–P1389 train, P1390/P1391 holdout, each
rule a declarative predicate over one of the v154 range classes
disjoint from the v155 leaves, 15 questions per rule,
verdicts computed by the in-generator predicate and re-evaluated
independently by fresh checker code. Method: pyang facts only,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training. Supply disclosure
(plan §1): the v154 GO supply carries 113 classes (86 range / 27
enumeration); 67 of the 86 range classes are eligible under the
established selection rule (single range, width ≥6) — 24 covered
in v155, 45 remaining; this tranche takes the FIRST 24 of those 45
in `classes()` table order, leaving 21 eligible classes for a
third pass; the 17 excluded range classes (1 width<6, 16
multi-range/typedef) and all 27 enumeration classes keep their
v154 IV/SR/TE depth (derive_v333.py in hidden_files/v333probe/:
exactly 113 classes, 86 range / 27 enumeration, 77 SR/TE-eligible,
1 PRE_EXCLUDED, ALL_CLASSES_OK True; highest profile id in use
before this tranche = P1383, machine-checked in the same
derivation). Shape: standard — 6 train
profiles × 4 rules × 15 = 360 RS records, holdout 2 profiles ×
4 rules × 15 = 120 records.

Baseline: train 215,639 / dev 13,825 / holdouts 45,737; coverage
75,194 raw / 39,780 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v333 (generated FIRST)

Generator: `gen_corpus_v333.py holdout`. Reservations: profiles
P1390/P1391 only.

- generated **120**: RS 120 (P1390 60 / P1391 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v333
- independent verification `verify_v333_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v333.py`, `verify_v333_common.py`,
`verify_v333_holdout.py` and `verify_v333_rs.py` were written
after the plan commit 6e2a11355 and are committed with this
batch (same as v20–v332 practice); no v333 generation preceded
the plan commit. The generator was adapted from
gen_corpus_v326.py (disclosed adaptations in CORPUS_V333_PLAN.md
§3) and diffed against it (normalizing the renamed tokens)
before any generation; the only differences are the intended
version/profile/supply/shape changes. No adaptation fixes were
needed during bring-up.

## Batch 2 — RS (`rs_fe`)

Generator: `gen_corpus_v333.py rs_fe`. Profiles P1384–P1389.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25 (exactly the
  split predicted in plan §3 for quota 24); verdicts allowed 238 /
  not_allowed 122 (identical counts to v326's RS batch, as
  expected — the predicate/question-value patterns are carried
  from v326 in the same rule slots, new list type and the cts
  insertion authored to the same floor pattern)
- independent verification `verify_v333_rs.py`: **360 checked,
  0 errors** (first run clean)
- holdout re-verified after the train part landed:
  **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** (RS records carry no yangson arbitration;
  base ranges are pyang facts from the v154 classes() table)
- prompt dedupes: **0** (holdout 0, RS 0)
- relabels: 0; padding: none
- IV / SR/TE / PM / PV: not generated in this tranche — RS
  only; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +335 / dev +25; holdout-v333 120
- corpus total after v333: **train 215,974** / dev 13,850 /
  holdouts 45,857
- coverage (strict, v3_coverage.py accounting): before v333
  75,194 raw / 39,780 normalized → after v333 additions
  **75,194 raw / 39,780 normalized** (flat — every RS
  rule-target leaf was already evidenced by v154; 97.6% of
  the 77,026 goal). This tranche's gain is RS depth over
  24 further classes, reported as such.
- manifest: `corpus/manifest_v333_addendum.json`
- git freeze check: no v1–v332 corpus file modified by this
  build (all v333 work in new files)
- MILESTONE: with v333 the FastEthernet interface-native
  tree has RS depth over 48 of its 67 eligible v154 range
  classes cumulatively (24 in v155, 24 here). What remains on
  this supply: 21 eligible range classes for a third RS pass
  (next frontier, in first-pass order), then the remaining
  FastEthernet supplies in first-pass order;
  L2LISP-subinterface /
  MFR-subinterface remain blocked
  (companion parents are reserved holdout lists).
  Blockers unchanged (B1, VRF_DEF_MUST, PCS_PARENT_MUST,
  NO_RENDERER); reserved pools stay holdout-only; no training
  launched in this generation tranche, $0 spend. Corpus growth
  since the last trained snapshot (v270, 195,635 train):
  +20,339 train records.
