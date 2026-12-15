# Corpus v293 build log — DEPTH tranche 290 (RS, ospfv3-under-GigabitEthernet profiles, second pass)

Plan: `yang-learn/CORPUS_V293_PLAN.md` (commit c110c36b4, committed
BEFORE any v293 generation). RS-only tranche over the v95
ospfv3-under-GigabitEthernet ground — the SECOND RS pass over
that supply (the v282–v292 multi-pass precedent): hand-authored
deployment profiles P1121–P1126 train, P1127/P1128 holdout, each
rule a declarative predicate over one of the v95 range classes
disjoint from the v96 first-pass leaves, 15 questions per rule,
verdicts computed by the in-generator predicate and re-evaluated
independently by fresh checker code. Method: pyang facts only,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training. Supply disclosure
(plan §1): the v95 GO supply carries 103 classes (99 range / 4
enumeration); 48 of the 99 range classes have RS depth after
this tranche (24 v96 + 24 here) — this tranche takes the first
24 of the 75 classes that remained eligible under the
established selection rule (single range, width ≥6) after v96,
in `classes()` table order; the remaining 51 eligible range
classes and the 4 enumeration classes keep their v95 IV/SR/TE
depth (derive_v293.py in hidden_files/v293probe/: exactly 103
classes, 99 range / 4 enumeration, 67 SR/TE-eligible, 0
PRE_EXCLUDED, ALL_CLASSES_OK True).

Baseline: train 205,464 / dev 13,050 / holdouts 41,387; coverage
75,194 raw / 39,780 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v293 (generated FIRST)

Generator: `gen_corpus_v293.py holdout`. Reservations: profiles
P1127/P1128 only.

- generated **120**: RS 120 (P1127 60 / P1128 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v293
- independent verification `verify_v293_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v293.py`, `verify_v293_common.py`,
`verify_v293_holdout.py` and `verify_v293_rs.py` were written
after the plan commit c110c36b4 and are committed with this
batch (same as v20–v292 practice); no v293 generation preceded
the plan commit. The generator was adapted from
gen_corpus_v96.py (disclosed adaptations in CORPUS_V293_PLAN.md
§3) and diffed against it (normalizing the renamed tokens)
before any generation; the only differences are the intended
version/profile/supply changes.
