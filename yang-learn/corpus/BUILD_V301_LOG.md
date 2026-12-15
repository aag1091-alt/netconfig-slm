# Corpus v301 build log — DEPTH tranche 298 (RS, ospfv3-under-TenGigabitEthernet profiles, third pass)

Plan: `yang-learn/CORPUS_V301_PLAN.md` (commit de9539ebe,
committed BEFORE any v301 generation). RS-only tranche over the v106
ospfv3-under-TenGigabitEthernet ground — the THIRD RS pass over
that supply (the v282–v300 multi-pass precedent): hand-authored
deployment profiles P1176–P1181 train, P1182/P1183 holdout, each
rule a declarative predicate over one of the v106 range classes
disjoint from the v107+v300 earlier-pass leaves, 15 questions per rule,
verdicts computed by the in-generator predicate and re-evaluated
independently by fresh checker code. Method: pyang facts only,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training. Supply disclosure
(plan §1): the v106 GO supply carries 103 classes (99 range / 4
enumeration); 72 of the 99 range classes have RS depth after
this tranche (24 v107 + 24 v300 + 24 here) — this tranche takes the first
24 of the 51 classes that remained eligible under the
established selection rule (single range, width ≥6) after v107+v300,
in `classes()` table order; the remaining 27 eligible range
classes and the 4 enumeration classes keep their v106 IV/SR/TE
depth (derive_v301.py in hidden_files/v301probe/: exactly 103
classes, 99 range / 4 enumeration, 67 SR/TE-eligible, 0
PRE_EXCLUDED, ALL_CLASSES_OK True).

Baseline: train 207,609 / dev 13,215 / holdouts 42,272; coverage
75,194 raw / 39,780 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v301 (generated FIRST)

Generator: `gen_corpus_v301.py holdout`. Reservations: profiles
P1182/P1183 only.

- generated **120**: RS 120 (P1182 60 / P1183 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v301
- independent verification `verify_v301_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v301.py`, `verify_v301_common.py`,
`verify_v301_holdout.py` and `verify_v301_rs.py` were written
after the plan commit de9539ebe and are committed with this
batch (same as v20–v300 practice); no v301 generation preceded
the plan commit. The generator was adapted from
gen_corpus_v300.py (disclosed adaptations in CORPUS_V301_PLAN.md
§3) and diffed against it (normalizing the renamed tokens)
before any generation; the only differences are the intended
version/profile/supply changes. No adaptation fixes were
needed during bring-up.

## Batch 2 — RS (`rs_tospf`)

Generator: `gen_corpus_v301.py rs_tospf`. Profiles P1176–P1181.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25 (exactly the
  split predicted in plan §3 for quota 24); verdicts allowed 231 /
  not_allowed 129
- independent verification `verify_v301_rs.py`: **360 checked,
  0 errors** (first run clean)
- holdout re-verified after the train part landed:
  **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** (RS records carry no yangson arbitration;
  base ranges are pyang facts from the v106 classes() table)
- prompt dedupes: **0** (holdout 0, RS 0)
- relabels: 0; padding: none
- IV / SR/TE / PM / PV: not generated in this tranche — RS
  only; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +335 / dev +25; holdout-v301 120
- corpus total after v301: **train 207,944** / dev 13,240 /
  holdouts 42,392
- coverage (strict, v3_coverage.py accounting): before v301
  75,194 raw / 39,780 normalized → after v301 additions
  **75,194 raw / 39,780 normalized** (flat — every RS
  rule-target leaf was already evidenced by v106; 97.6% of
  the 77,026 goal). This tranche's gain is RS depth over
  24 further classes, reported as such.
- manifest: `corpus/manifest_v301_addendum.json`
- git freeze check: no v1–v300 corpus file modified by this
  build (all v301 work in new files)
- MILESTONE: with v301 the ospfv3-under-TenGigabitEthernet
  tree has RS depth over 72 of its 99 v106 range classes
  cumulatively (24 in v107, 24 in v300, 24 here) — 27 eligible range
  classes remain for later RS passes over this supply, plus
  the 4 enumeration classes (v106 IV/SR/TE depth only); then
  the remaining protocol-under-TenGigabitEthernet RS second
  passes (isis, ip, ipv6 supplies) and cross-family
  compositions; L2LISP-subinterface / MFR-subinterface remain
  blocked (companion parents are reserved holdout lists).
  Blockers unchanged (B1, VRF_DEF_MUST, PCS_PARENT_MUST,
  NO_RENDERER); reserved pools stay holdout-only; training
  held, $0 spend.
