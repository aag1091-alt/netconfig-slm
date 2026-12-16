# Corpus v318 build log — DEPTH tranche 315 (RS, ip-under-FiftyGigabitEthernet profiles, second pass, final partial)

Plan: `yang-learn/CORPUS_V318_PLAN.md` (commit 68dd5aa77,
committed BEFORE any v318 generation). RS-only tranche over the v130
ip-under-FiftyGigabitEthernet ground — the SECOND and FINAL RS pass over
that supply (the v282–v317 multi-pass precedent): hand-authored
deployment profiles P1287–P1289 train, P1290/P1291 holdout, each
rule a declarative predicate over one of the v130 range classes
disjoint from the v131 leaves, 15 questions per rule,
verdicts computed by the in-generator predicate and re-evaluated
independently by fresh checker code. Method: pyang facts only,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training. Supply disclosure
(plan §1): the v130 GO supply carries 35 classes (35 range / 0
enumeration); 34 of the 35 range classes have RS depth after
this tranche (24 v131 + 10 here) — this tranche takes ALL
10 of the classes that remained eligible under the
established selection rule (single range, width ≥6) after v131,
in `classes()` table order; the one remaining range class
(igmp/version, uint8 1..3, width<6) keeps its v130 IV/SR/TE
depth (derive_v318.py in hidden_files/v318probe/: exactly 35
classes, 35 range / 0 enumeration, 27 SR/TE-eligible, 0
PRE_EXCLUDED, ALL_CLASSES_OK True). Shape disclosure (plan §1,
the v311 final-pass precedent): only 10 eligible leaves remain,
so this tranche is 3 train profiles (4+4+2 rules) × 15 = 150 RS
records and the holdout keeps the standard 2 profiles × 4 rules
× 15 = 120 records — no leaf reused
and no ineligible leaf admitted to pad it to the standard shape.

Baseline: train 211,929 / dev 13,545 / holdouts 44,087; coverage
75,194 raw / 39,780 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v318 (generated FIRST)

Generator: `gen_corpus_v318.py holdout`. Reservations: profiles
P1290/P1291 only.

- generated **120**: RS 120 (P1290 60 / P1291 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v318
- independent verification `verify_v318_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v318.py`, `verify_v318_common.py`,
`verify_v318_holdout.py` and `verify_v318_rs.py` were written
after the plan commit 68dd5aa77 and are committed with this
batch (same as v20–v317 practice); no v318 generation preceded
the plan commit. The generator was adapted from
gen_corpus_v311.py (disclosed adaptations in CORPUS_V318_PLAN.md
§3) and diffed against it (normalizing the renamed tokens)
before any generation; the only differences are the intended
version/profile/supply/shape changes. No adaptation fixes were
needed during bring-up.

## Batch 2 — RS (`rs_50ip`)

Generator: `gen_corpus_v318.py rs_50ip`. Profiles P1287–P1289.

- generated **150**; prompt dedupes **0**
- final **150**: splits train 140 / dev 10 (exactly the
  split predicted in plan §3 for quota 10); verdicts allowed 99 /
  not_allowed 51
- independent verification `verify_v318_rs.py`: **150 checked,
  0 errors** (first run clean)
- holdout re-verified after the train part landed:
  **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** (RS records carry no yangson arbitration;
  base ranges are pyang facts from the v130 classes() table)
- prompt dedupes: **0** (holdout 0, RS 0)
- relabels: 0; padding: none
- IV / SR/TE / PM / PV: not generated in this tranche — RS
  only; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +140 / dev +10; holdout-v318 120
- corpus total after v318: **train 212,069** / dev 13,555 /
  holdouts 44,207
- coverage (strict, v3_coverage.py accounting): before v318
  75,194 raw / 39,780 normalized → after v318 additions
  **75,194 raw / 39,780 normalized** (flat — every RS
  rule-target leaf was already evidenced by v130; 97.6% of
  the 77,026 goal). This tranche's gain is RS depth over
  10 further classes, reported as such.
- manifest: `corpus/manifest_v318_addendum.json`
- git freeze check: no v1–v317 corpus file modified by this
  build (all v318 work in new files)
- MILESTONE: with v318 the ip-under-FiftyGigabitEthernet
  tree has RS depth over ALL 34 of its 35 v130 range classes
  cumulatively (24 in v131, 10 here), and the eligible RS
  supply of that tree under the established selection rule is
  EXHAUSTED. What remains on this
  supply: the width<6 igmp/version range class (v130 IV/SR/TE
  depth only). With v318 every FiftyGigabitEthernet supply in
  the established order (native v124, ospfv3 v126, isis v128,
  ip v130, ipv6 v132) has now had its eligible RS supply
  exhausted or was fully RS-covered in its first pass; the
  next tranche follows the established supply order to the
  next supply with eligible remainder, then cross-family
  compositions; L2LISP-subinterface / MFR-subinterface remain
  blocked (companion parents are reserved holdout lists).
  Blockers unchanged (B1, VRF_DEF_MUST, PCS_PARENT_MUST,
  NO_RENDERER); reserved pools stay holdout-only; training
  held, $0 spend.
