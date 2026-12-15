# Corpus v309 build log — DEPTH tranche 306 (RS, ospfv3-under-FortyGigabitEthernet profiles, fourth pass)

Plan: `yang-learn/CORPUS_V309_PLAN.md` (commit 5309784ab,
committed BEFORE any v309 generation). RS-only tranche over the v116
ospfv3-under-FortyGigabitEthernet ground — the FOURTH RS pass over
that supply (the v282–v308 multi-pass precedent): hand-authored
deployment profiles P1230–P1235 train, P1236/P1237 holdout, each
rule a declarative predicate over one of the v116 range classes
disjoint from the v117 + v307 + v308 leaves, 15 questions per rule,
verdicts computed by the in-generator predicate and re-evaluated
independently by fresh checker code. Method: pyang facts only,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training. Supply disclosure
(plan §1): the v116 GO supply carries 103 classes (99 range / 4
enumeration); 96 of the 99 range classes have RS depth after
this tranche (24 v117 + 24 v307 + 24 v308 + 24 here) — this tranche takes the first
24 of the 27 classes that remained eligible under the
established selection rule (single range, width ≥6) after v117 + v307 + v308,
in `classes()` table order; the remaining 3 eligible range
classes and the 4 enumeration classes keep their v116 IV/SR/TE
depth (derive_v309.py in hidden_files/v309probe/: exactly 103
classes, 99 range / 4 enumeration, 72 SR/TE-eligible, 0
PRE_EXCLUDED, ALL_CLASSES_OK True).

Baseline: train 209,744 / dev 13,375 / holdouts 43,157; coverage
75,194 raw / 39,780 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v309 (generated FIRST)

Generator: `gen_corpus_v309.py holdout`. Reservations: profiles
P1236/P1237 only.

- generated **120**: RS 120 (P1236 60 / P1237 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v309
- independent verification `verify_v309_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v309.py`, `verify_v309_common.py`,
`verify_v309_holdout.py` and `verify_v309_rs.py` were written
after the plan commit 5309784ab and are committed with this
batch (same as v20–v308 practice); no v309 generation preceded
the plan commit. The generator was adapted from
gen_corpus_v117.py (disclosed adaptations in CORPUS_V309_PLAN.md
§3) and diffed against it (normalizing the renamed tokens)
before any generation; the only differences are the intended
version/profile/supply changes. No adaptation fixes were
needed during bring-up.

## Batch 2 — RS (`rs_fospf`)

Generator: `gen_corpus_v309.py rs_fospf`. Profiles P1230–P1235.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25 (exactly the
  split predicted in plan §3 for quota 24); verdicts allowed 231 /
  not_allowed 129
- independent verification `verify_v309_rs.py`: **360 checked,
  0 errors** (first run clean)
- holdout re-verified after the train part landed:
  **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** (RS records carry no yangson arbitration;
  base ranges are pyang facts from the v116 classes() table)
- prompt dedupes: **0** (holdout 0, RS 0)
- relabels: 0; padding: none
- IV / SR/TE / PM / PV: not generated in this tranche — RS
  only; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +335 / dev +25; holdout-v309 120
- corpus total after v309: **train 210,079** / dev 13,400 /
  holdouts 43,277
- coverage (strict, v3_coverage.py accounting): before v309
  75,194 raw / 39,780 normalized → after v309 additions
  **75,194 raw / 39,780 normalized** (flat — every RS
  rule-target leaf was already evidenced by v116; 97.6% of
  the 77,026 goal). This tranche's gain is RS depth over
  24 further classes, reported as such.
- manifest: `corpus/manifest_v309_addendum.json`
- git freeze check: no v1–v308 corpus file modified by this
  build (all v309 work in new files)
- MILESTONE: with v309 the ospfv3-under-FortyGigabitEthernet
  tree has RS depth over 96 of its 99 v116 range classes
  cumulatively (24 in v117, 24 in v307, 24 in v308, 24 here) — 3 eligible range
  classes remain for a final RS pass over this supply, plus
  the 4 enumeration classes (v116 IV/SR/TE depth only); then
  the other FortyGigabitEthernet protocol supplies and the
  other interface list types' supplies in first-pass order,
  then cross-family compositions; L2LISP-subinterface / MFR-subinterface remain
  blocked (companion parents are reserved holdout lists).
  Blockers unchanged (B1, VRF_DEF_MUST, PCS_PARENT_MUST,
  NO_RENDERER); reserved pools stay holdout-only; training
  held, $0 spend.
