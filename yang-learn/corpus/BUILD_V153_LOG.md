# Corpus v153 build log — DEPTH tranche 150 (RS, ipv6-under-FourHundredGigE profiles)

Plan: `yang-learn/CORPUS_V153_PLAN.md` (commit 2825367b, committed
BEFORE any v153 generation). Built 2026-12-08 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v152 completed IV/SR/TE depth over the
ipv6-under-FourHundredGigE subtree; this tranche supplies
the RS profiles deferred there, mirroring v143's
ipv6-under-TwoHundredGigE RS tranche with the list type
changed.

Generator: `gen_corpus_v153.py` (adapted from gen_corpus_v143.py;
disclosed adaptations in CORPUS_V153_PLAN.md: list type
TwoHundredGigE → FourHundredGigE in all 10 rule-leaf
paths, profile ids P487–P492 → P527–P532 train / P493/P494 →
P533/P534 holdout continuing the global sequence, part name
rs_200ipv6 → rs_400ipv6, id prefixes rs143/hrs143 → rs153/hrs153,
finalize base-file set extended with the v143–v152
additions, blocker text updated to the v144 probe's 61 NO-GO
FourHundredGigE classes, RS method/validation lists extended
through v151, tranche 140 → 150, and the instance-incorporation
note reworded: ospf/process/instance is present in the v133,
v143 and v152 supplies, so its v133/v143 rules are carried unchanged
rather than re-targeted). The adapted generator was diffed
against gen_corpus_v143.py (normalizing the renamed tokens)
before any generation: the only differences are the intended
version/list-type/profile/count changes above. Rule predicates,
thresholds and question values are carried from v143 unchanged —
the 10 leaves were re-verified in the v152 `classes()` table
2026-12-08 before generation: all present, ranges identical to
v143 §1, all range kind, must/when-free by the v152 class filter
(12 classes, 10 range / 2 enumeration in the v152 GO supply).

Baseline (counted on disk 2026-12-08, manifest accounting):
train 147,031 / dev 7,874 / holdouts 23,393; coverage 75,134 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v153 (generated FIRST)

Generator: `gen_corpus_v153.py holdout`. Reservations: profiles
P533/P534 only.

- generated **120**: RS 120 (2 profiles × 4 rules × 15 questions)
- prompt-overlap drops **0**
- final **120**: split held_out_v153
- independent verification `verify_v153_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v153.py`, `verify_v153_holdout.py`,
`verify_v153_rs.py` and `verify_v153_common.py` were written
after the plan commit 2825367b and are committed with this batch
(same as v20–v152 practice); no v153 generation preceded the plan
commit.

## Batch 2 — RS (`rs_400ipv6`)

Generator: `gen_corpus_v153.py rs_400ipv6`. Profiles P527–P532.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts allowed
  228 / not_allowed 132
- independent verification `verify_v153_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**
