# Corpus v294 build log — DEPTH tranche 291 (RS, ospfv3-under-GigabitEthernet profiles, third pass)

Plan: `yang-learn/CORPUS_V294_PLAN.md` (commit aedabc4a7, committed
BEFORE any v294 generation). RS-only tranche over the v95
ospfv3-under-GigabitEthernet ground — the THIRD RS pass over
that supply (the v282–v293 multi-pass precedent): hand-authored
deployment profiles P1129–P1134 train, P1135/P1136 holdout, each
rule a declarative predicate over one of the v95 range classes
disjoint from the v96+v293 leaves, 15 questions per rule,
verdicts computed by the in-generator predicate and re-evaluated
independently by fresh checker code. Method: pyang facts only,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training. Supply disclosure
(plan §1): the v95 GO supply carries 103 classes (99 range / 4
enumeration); 72 of the 99 range classes have RS depth after
this tranche (24 v96 + 24 v293 + 24 here) — this tranche takes the first
24 of the 51 classes that remained eligible under the
established selection rule (single range, width ≥6) after v96+v293,
in `classes()` table order; the remaining 27 eligible range
classes and the 4 enumeration classes keep their v95 IV/SR/TE
depth (derive_v294.py in hidden_files/v294probe/: exactly 103
classes, 99 range / 4 enumeration, 67 SR/TE-eligible, 0
PRE_EXCLUDED, ALL_CLASSES_OK True).

Baseline: train 205,799 / dev 13,075 / holdouts 41,507; coverage
75,194 raw / 39,780 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v294 (generated FIRST)

Generator: `gen_corpus_v294.py holdout`. Reservations: profiles
P1135/P1136 only.

- generated **120**: RS 120 (P1135 60 / P1136 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v294
- independent verification `verify_v294_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v294.py`, `verify_v294_common.py`,
`verify_v294_holdout.py` and `verify_v294_rs.py` were written
after the plan commit aedabc4a7 and are committed with this
batch (same as v20–v293 practice); no v294 generation preceded
the plan commit. The generator was adapted from
gen_corpus_v96.py (disclosed adaptations in CORPUS_V294_PLAN.md
§3) and diffed against it (normalizing the renamed tokens)
before any generation; the only differences are the intended
version/profile/supply changes.

## Batch 2 — RS (`rs_gi`)

Generator: `gen_corpus_v294.py rs_gi`. Profiles P1129–P1134.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25 (exactly the
  split predicted in plan §3 for quota 24); verdicts allowed 231 /
  not_allowed 129
- independent verification `verify_v294_rs.py`: **360 checked,
  0 errors** (first run clean)
- holdout re-verified after the train part landed:
  **120 checked, 0 errors**
