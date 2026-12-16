# Corpus v340 build log — DEPTH tranche 337 (RS, ospfv3-under-AppGigabitEthernet profiles, second pass, FULL-SUPPLY / FINAL pass over the eligible supply)

Plan: `yang-learn/CORPUS_V340_PLAN.md` (commit 600fb1211,
committed BEFORE any v340 generation). RS-only tranche over the v166
ospfv3-under-AppGigabitEthernet ground — the SECOND and FINAL RS pass over
that supply, FULL-SUPPLY (the v282–v339 multi-pass precedent): hand-authored
deployment profiles P1444–P1462 train, P1463/P1464 holdout, each
rule a declarative predicate over one of the v166 range classes
disjoint from the v167 leaves, 15 questions per rule,
verdicts computed by the in-generator predicate and re-evaluated
independently by fresh checker code. Method: pyang facts only,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training. Supply selection
(plan status): v339 exhausted the AppGigabitEthernet
interface-native supply, and the next supply in the global
first-pass order is ospfv3-under-AppGigabitEthernet (ground
v166, first RS pass v167) — probed this run (probe_one.py +
derive_v340.py in hidden_files/v340probe/, one supply per
process): 103 classes, 99 range / 4 enumeration, v167 used 24
range classes, REMAINING_ELIGIBLE 75, 0 excluded under the
selection rule.
Supply disclosure
(plan §1): the v166 GO supply carries 103 classes (99 range / 4
enumeration); 99 of the 99 range classes have RS depth after
this tranche (24 v167 + 75 here) — this tranche takes ALL
75 of the classes that remained eligible under the
established selection rule (single range, width ≥6) after v167,
in `classes()` table order; the 4 enumeration
classes keep their v166 IV/SR/TE depth (derive_v340.py in hidden_files/v340probe/: exactly 103
classes, 99 range / 4 enumeration, 67 SR/TE-eligible, 0
PRE_EXCLUDED, ALL_CLASSES_OK True; the 75 selected relative
paths are identical, in order, to the v335 selection (24)
followed by the v336 selection (24) and the v337 selection (27)
over the FastEthernet counterpart supply). Shape: 75 eligible leaves fill eighteen
standard 4-rule train profiles plus one final 3-rule train
profile, so this tranche is 19 train profiles (75 rules) × 15 = 1,125 RS
records and the holdout keeps the standard 2 profiles × 4 rules
× 15 = 120 records — no leaf reused
and no ineligible leaf admitted to pad it.

Baseline: train 218,079 / dev 14,010 / holdouts 46,577; coverage
75,194 raw / 39,780 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v340 (generated FIRST)

Generator: `gen_corpus_v340.py holdout`. Reservations: profiles
P1463/P1464 only.

- generated **120**: RS 120 (P1463 60 / P1464 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v340
- independent verification `verify_v340_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v340.py`, `verify_v340_common.py`,
`verify_v340_holdout.py` and `verify_v340_rs.py` were written
after the plan commit 600fb1211 and are committed with this
batch (same as v20–v339 practice); no v340 generation preceded
the plan commit. The generator was adapted from
gen_corpus_v335.py with the v336 and v337 train profiles spliced in
(disclosed adaptations in CORPUS_V340_PLAN.md
§3) and diffed against it (normalizing the renamed tokens)
before any generation; the only differences are the intended
version/profile/supply/shape changes. No adaptation fixes were
needed during bring-up beyond renaming the carried
`_rs_profiles335` function names to `_rs_profiles340` /
`_rs_profiles_holdout340` before first generation.

## Batch 2 — RS (`rs_ageospf`)

Generator: `gen_corpus_v340.py rs_ageospf`. Profiles P1444–P1462.

- generated **1,125**; prompt dedupes **0**
- final **1,125**: splits train 1,050 / dev 75 (exactly the
  split predicted in plan §3 for quota 75); verdicts allowed 724 /
  not_allowed 401
- independent verification `verify_v340_rs.py`: **1,125 checked,
  0 errors** (first run clean)
- holdout re-verified after the train part landed:
  **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** (RS records carry no yangson arbitration;
  base ranges are pyang facts from the v166 classes() table)
- prompt dedupes: **0** (holdout 0, RS 0)
- relabels: 0; padding: none
- IV / SR/TE / PM / PV: not generated in this tranche — RS
  only; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +1,050 / dev +75; holdout-v340 120
- corpus total after v340: **train 219,129** / dev 14,085 /
  holdouts 46,697
- coverage (strict, v3_coverage.py accounting): before v340
  75,194 raw / 39,780 normalized → after v340 additions
  **75,194 raw / 39,780 normalized** (flat — every RS
  rule-target leaf was already evidenced by v166; 97.6% of
  the 77,026 goal). This tranche's gain is RS depth over
  75 further classes, reported as such. The public coverage
  data / dashboard refresh was NOT done in this tranche
  (batched every 5 tranches by the coordinator, per the
  tranche instruction); the figures above are the last-refresh
  figures, confirmed flat by the manifest accounting.
- manifest: `corpus/manifest_v340_addendum.json`
- git freeze check: no v1–v339 corpus file modified by this
  build (all v340 work in new files)
- MILESTONE: with v340 the ospfv3-under-AppGigabitEthernet
  tree has RS depth over ALL 99 of its 99 v166 range classes
  cumulatively (24 in v167, 75 here), and the eligible RS
  supply of that tree under the established selection rule is
  EXHAUSTED. What remains on this
  supply: the 4 enumeration classes (v166 IV/SR/TE
  depth only). With v340 every AppGigabitEthernet supply so far in
  the established order (native v164, ospfv3 v166) has now had its eligible RS
  supply exhausted; the next supply in first-pass order is
  isis-under-AppGigabitEthernet (v168/v169), then
  ip-under-AppGigabitEthernet (v170/v171) and
  ipv6-under-AppGigabitEthernet (v172/v173);
  L2LISP-subinterface /
  MFR-subinterface remain blocked
  (companion parents are reserved holdout lists). Blockers
  unchanged (B1, VRF_DEF_MUST, PCS_PARENT_MUST, NO_RENDERER);
  reserved pools stay holdout-only; no training
  launched in this generation tranche, $0 spend. Corpus growth
  since the last trained snapshot (v270, 195,635 train):
  +23,494 train records.
