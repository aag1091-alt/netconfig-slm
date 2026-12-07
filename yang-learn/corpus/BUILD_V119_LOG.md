# Corpus v119 build log — DEPTH tranche 116 (RS, isis-under-FortyGigabitEthernet profiles)

Plan: `yang-learn/CORPUS_V119_PLAN.md` (commit 6f6d2b0a, committed
BEFORE any v119 generation). Built 2026-12-06 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v118 completed IV/SR/TE depth over the
isis-under-FortyGigabitEthernet subtree; this tranche supplies
the RS profiles deferred there, mirroring v109's
isis-under-TenGigabitEthernet RS tranche with the list type
changed.

Generator: `gen_corpus_v119.py` (adapted from gen_corpus_v109.py;
disclosed adaptations: TenGigabitEthernet → FortyGigabitEthernet
in all 24 rule-leaf paths, profile ids P391–P396 train / P397/P398
holdout continuing the global sequence, part name rs_fisis,
finalize base-file set extended with the v109–v118 additions,
v119 ids/groups/origins, blockers text updated with the v114
probe's 63 NO-GO FortyGigabitEthernet classes and the v118
authentication-lan note). Rule predicates, thresholds and
question values are carried from v109 unchanged — the 24 leaves
were re-verified in the v118 `classes()` table 2026-12-06 before
generation: all present, ranges identical to v109 §1, all range
kind, must/when-free by the v118 class filter (42 classes, 24
range / 18 enumeration in the v118 GO supply).

Baseline (counted on disk 2026-12-06, manifest accounting):
train 129,302 / dev 6,529 / holdouts 18,167; coverage 75,125 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v119 (generated FIRST)

Generator: `gen_corpus_v119.py holdout`. Reservations: profiles
P397/P398 only.

- generated **120**: RS 120 (2 profiles × 4 rules × 15 questions)
- prompt-overlap drops **0**
- final **120**: split held_out_v119
- independent verification `verify_v119_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v119.py`, `verify_v119_holdout.py`,
`verify_v119_rs.py` and `verify_v119_common.py` were written
after the plan commit 6f6d2b0a and are committed with this batch
(same as v20–v118 practice); no v119 generation preceded the plan
commit.
