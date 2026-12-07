# Corpus v127 build log — DEPTH tranche 124 (RS, ospfv3-under-FiftyGigabitEthernet profiles)

Plan: `yang-learn/CORPUS_V127_PLAN.md` (commit 6ade7dfa, committed
BEFORE any v127 generation). Built 2026-12-07 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v126 completed IV/SR/TE depth over the
ospfv3-under-FiftyGigabitEthernet subtree; this tranche supplies
the RS profiles deferred there, mirroring v117's
ospfv3-under-FortyGigabitEthernet RS tranche with the list type
changed.

Generator: `gen_corpus_v127.py` (adapted from gen_corpus_v117.py;
disclosed adaptations: FortyGigabitEthernet → FiftyGigabitEthernet
in all 24 rule-leaf paths, profile ids P423–P428 train / P429/P430
holdout continuing the global sequence, part name rs_fospf →
rs_50ospf, finalize base-file set extended with the v117–v126
additions, v127 ids/groups/origins, blockers text updated with the
v124 probe's 62 NO-GO FiftyGigabitEthernet classes and the v126
multi-area-id-cost note). Rule predicates, thresholds and
question values are carried from v117 unchanged — the 24 leaves
were re-verified in the v126 `classes()` table 2026-12-07 before
generation: all present, ranges identical to v117 §1, all range
kind, must/when-free by the v126 class filter (103 classes, 99
range / 4 enumeration in the v126 GO supply).

Baseline (counted on disk 2026-12-07, manifest accounting):
train 134,048 / dev 6,841 / holdouts 19,525; coverage 75,134 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v127 (generated FIRST)

Generator: `gen_corpus_v127.py holdout`. Reservations: profiles
P429/P430 only.

- generated **120**: RS 120 (2 profiles × 4 rules × 15 questions)
- prompt-overlap drops **0**
- final **120**: split held_out_v127
- independent verification `verify_v127_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v127.py`, `verify_v127_holdout.py`,
`verify_v127_rs.py` and `verify_v127_common.py` were written
after the plan commit 6ade7dfa and are committed with this batch
(same as v20–v126 practice); no v127 generation preceded the plan
commit.

## Batch 2 — RS (`rs_50ospf`)

Generator: `gen_corpus_v127.py rs_50ospf`. Profiles P423–P428.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts allowed
  233 / not_allowed 127
- independent verification `verify_v127_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**
