# Corpus v304 build log — DEPTH tranche 301 (RS, ip-under-TenGigabitEthernet profiles, second pass, final partial)

Plan: `yang-learn/CORPUS_V304_PLAN.md` (commit 89e6ac71a,
committed BEFORE any v304 generation). RS-only tranche over the v110
ip-under-TenGigabitEthernet ground — the SECOND and FINAL RS pass over
that supply (the v282–v303 multi-pass precedent): hand-authored
deployment profiles P1194–P1196 train, P1197/P1198 holdout, each
rule a declarative predicate over one of the v110 range classes
disjoint from the v111 leaves, 15 questions per rule,
verdicts computed by the in-generator predicate and re-evaluated
independently by fresh checker code. Method: pyang facts only,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training. Supply disclosure
(plan §1): the v110 GO supply carries 35 classes (35 range / 0
enumeration); 34 of the 35 range classes have RS depth after
this tranche (24 v111 + 10 here) — this tranche takes ALL
10 of the classes that remained eligible under the
established selection rule (single range, width ≥6) after v111,
in `classes()` table order; the one remaining range class
(igmp/version, uint8 1..3, width<6) keeps its v110 IV/SR/TE
depth (derive_v304.py in hidden_files/v304probe/: exactly 35
classes, 35 range / 0 enumeration, 27 SR/TE-eligible, 0
PRE_EXCLUDED, ALL_CLASSES_OK True). Shape disclosure (plan §1,
the v297 final-partial precedent): only 10 eligible leaves remain,
so this tranche is 3 train profiles (4+4+2 rules) × 15 = 150 RS
records and the holdout keeps the standard 2 profiles × 4 rules
× 15 = 120 records — no leaf reused
and no ineligible leaf admitted to pad it to the standard shape.

Baseline: train 208,319 / dev 13,270 / holdouts 42,557; coverage
75,194 raw / 39,780 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v304 (generated FIRST)

Generator: `gen_corpus_v304.py holdout`. Reservations: profiles
P1197/P1198 only.

- generated **120**: RS 120 (P1197 60 / P1198 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v304
- independent verification `verify_v304_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v304.py`, `verify_v304_common.py`,
`verify_v304_holdout.py` and `verify_v304_rs.py` were written
after the plan commit 89e6ac71a and are committed with this
batch (same as v20–v303 practice); no v304 generation preceded
the plan commit. The generator was adapted from
gen_corpus_v303.py (disclosed adaptations in CORPUS_V304_PLAN.md
§3) and diffed against it (normalizing the renamed tokens)
before any generation; the only differences are the intended
version/profile/supply/shape changes. No adaptation fixes were
needed during bring-up.

## Batch 2 — RS (`rs_tip`)

Generator: `gen_corpus_v304.py rs_tip`. Profiles P1194–P1196.

- generated **150**; prompt dedupes **0**
- final **150**: splits train 140 / dev 10 (exactly the
  split predicted in plan §3 for quota 10); verdicts allowed 99 /
  not_allowed 51
- independent verification `verify_v304_rs.py`: **150 checked,
  0 errors** (first run clean)
- holdout re-verified after the train part landed:
  **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** (RS records carry no yangson arbitration;
  base ranges are pyang facts from the v110 classes() table)
- prompt dedupes: **0** (holdout 0, RS 0)
- relabels: 0; padding: none
- IV / SR/TE / PM / PV: not generated in this tranche — RS
  only; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +140 / dev +10; holdout-v304 120
- corpus total after v304: **train 208,459** / dev 13,280 /
  holdouts 42,677
- coverage (strict, v3_coverage.py accounting): before v304
  75,194 raw / 39,780 normalized → after v304 additions
  **75,194 raw / 39,780 normalized** (flat — every RS
  rule-target leaf was already evidenced by v110; 97.6% of
  the 77,026 goal). This tranche's gain is RS depth over
  10 further classes, reported as such.
- manifest: `corpus/manifest_v304_addendum.json`
- git freeze check: no v1–v303 corpus file modified by this
  build (all v304 work in new files)
- MILESTONE: with v304 the ip-under-TenGigabitEthernet
  tree has RS depth over ALL 34 of its 35 v110 range classes
  cumulatively (24 in v111, 10 here), and the eligible RS
  supply of that tree under the established selection rule is
  EXHAUSTED. What remains on this
  supply: the width<6 igmp/version range class (v110 IV/SR/TE
  depth only); then
  the remaining protocol-under-TenGigabitEthernet RS second
  pass (the ipv6 supply — its 9 range leaves were all
  RS-covered in the v113 first pass, so it is expected to be
  confirmed exhausted by derivation rather than a new pass)
  and the other interface list types' supplies in first-pass
  order, then cross-family
  compositions; L2LISP-subinterface / MFR-subinterface remain
  blocked (companion parents are reserved holdout lists).
  Blockers unchanged (B1, VRF_DEF_MUST, PCS_PARENT_MUST,
  NO_RENDERER); reserved pools stay holdout-only; training
  held, $0 spend.
