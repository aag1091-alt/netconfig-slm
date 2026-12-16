# Corpus v317 build log — DEPTH tranche 314 (RS, ospfv3-under-FiftyGigabitEthernet profiles, fifth pass, final partial)

Plan: `yang-learn/CORPUS_V317_PLAN.md` (commit fc93060a5,
committed BEFORE any v317 generation). RS-only tranche over the v126
ospfv3-under-FiftyGigabitEthernet ground — the FIFTH and FINAL RS pass over
that supply (the v282–v316 multi-pass precedent): hand-authored
deployment profile P1285 train, P1286 holdout, each
rule a declarative predicate over one of the v126 range classes
disjoint from the v127+v314+v315+v316 leaves, 15 questions per rule,
verdicts computed by the in-generator predicate and re-evaluated
independently by fresh checker code. Method: pyang facts only,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training. Supply disclosure
(plan §1): the v126 GO supply carries 103 classes (99 range / 4
enumeration); 99 of the 99 range classes have RS depth after
this tranche (24 v127 + 24 v314 + 24 v315 + 24 v316 + 3 here) — this tranche takes ALL
3 of the classes that remained eligible under the
established selection rule (single range, width ≥6) after v127+v314+v315+v316,
in `classes()` table order; the 4 enumeration classes keep their v126 IV/SR/TE
depth (derive_v317.py in hidden_files/v317probe/: exactly 103
classes, 99 range / 4 enumeration, 67 SR/TE-eligible, 0
PRE_EXCLUDED, ALL_CLASSES_OK True). Shape disclosure (plan §1,
the v290/v296/v303 final-partial precedent): only 3 eligible leaves remain,
so this tranche is 1 train profile × 3 rules × 15 = 45 RS records
and 1 holdout profile × 3 rules × 15 = 45 records — no leaf reused
and no ineligible leaf admitted to pad it to the standard shape.

Baseline: train 211,889 / dev 13,540 / holdouts 44,042; coverage
75,194 raw / 39,780 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v317 (generated FIRST)

Generator: `gen_corpus_v317.py holdout`. Reservations: profile
P1286 only.

- generated **45**: RS 45 (P1286 45)
- prompt-overlap drops **0**
- final **45**: split held_out_v317
- independent verification `verify_v317_holdout.py`: **45
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v317.py`, `verify_v317_common.py`,
`verify_v317_holdout.py` and `verify_v317_rs.py` were written
after the plan commit fc93060a5 and are committed with this
batch (same as v20–v316 practice); no v317 generation preceded
the plan commit. The generator was adapted from
gen_corpus_v316.py (disclosed adaptations in CORPUS_V317_PLAN.md
§3) and diffed against it (normalizing the renamed tokens)
before any generation; the only differences are the intended
version/profile/supply/shape changes. No bring-up fixes were
needed; no labels changed.

## Batch 2 — RS (`rs_50ospf`)

Generator: `gen_corpus_v317.py rs_50ospf`. Profile P1285.

- generated **45**; prompt dedupes **0**
- final **45**: splits train 40 / dev 5 (exactly the
  split predicted in plan §3 for quota 3); verdicts allowed 30 /
  not_allowed 15
- independent verification `verify_v317_rs.py`: **45 checked,
  0 errors** (first run clean)
- holdout re-verified after the train part landed:
  **45 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** (RS records carry no yangson arbitration;
  base ranges are pyang facts from the v126 classes() table)
- prompt dedupes: **0** (holdout 0, RS 0)
- relabels: 0; padding: none
- IV / SR/TE / PM / PV: not generated in this tranche — RS
  only; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +40 / dev +5; holdout-v317 45
- corpus total after v317: **train 211,929** / dev 13,545 /
  holdouts 44,087
- coverage (strict, v3_coverage.py accounting): before v317
  75,194 raw / 39,780 normalized → after v317 additions
  **75,194 raw / 39,780 normalized** (flat — every RS
  rule-target leaf was already evidenced by v126; 97.6% of
  the 77,026 goal). This tranche's gain is RS depth over
  3 further classes, reported as such.
- manifest: `corpus/manifest_v317_addendum.json`
- git freeze check: no v1–v316 corpus file modified by this
  build (all v317 work in new files)
- MILESTONE: with v317 the ospfv3-under-FiftyGigabitEthernet
  tree has RS depth over ALL 99 of its 99 v126 range classes
  cumulatively (24 in v127, 24 in v314, 24 in v315, 24 in v316, 3 here), and the eligible RS
  supply of that tree under the established selection rule is
  EXHAUSTED. What remains on this
  supply: the 4 enumeration classes (v126 IV/SR/TE depth
  only); then
  the ip-under-FiftyGigabitEthernet supply (v130, first RS pass v131) awaits its second pass, per the established supply
  order; the isis (v128) and ipv6 (v132) supplies having been
  fully RS-covered in their first passes (v129/v133,
  machine-checked in the v312 derivation);
  L2LISP-subinterface / MFR-subinterface remain blocked
  (companion parents are reserved holdout lists).
  Blockers unchanged (B1, VRF_DEF_MUST, PCS_PARENT_MUST,
  NO_RENDERER); reserved pools stay holdout-only; training
  held, $0 spend.
