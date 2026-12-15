# Corpus v303 build log — DEPTH tranche 300 (RS, ospfv3-under-TenGigabitEthernet profiles, fifth pass, final partial)

Plan: `yang-learn/CORPUS_V303_PLAN.md` (commit d60f0fc29,
committed BEFORE any v303 generation). RS-only tranche over the v106
ospfv3-under-TenGigabitEthernet ground — the FIFTH and FINAL RS pass over
that supply (the v282–v302 multi-pass precedent): hand-authored
deployment profile P1192 train, P1193 holdout, each
rule a declarative predicate over one of the v106 range classes
disjoint from the v107+v300+v301+v302 earlier-pass leaves, 15 questions per rule,
verdicts computed by the in-generator predicate and re-evaluated
independently by fresh checker code. Method: pyang facts only,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training. Supply disclosure
(plan §1): the v106 GO supply carries 103 classes (99 range / 4
enumeration); 99 of the 99 range classes have RS depth after
this tranche (24 v107 + 24 v300 + 24 v301 + 24 v302 + 3 here) — this tranche takes ALL
3 of the classes that remained eligible under the
established selection rule (single range, width ≥6) after v107+v300+v301+v302,
in `classes()` table order; the 4 enumeration classes keep their v106 IV/SR/TE
depth (derive_v303.py in hidden_files/v303probe/: exactly 103
classes, 99 range / 4 enumeration, 67 SR/TE-eligible, 0
PRE_EXCLUDED, ALL_CLASSES_OK True). Shape disclosure (plan §1,
the v290/v296 final-partial precedent): only 3 eligible leaves remain,
so this tranche is 1 train profile × 3 rules × 15 = 45 RS records
and 1 holdout profile × 3 rules × 15 = 45 records — no leaf reused
and no ineligible leaf admitted to pad it to the standard shape.

Baseline: train 208,279 / dev 13,265 / holdouts 42,512; coverage
75,194 raw / 39,780 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v303 (generated FIRST)

Generator: `gen_corpus_v303.py holdout`. Reservations: profile
P1193 only.

- generated **45**: RS 45 (P1193 45)
- prompt-overlap drops **0**
- final **45**: split held_out_v303
- independent verification `verify_v303_holdout.py`: **45
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v303.py`, `verify_v303_common.py`,
`verify_v303_holdout.py` and `verify_v303_rs.py` were written
after the plan commit d60f0fc29 and are committed with this
batch (same as v20–v302 practice); no v303 generation preceded
the plan commit. The generator was adapted from
gen_corpus_v302.py (disclosed adaptations in CORPUS_V303_PLAN.md
§3) and diffed against it (normalizing the renamed tokens)
before any generation; the only differences are the intended
version/profile/supply/shape changes. No adaptation fixes were
needed during bring-up.

## Batch 2 — RS (`rs_tospf`)

Generator: `gen_corpus_v303.py rs_tospf`. Profile P1192.

- generated **45**; prompt dedupes **0**
- final **45**: splits train 40 / dev 5 (exactly the
  split predicted in plan §3 for quota 3); verdicts allowed 30 /
  not_allowed 15
- independent verification `verify_v303_rs.py`: **45 checked,
  0 errors** (first run clean)
- holdout re-verified after the train part landed:
  **45 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** (RS records carry no yangson arbitration;
  base ranges are pyang facts from the v106 classes() table)
- prompt dedupes: **0** (holdout 0, RS 0)
- relabels: 0; padding: none
- IV / SR/TE / PM / PV: not generated in this tranche — RS
  only; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +40 / dev +5; holdout-v303 45
- corpus total after v303: **train 208,319** / dev 13,270 /
  holdouts 42,557
- coverage (strict, v3_coverage.py accounting): before v303
  75,194 raw / 39,780 normalized → after v303 additions
  **75,194 raw / 39,780 normalized** (flat — every RS
  rule-target leaf was already evidenced by v106; 97.6% of
  the 77,026 goal). This tranche's gain is RS depth over
  3 further classes, reported as such.
- manifest: `corpus/manifest_v303_addendum.json`
- git freeze check: no v1–v302 corpus file modified by this
  build (all v303 work in new files)
- MILESTONE: with v303 the ospfv3-under-TenGigabitEthernet
  tree has RS depth over ALL 99 of its 99 v106 range classes
  cumulatively (24 in v107, 24 in v300, 24 in v301, 24 in v302, 3 here), and the eligible RS
  supply of that tree under the established selection rule is
  EXHAUSTED. What remains on this
  supply: the 4 enumeration classes (v106 IV/SR/TE depth
  only); then
  the remaining protocol-under-TenGigabitEthernet RS second
  passes (isis, ip, ipv6 supplies) and cross-family
  compositions; L2LISP-subinterface / MFR-subinterface remain
  blocked (companion parents are reserved holdout lists).
  Blockers unchanged (B1, VRF_DEF_MUST, PCS_PARENT_MUST,
  NO_RENDERER); reserved pools stay holdout-only; training
  held, $0 spend.
