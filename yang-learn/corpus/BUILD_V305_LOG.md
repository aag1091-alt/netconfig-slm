# Corpus v305 build log — DEPTH tranche 302 (RS, FortyGigabitEthernet interface-native profiles, second pass)

Plan: `yang-learn/CORPUS_V305_PLAN.md` (commit 687ef6c28,
committed BEFORE any v305 generation). RS-only tranche over the v114
FortyGigabitEthernet interface-native ground — the SECOND RS pass over
that supply (the v282–v304 multi-pass precedent): hand-authored
deployment profiles P1199–P1204 train, P1205/P1206 holdout, each
rule a declarative predicate over one of the v114 range classes
disjoint from the v115 leaves, 15 questions per rule,
verdicts computed by the in-generator predicate and re-evaluated
independently by fresh checker code. Method: pyang facts only,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training. Supply disclosure
(plan §1): the v114 GO supply carries 112 classes (85 range /
27 enumeration); 48 of the 85 range classes have RS depth after
this tranche (24 v115 + 24 here) — this tranche takes the FIRST
24 of the classes that remained eligible under the
established selection rule (single range, width ≥6) after v115,
in `classes()` table order; 20 eligible range classes remain
for a third pass and the 17 excluded range classes (1 width<6,
16 multi-range/typedef) keep their v114 IV/SR/TE depth
(derive_v305.py in hidden_files/v305probe/: exactly 112
classes, 85 range / 27 enumeration, 76 SR/TE-eligible, 1
PRE_EXCLUDED, ALL_CLASSES_OK True; the same derivation
machine-checked the two skips ahead of this supply in
first-pass order — v108 isis: 24 range classes, all RS-covered
by the 24 v109 leaf constants; v112 ipv6: 9 range classes, the
v113 RS leaves equal them exactly). The one structural
difference from the v104 TenGigabitEthernet supply: the
`cts/role-based/sgt-map/sgt` class is not a FortyGigabitEthernet
candidate at all, so the 24th selected leaf is
`mpls/traffic-eng/administrative-weight`.

Baseline: train 208,459 / dev 13,280 / holdouts 42,677; coverage
75,194 raw / 39,780 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v305 (generated FIRST)

Generator: `gen_corpus_v305.py holdout`. Reservations: profiles
P1205/P1206 only.

- generated **120**: RS 120 (P1205 60 / P1206 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v305
- independent verification `verify_v305_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v305.py`, `verify_v305_common.py`,
`verify_v305_holdout.py` and `verify_v305_rs.py` were written
after the plan commit 687ef6c28 and are committed with this
batch (same as v20–v304 practice); no v305 generation preceded
the plan commit. The generator was adapted from
gen_corpus_v304.py (disclosed adaptations in CORPUS_V305_PLAN.md
§3) and diffed against it (normalizing the renamed tokens)
before any generation; the only differences are the intended
version/profile/supply/shape changes. No adaptation fixes were
needed during bring-up.

## Batch 2 — RS (`rs_fgi`)

Generator: `gen_corpus_v305.py rs_fgi`. Profiles P1199–P1204.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25 (exactly the
  split predicted in plan §3 for quota 24); verdicts allowed 238 /
  not_allowed 122
- independent verification `verify_v305_rs.py`: **360 checked,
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

- additions: train +335 / dev +25; holdout-v305 120
- corpus total after v305: **train 208,794** / dev 13,305 /
  holdouts 42,797
- coverage (strict, v3_coverage.py accounting): before v305
  75,194 raw / 39,780 normalized → after v305 additions
  **75,194 raw / 39,780 normalized** (flat — every RS
  rule-target leaf was already evidenced by v114; 97.6% of
  the 77,026 goal). This tranche's gain is RS depth over
  24 further classes, reported as such.
- manifest: `corpus/manifest_v305_addendum.json`
- git freeze check: no v1–v304 corpus file modified by this
  build (all v305 work in new files)
- MILESTONE: with v305 the FortyGigabitEthernet
  interface-native tree has RS depth over 48 of its 85 v114
  range classes cumulatively (24 in v115, 24 here); 20
  eligible range classes remain for a third pass. What
  remains in first-pass order after this supply: the
  ospfv3-under-FortyGigabitEthernet RS second passes (the
  v116 supply), then the other FortyGigabitEthernet protocol
  supplies and the other interface list types' supplies in
  first-pass order, then cross-family
  compositions; L2LISP-subinterface / MFR-subinterface remain
  blocked (companion parents are reserved holdout lists).
  Blockers unchanged (B1, VRF_DEF_MUST, PCS_PARENT_MUST,
  NO_RENDERER); reserved pools stay holdout-only; training
  held, $0 spend.
