# Corpus v306 build log — DEPTH tranche 303 (RS, FortyGigabitEthernet interface-native profiles, third/final pass)

Plan: `yang-learn/CORPUS_V306_PLAN.md` (commit a6c0bad76,
committed BEFORE any v306 generation). RS-only tranche over the v114
FortyGigabitEthernet interface-native ground — the THIRD and FINAL RS
pass over that supply (the v282–v305 multi-pass precedent):
hand-authored deployment profiles P1207–P1211 train, P1212/P1213
holdout, each rule a declarative predicate over one of the v114 range
classes disjoint from the v115 + v305 leaves, 15 questions per rule,
verdicts computed by the in-generator predicate and re-evaluated
independently by fresh checker code. Method: pyang facts only,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training. Supply disclosure
(plan §1): the v114 GO supply carries 112 classes (85 range /
27 enumeration); 68 of the 85 range classes have RS depth after
this tranche (24 v115 + 24 v305 + 20 here) — this tranche takes
ALL of the classes that remained eligible under the
established selection rule (single range, width ≥6) after v115+v305,
in `classes()` table order; no eligible range classes remain
after this pass and the 17 excluded range classes (1 width<6,
16 multi-range/typedef) keep their v114 IV/SR/TE depth
(derive_v306.py in hidden_files/v306probe/: exactly 112
classes, 85 range / 27 enumeration, 76 SR/TE-eligible, 1
PRE_EXCLUDED, ALL_CLASSES_OK True; USED_RS v115 24 + v305 24 = 48,
REMAINING_ELIGIBLE 20, highest profile id in use before this
tranche = P1206). The one structural difference from the v104
TenGigabitEthernet supply: the `cts/role-based/sgt-map/sgt` class
is not a FortyGigabitEthernet candidate at all, and the
`mpls/traffic-eng/administrative-weight` leaf — the first leaf of
the TenGigabitEthernet third pass (v299) — was already covered
for FortyGigabitEthernet in the v305 second pass, so this pass
is the v299 design shifted by that one leaf.

Baseline: train 208,794 / dev 13,305 / holdouts 42,797; coverage
75,194 raw / 39,780 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v306 (generated FIRST)

Generator: `gen_corpus_v306.py holdout`. Reservations: profiles
P1212/P1213 only.

- generated **120**: RS 120 (P1212 60 / P1213 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v306
- independent verification `verify_v306_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v306.py`, `verify_v306_common.py`,
`verify_v306_holdout.py` and `verify_v306_rs.py` were written
after the plan commit a6c0bad76 and are committed with this
batch (same as v20–v305 practice); no v306 generation preceded
the plan commit. The generator was adapted from
gen_corpus_v305.py (disclosed adaptations in CORPUS_V306_PLAN.md
§3) and diffed against it (normalizing the renamed tokens)
before any generation; the only differences are the intended
version/profile/supply/shape changes. No adaptation fixes were
needed during bring-up.

## Batch 2 — RS (`rs_fgi`)

Generator: `gen_corpus_v306.py rs_fgi`. Profiles P1207–P1211.

- generated **300**; prompt dedupes **0**
- final **300**: splits train 280 / dev 20 (exactly the
  split predicted in plan §3 for quota 20); verdicts allowed 191 /
  not_allowed 109
- independent verification `verify_v306_rs.py`: **300 checked,
  0 errors** (first run clean)
- holdout re-verified after the train part landed:
  **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** (RS records carry no yangson arbitration;
  base ranges are pyang facts from the v114 classes() table)
- prompt dedupes: **0** (holdout 0, RS 0)
- relabels: 0; padding: none
- IV / SR/TE / PM / PV: not generated in this tranche — RS
  only; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +280 / dev +20; holdout-v306 120
- corpus total after v306: **train 209,074** / dev 13,325 /
  holdouts 42,917
- coverage (strict, v3_coverage.py accounting): before v306
  75,194 raw / 39,780 normalized → after v306 additions
  **75,194 raw / 39,780 normalized** (flat — every RS
  rule-target leaf was already evidenced by v114; 97.6% of
  the 77,026 goal). This tranche's gain is RS depth over
  20 further classes, reported as such.
- manifest: `corpus/manifest_v306_addendum.json`
- git freeze check: no v1–v305 corpus file modified by this
  build (all v306 work in new files)
- MILESTONE: with v306 the FortyGigabitEthernet
  interface-native tree has RS depth over 68 of its 85 v114
  range classes cumulatively (24 in v115, 24 in v305, 20 here)
  and its eligible RS supply is EXHAUSTED under the selection
  rule. What remains in first-pass order after this supply: the
  ospfv3-under-FortyGigabitEthernet RS second passes (the
  v116 supply), then the other FortyGigabitEthernet protocol
  supplies and the other interface list types' supplies in
  first-pass order, then cross-family
  compositions; L2LISP-subinterface / MFR-subinterface remain
  blocked (companion parents are reserved holdout lists).
  Blockers unchanged (B1, VRF_DEF_MUST, PCS_PARENT_MUST,
  NO_RENDERER); reserved pools stay holdout-only; training
  held, $0 spend.
