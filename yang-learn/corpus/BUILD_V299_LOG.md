# Corpus v299 build log — DEPTH tranche 296 (RS, TenGigabitEthernet interface-native profiles, third pass, final)

Plan: `yang-learn/CORPUS_V299_PLAN.md` (commit 5fd5fdbc6,
committed BEFORE any v299 generation). RS-only tranche over the v104
TenGigabitEthernet interface-native ground — the THIRD and FINAL RS
pass over that supply (the v282–v298 multi-pass precedent):
hand-authored deployment profiles P1160–P1165 train, P1166/P1167
holdout, each rule a declarative predicate over one of the v104
range classes disjoint from the v105 first-pass and v298
second-pass leaves, 15 questions per rule,
verdicts computed by the in-generator predicate and re-evaluated
independently by fresh checker code. Method: pyang facts only,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training. Shape disclosure
(plan header): only 21 eligible range classes remain, so the train
part is five 4-rule profiles plus one final 1-rule profile = 315
records (not the standard 360; no leaf reused and no ineligible leaf
admitted to pad it — the v290/v292 final-partial precedent).
Supply disclosure
(plan §1): the v104 GO supply carries 113 classes (86 range / 27
enumeration); 69 of the 86 range classes are eligible under the
established selection rule (single range, width ≥6) — 24 covered
in v105, 24 in v298, 21 here; the 17 excluded range classes (1
width<6, 16 multi-range/typedef) and all 27 enumeration classes keep their
v104 IV/SR/TE depth (derive_v299.py in hidden_files/v299probe/:
exactly 113 classes, 86 range / 27 enumeration, 77 SR/TE-eligible,
1 PRE_EXCLUDED, ALL_CLASSES_OK True).

Baseline: train 206,984 / dev 13,165 / holdouts 42,032; coverage
75,194 raw / 39,780 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v299 (generated FIRST)

Generator: `gen_corpus_v299.py holdout`. Reservations: profiles
P1166/P1167 only.

- generated **120**: RS 120 (P1166 60 / P1167 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v299
- independent verification `verify_v299_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v299.py`, `verify_v299_common.py`,
`verify_v299_holdout.py` and `verify_v299_rs.py` were written
after the plan commit 5fd5fdbc6 and are committed with this
batch (same as v20–v298 practice); no v299 generation preceded
the plan commit. The generator was adapted from
gen_corpus_v298.py (disclosed adaptations in CORPUS_V299_PLAN.md
§3) and diffed against it (normalizing the renamed tokens)
before any generation; the only differences are the intended
version/profile/supply/shape changes. No adaptation fixes were
needed during bring-up.

## Batch 2 — RS (`rs_tengig`)

Generator: `gen_corpus_v299.py rs_tengig`. Profiles P1160–P1165.

- generated **315**; prompt dedupes **0**
- final **315**: splits train 290 / dev 25 (exactly the
  split predicted in plan §3 for quota 21); verdicts allowed 201 /
  not_allowed 114
- independent verification `verify_v299_rs.py`: **315 checked,
  0 errors** (first run clean)
- holdout re-verified after the train part landed:
  **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** (RS records carry no yangson arbitration;
  base ranges are pyang facts from the v104 classes() table)
- prompt dedupes: **0** (holdout 0, RS 0)
- relabels: 0; padding: none
- IV / SR/TE / PM / PV: not generated in this tranche — RS
  only; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +290 / dev +25; holdout-v299 120
- corpus total after v299: **train 207,274** / dev 13,190 /
  holdouts 42,152
- coverage (strict, v3_coverage.py accounting): before v299
  75,194 raw / 39,780 normalized → after v299 additions
  **75,194 raw / 39,780 normalized** (flat — every RS
  rule-target leaf was already evidenced by v104; 97.6% of
  the 77,026 goal). This tranche's gain is RS depth over
  21 further classes, reported as such.
- manifest: `corpus/manifest_v299_addendum.json`
- git freeze check: no v1–v298 corpus file modified by this
  build (all v299 work in new files)
- MILESTONE: with v299 the TenGigabitEthernet interface-native
  tree has RS depth over 69 of its 69 eligible v104 range
  classes cumulatively (24 in v105, 24 in v298, 21 here) —
  every range class eligible under the established selection
  rule now has RS depth, and the eligible RS supply of this
  tree is EXHAUSTED. What remains on this supply: the 17
  width<6 / multi-range / typedef-chained leaves (excluded
  until a rule covers them) and the 27 enumeration classes
  (v104 IV/SR/TE depth only); then the deferred
  protocol-under-TenGigabitEthernet subtrees and
  cross-family compositions;
  L2LISP-subinterface / MFR-subinterface remain blocked
  (companion parents are reserved holdout lists). Blockers
  unchanged (B1, VRF_DEF_MUST, PCS_PARENT_MUST, NO_RENDERER);
  reserved pools stay holdout-only; training held, $0 spend.
