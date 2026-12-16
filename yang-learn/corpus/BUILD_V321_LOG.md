# Corpus v321 build log — DEPTH tranche 318 (RS, ospfv3-under-TwoHundredGigE profiles, second pass)

Plan: `yang-learn/CORPUS_V321_PLAN.md` (commit 70f301225,
committed BEFORE any v321 generation). RS-only tranche over the v136
ospfv3-under-TwoHundredGigE ground — the SECOND RS pass over
that supply (the v314–v317 multi-pass precedent): hand-authored
deployment profiles P1307–P1312 train, P1313/P1314 holdout, each
rule a declarative predicate over one of the v136 range classes
disjoint from the v137 leaves, 15 questions per rule,
verdicts computed by the in-generator predicate and re-evaluated
independently by fresh checker code. Method: pyang facts only,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training. Supply disclosure
(plan §1): the v136 GO supply carries 103 classes (99 range / 4
enumeration); 99 of the range classes are eligible under the
established selection rule (single range, width ≥6) — 24 covered
in v137, and this tranche takes the FIRST 24 of the 75 that
remain, in `classes()` table order, leaving 51 eligible classes
for later passes; all 4 enumeration classes keep their
v136 IV/SR/TE depth (derive_v321.py in hidden_files/v321probe/:
exactly 103 classes, 99 range / 4 enumeration, 67 SR/TE-eligible,
0 PRE_EXCLUDED, ALL_CLASSES_OK True). Shape: standard — 6 train
profiles × 4 rules × 15 = 360 RS records, holdout 2 profiles ×
4 rules × 15 = 120 records.

Baseline: train 212,669 / dev 13,600 / holdouts 44,447; coverage
75,194 raw / 39,780 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v321 (generated FIRST)

Generator: `gen_corpus_v321.py holdout`. Reservations: profiles
P1313/P1314 only.

- generated **120**: RS 120 (P1313 60 / P1314 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v321
- independent verification `verify_v321_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v321.py`, `verify_v321_common.py`,
`verify_v321_holdout.py` and `verify_v321_rs.py` were written
after the plan commit 70f301225 and are committed with this
batch (same as v20–v320 practice); no v321 generation preceded
the plan commit. The generator was adapted from
gen_corpus_v314.py (disclosed adaptations in CORPUS_V321_PLAN.md
§3) and diffed against it (normalizing the renamed tokens)
before any generation; the only differences are the intended
version/profile/supply/shape changes. No adaptation fixes were
needed during bring-up.

## Batch 2 — RS (`rs_200ospf`)

Generator: `gen_corpus_v321.py rs_200ospf`. Profiles P1307–P1312.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25 (exactly the
  split predicted in plan §3 for quota 24); verdicts allowed 232 /
  not_allowed 128
- independent verification `verify_v321_rs.py`: **360 checked,
  0 errors** (first run clean)
- holdout re-verified after the train part landed:
  **120 checked, 0 errors**
