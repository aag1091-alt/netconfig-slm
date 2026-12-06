# Corpus v107 build log — DEPTH tranche 104 (RS, ospfv3-under-TenGigabitEthernet profiles)

Plan: `yang-learn/CORPUS_V107_PLAN.md` (commit 47f85230, committed
BEFORE any v107 generation). Built 2026-12-06 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v106 completed IV/SR/TE depth over the
ospfv3-under-TenGigabitEthernet subtree; this tranche supplies
the RS profiles deferred there, mirroring v96's
ospfv3-under-GigabitEthernet RS tranche with the list type changed.

Generator: `gen_corpus_v107.py` (adapted from gen_corpus_v96.py;
disclosed adaptations: GigabitEthernet → TenGigabitEthernet in
all 24 rule-leaf paths, profile ids P343–P348 train / P349/P350
holdout continuing the global sequence, part name rs_tospf,
finalize base-file set extended with the v96–v106 additions,
v107 ids/groups/origins, blockers text updated with the v104
probe's 63 NO-GO TenGigabitEthernet classes). Rule predicates,
thresholds and question values are carried from v96 unchanged —
the 24 leaves were re-verified in the v106 `classes()` table
2026-12-06 before generation: all present, ranges identical to
v96 §1, all range kind, must/when-free by the v106 class filter
(99 range classes in the v106 GO supply).

Baseline (counted on disk 2026-12-06, manifest accounting):
train 123,068 / dev 6,056 / holdouts 16,313; coverage 75,118 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v107 (generated FIRST)

Generator: `gen_corpus_v107.py holdout`. Reservations: profiles
P349/P350 only.

- generated **120**: RS 120 (2 profiles × 4 rules × 15 questions)
- prompt-overlap drops **0**
- final **120**: split held_out_v107
- independent verification `verify_v107_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v107.py`, `verify_v107_holdout.py`,
`verify_v107_rs.py` and `verify_v107_common.py` were written
after the plan commit 47f85230 and are committed with this batch
(same as v20–v106 practice); no v107 generation preceded the plan
commit.

## Batch 2 — RS (`rs_tospf`)

Generator: `gen_corpus_v107.py rs_tospf`. Profiles P343–P348.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts allowed
  233 / not_allowed 127
- independent verification `verify_v107_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**
