# Corpus v129 build log — DEPTH tranche 126 (RS, isis-under-FiftyGigabitEthernet profiles)

Plan: `yang-learn/CORPUS_V129_PLAN.md` (commit 370ec01c, committed
BEFORE any v129 generation). Built 2026-12-07 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v128 completed isis-under-FiftyGigabitEthernet
IV/SR/TE depth; this tranche supplies the RS profiles deferred
there, mirroring v119's isis-under-FortyGigabitEthernet RS tranche
with the list type changed.

Generator: `gen_corpus_v129.py` (adapted from gen_corpus_v119.py;
disclosed adaptations in CORPUS_V129_PLAN.md: list type
FortyGigabitEthernet → FiftyGigabitEthernet in all paths, profile
ids P391–P398 → P431–P438, part name rs_fisis → rs_50isis, id
prefixes rs119/hrs119 → rs129/hrs129, finalize base-file set
extended with the v119–v128 additions, NO-GO blocker reference
updated to the v124 probe's 62 FiftyGigabitEthernet classes).
The adapted generator was diffed against gen_corpus_v119.py
(normalizing the renamed tokens) before any generation: the only
differences are the intended version/list-type/profile/count
changes above. The v128 class derivation was re-run
pre-generation as a confirmation count on 2026-12-07: exactly 42
classes (24 range / 18 enumeration), and all 24 chosen RS paths
present with ranges identical to the v119 values after list-type
normalization, must/when-free by the v128 class filter.

Baseline (counted on disk 2026-12-07, manifest accounting):
train 134,803 / dev 6,919 / holdouts 19,775; coverage 75,134 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v129 (generated FIRST)

Generator: `gen_corpus_v129.py holdout`. Reservations: profiles
P437/P438 only.

- generated **120 final**: RS 120 (split held_out_v129)
- prompt-overlap drops: **0**
- independent verification `verify_v129_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v129.py`, `verify_v129_holdout.py`,
`verify_v129_rs.py` and `verify_v129_common.py` were written
after the plan commit 370ec01c and are committed with this batch
(same as v20–v128 practice); no v129 generation preceded the plan
commit.

## Batch 2 — RS (`rs_50isis`)

Generator: `gen_corpus_v129.py rs_50isis`. Profiles P431–P436
over the 24 v128 range classes.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts allowed
  231 / not_allowed 129
- independent verification `verify_v129_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**
