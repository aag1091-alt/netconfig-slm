# Corpus v341 build log — DEPTH tranche 338 (RS, ip-under-AppGigabitEthernet profiles, second pass, FULL-SUPPLY / FINAL pass over the eligible supply)

Plan: `yang-learn/CORPUS_V341_PLAN.md` (commit 14962d9f5,
committed BEFORE any v341 generation). RS-only tranche over the v170
ip-under-AppGigabitEthernet ground — the SECOND and FINAL RS pass over
that supply, FULL-SUPPLY (the v282–v340 multi-pass precedent): hand-authored
deployment profiles P1465–P1467 train, P1468/P1469 holdout, each
rule a declarative predicate over one of the v170 range classes
disjoint from the v171 leaves, 15 questions per rule,
verdicts computed by the in-generator predicate and re-evaluated
independently by fresh checker code. Method: pyang facts only,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training. Supply selection
(plan status): the assigned supply for this tranche,
isis-under-AppGigabitEthernet (ground v168, first RS pass v169),
was probed first this run (probe_one.py in
hidden_files/v341probe/, one supply per process) and is already
EXHAUSTED — 42 classes, 24 range / 18 enumeration, v169 used all
24 range classes, REMAINING_ELIGIBLE 0 — so per the tranche
instruction this tranche moved to the next AppGigabitEthernet
supply in version order, ip-under-AppGigabitEthernet (ground
v170, first RS pass v171), probed in its own process: 35
classes, 35 range / 0 enumeration, v171 used 24 range classes,
REMAINING_ELIGIBLE 10, 1 excluded (width<6 igmp/version).
Supply disclosure
(plan §1): the v170 GO supply carries 35 classes (35 range / 0
enumeration); 34 of the 35 range classes have RS depth after
this tranche (24 v171 + 10 here) — this tranche takes ALL
10 of the classes that remained eligible under the
established selection rule (single range, width ≥6) after v171,
in `classes()` table order; the one remaining range class
(igmp/version, uint8 1..3, width<6) keeps its v170 IV/SR/TE
depth (derive_v341.py in hidden_files/v341probe/: exactly 35
classes, 35 range / 0 enumeration, 27 SR/TE-eligible, 0
PRE_EXCLUDED, ALL_CLASSES_OK True; the 10 selected relative
paths are identical, in order, to the v338 selection over the
FastEthernet counterpart supply). Shape: 10 eligible leaves fill two
standard 4-rule train profiles plus one final 2-rule train
profile, so this tranche is 3 train profiles (10 rules) × 15 = 150 RS
records and the holdout keeps the standard 2 profiles × 4 rules
× 15 = 120 records — no leaf reused
and no ineligible leaf admitted to pad it.

Baseline: train 219,129 / dev 14,085 / holdouts 46,697; coverage
75,194 raw / 39,780 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v341 (generated FIRST)

Generator: `gen_corpus_v341.py holdout`. Reservations: profiles
P1468/P1469 only.

- generated **120**: RS 120 (P1468 60 / P1469 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v341
- independent verification `verify_v341_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v341.py`, `verify_v341_common.py`,
`verify_v341_holdout.py` and `verify_v341_rs.py` were written
after the plan commit 14962d9f5 and are committed with this
batch (same as v20–v340 practice); no v341 generation preceded
the plan commit. The generator was adapted from
gen_corpus_v338.py (disclosed adaptations in CORPUS_V341_PLAN.md
§3) and diffed against it (normalizing the renamed tokens)
before any generation; the only differences are the intended
version/profile/supply/shape changes. No adaptation fixes were
needed during bring-up beyond renaming the carried
`_rs_profiles318` function names to `_rs_profiles341` /
`_rs_profiles_holdout341` before first generation.

## Batch 2 — RS (`rs_ageip`)

Generator: `gen_corpus_v341.py rs_ageip`. Profiles P1465–P1467.

- generated **150**; prompt dedupes **0**
- final **150**: splits train 140 / dev 10 (exactly the
  split predicted in plan §3 for quota 10); verdicts allowed 99 /
  not_allowed 51
- independent verification `verify_v341_rs.py`: **150 checked,
  0 errors** (first run clean)
- holdout re-verified after the train part landed:
  **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** (RS records carry no yangson arbitration;
  base ranges are pyang facts from the v170 classes() table)
- prompt dedupes: **0** (holdout 0, RS 0)
- relabels: 0; padding: none
- IV / SR/TE / PM / PV: not generated in this tranche — RS
  only; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +140 / dev +10; holdout-v341 120
- corpus total after v341: **train 219,269** / dev 14,095 /
  holdouts 46,817
- coverage (strict, v3_coverage.py accounting): before v341
  75,194 raw / 39,780 normalized → after v341 additions
  **75,194 raw / 39,780 normalized** (flat — every RS
  rule-target leaf was already evidenced by v170; 97.6% of
  the 77,026 goal). This tranche's gain is RS depth over
  10 further classes, reported as such. The public coverage
  data / dashboard refresh IS done in this tranche (batched
  every 5 tranches by the coordinator and due at v341; it
  follows this finalize commit as its own coverage commit).
- manifest: `corpus/manifest_v341_addendum.json`
- git freeze check: no v1–v340 corpus file modified by this
  build (all v341 work in new files)
- MILESTONE: with v341 the ip-under-AppGigabitEthernet
  tree has RS depth over 34 of its 35 v170 range classes
  cumulatively (24 in v171, 10 here), and the eligible RS
  supply of that tree under the established selection rule is
  EXHAUSTED. What remains on this
  supply: the width<6 igmp/version range class (v170
  IV/SR/TE depth only). The assigned
  isis-under-AppGigabitEthernet supply was already exhausted
  before this tranche (v169 covered all 24 of its range
  classes in its first pass; probed this run, remaining
  eligible 0). With v341 every AppGigabitEthernet supply so
  far in the established order (native v164, ospfv3 v166,
  isis v168, ip v170) has now had its eligible RS supply
  exhausted; the next supply in first-pass order is
  ipv6-under-AppGigabitEthernet (v172/v173);
  L2LISP-subinterface /
  MFR-subinterface remain blocked
  (companion parents are reserved holdout lists). Blockers
  unchanged (B1, VRF_DEF_MUST, PCS_PARENT_MUST, NO_RENDERER);
  reserved pools stay holdout-only; no training
  launched in this generation tranche, $0 spend. Corpus growth
  since the last trained snapshot (v270, 195,635 train):
  +23,634 train records.
