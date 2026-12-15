# Corpus v300 build log — DEPTH tranche 297 (RS, ospfv3-under-TenGigabitEthernet profiles, second pass)

Plan: `yang-learn/CORPUS_V300_PLAN.md` (commit 4386906bf,
committed BEFORE any v300 generation). RS-only tranche over the v106
ospfv3-under-TenGigabitEthernet ground — the SECOND RS pass over
that supply (the v282–v299 multi-pass precedent): hand-authored
deployment profiles P1168–P1173 train, P1174/P1175 holdout, each
rule a declarative predicate over one of the v106 range classes
disjoint from the v107 first-pass leaves, 15 questions per rule,
verdicts computed by the in-generator predicate and re-evaluated
independently by fresh checker code. Method: pyang facts only,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training. Supply disclosure
(plan §1): the v106 GO supply carries 103 classes (99 range / 4
enumeration); 48 of the 99 range classes have RS depth after
this tranche (24 v107 + 24 here) — this tranche takes the first
24 of the 75 classes that remained eligible under the
established selection rule (single range, width ≥6) after v107,
in `classes()` table order; the remaining 51 eligible range
classes and the 4 enumeration classes keep their v106 IV/SR/TE
depth (derive_v300.py in hidden_files/v300probe/: exactly 103
classes, 99 range / 4 enumeration, 67 SR/TE-eligible, 0
PRE_EXCLUDED, ALL_CLASSES_OK True).

Baseline: train 207,274 / dev 13,190 / holdouts 42,152; coverage
75,194 raw / 39,780 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v300 (generated FIRST)

Generator: `gen_corpus_v300.py holdout`. Reservations: profiles
P1174/P1175 only.

- generated **120**: RS 120 (P1174 60 / P1175 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v300
- independent verification `verify_v300_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v300.py`, `verify_v300_common.py`,
`verify_v300_holdout.py` and `verify_v300_rs.py` were written
after the plan commit 4386906bf and are committed with this
batch (same as v20–v299 practice); no v300 generation preceded
the plan commit. The generator was adapted from
gen_corpus_v107.py (disclosed adaptations in CORPUS_V300_PLAN.md
§3) and diffed against it (normalizing the renamed tokens)
before any generation; the only differences are the intended
version/profile/supply changes. No adaptation fixes were
needed during bring-up.

## Batch 2 — RS (`rs_tospf`)

Generator: `gen_corpus_v300.py rs_tospf`. Profiles P1168–P1173.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25 (exactly the
  split predicted in plan §3 for quota 24); verdicts allowed 232 /
  not_allowed 128
- independent verification `verify_v300_rs.py`: **360 checked,
  0 errors** (first run clean)
- holdout re-verified after the train part landed:
  **120 checked, 0 errors**
