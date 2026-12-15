# Corpus v302 build log — DEPTH tranche 299 (RS, ospfv3-under-TenGigabitEthernet profiles, fourth pass)

Plan: `yang-learn/CORPUS_V302_PLAN.md` (commit a7db72ea3,
committed BEFORE any v302 generation). RS-only tranche over the v106
ospfv3-under-TenGigabitEthernet ground — the FOURTH RS pass over
that supply (the v282–v301 multi-pass precedent): hand-authored
deployment profiles P1184–P1189 train, P1190/P1191 holdout, each
rule a declarative predicate over one of the v106 range classes
disjoint from the v107+v300+v301 earlier-pass leaves, 15 questions per rule,
verdicts computed by the in-generator predicate and re-evaluated
independently by fresh checker code. Method: pyang facts only,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training. Supply disclosure
(plan §1): the v106 GO supply carries 103 classes (99 range / 4
enumeration); 96 of the 99 range classes have RS depth after
this tranche (24 v107 + 24 v300 + 24 v301 + 24 here) — this tranche takes the first
24 of the 27 classes that remained eligible under the
established selection rule (single range, width ≥6) after v107+v300+v301,
in `classes()` table order; the remaining 3 eligible range
classes and the 4 enumeration classes keep their v106 IV/SR/TE
depth (derive_v302.py in hidden_files/v302probe/: exactly 103
classes, 99 range / 4 enumeration, 67 SR/TE-eligible, 0
PRE_EXCLUDED, ALL_CLASSES_OK True).

Baseline: train 207,944 / dev 13,240 / holdouts 42,392; coverage
75,194 raw / 39,780 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v302 (generated FIRST)

Generator: `gen_corpus_v302.py holdout`. Reservations: profiles
P1190/P1191 only.

- generated **120**: RS 120 (P1190 60 / P1191 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v302
- independent verification `verify_v302_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v302.py`, `verify_v302_common.py`,
`verify_v302_holdout.py` and `verify_v302_rs.py` were written
after the plan commit a7db72ea3 and are committed with this
batch (same as v20–v301 practice); no v302 generation preceded
the plan commit. The generator was adapted from
gen_corpus_v301.py (disclosed adaptations in CORPUS_V302_PLAN.md
§3) and diffed against it (normalizing the renamed tokens)
before any generation; the only differences are the intended
version/profile/supply changes. No adaptation fixes were
needed during bring-up.

## Batch 2 — RS (`rs_tospf`)

Generator: `gen_corpus_v302.py rs_tospf`. Profiles P1184–P1189.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25 (exactly the
  split predicted in plan §3 for quota 24); verdicts allowed 230 /
  not_allowed 130
- independent verification `verify_v302_rs.py`: **360 checked,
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

- additions: train +335 / dev +25; holdout-v302 120
- corpus total after v302: **train 208,279** / dev 13,265 /
  holdouts 42,512
- coverage (strict, v3_coverage.py accounting): before v302
  75,194 raw / 39,780 normalized → after v302 additions
  **75,194 raw / 39,780 normalized** (flat — every RS
  rule-target leaf was already evidenced by v106; 97.6% of
  the 77,026 goal). This tranche's gain is RS depth over
  24 further classes, reported as such.
- manifest: `corpus/manifest_v302_addendum.json`
- git freeze check: no v1–v301 corpus file modified by this
  build (all v302 work in new files)
- MILESTONE: with v302 the ospfv3-under-TenGigabitEthernet
  tree has RS depth over 96 of its 99 v106 range classes
  cumulatively (24 in v107, 24 in v300, 24 in v301, 24 here) — 3 eligible range
  classes remain for a later final RS pass over this supply, plus
  the 4 enumeration classes (v106 IV/SR/TE depth only); then
  the remaining protocol-under-TenGigabitEthernet RS second
  passes (isis, ip, ipv6 supplies) and cross-family
  compositions; L2LISP-subinterface / MFR-subinterface remain
  blocked (companion parents are reserved holdout lists).
  Blockers unchanged (B1, VRF_DEF_MUST, PCS_PARENT_MUST,
  NO_RENDERER); reserved pools stay holdout-only; training
  held, $0 spend.
