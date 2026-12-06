# Corpus v113 build log — DEPTH tranche 110 (RS, ipv6-under-TenGigabitEthernet profiles)

Plan: `yang-learn/CORPUS_V113_PLAN.md` (commit 9b917c3a, committed
BEFORE any v113 generation). Built 2026-12-06 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v112 completed IV/SR/TE depth over the
ipv6-under-TenGigabitEthernet subtree; this tranche supplies the
RS profiles deferred there, mirroring v103's
ipv6-under-GigabitEthernet RS tranche with the list type changed.

Generator: `gen_corpus_v113.py` (adapted from gen_corpus_v103.py;
disclosed adaptations: GigabitEthernet → TenGigabitEthernet in
all 9 rule-leaf paths, profile ids P367–P372 train / P373/P374
holdout continuing the global sequence, part name rs_tipv6,
finalize base-file set extended with the v103–v112 additions,
v113 ids/groups/origins, blockers text updated with the v104
probe's 63 NO-GO TenGigabitEthernet classes). Rule predicates,
thresholds and question values are carried from v103 unchanged —
the 9 leaves were re-verified in the v112 `classes()` table
2026-12-06 before generation: exactly 11 classes (9 range / 2
enumeration), all present, ranges identical to v103 §1,
must/when-free by the v112 class filter (9 range leaves used as
RS rules under the v83/v103 small-supply pattern — leaves reused
across profiles with different predicates, never within one
profile; the remaining 2 enumeration classes keep v112 IV/SR/TE
depth only). One generator bring-up fix disclosed: a string-quote
typo introduced in the finalize addendum during adaptation was
caught by py_compile before any generation and corrected; no
labels changed.

Baseline (counted on disk 2026-12-06, manifest accounting):
train 125,079 / dev 6,296 / holdouts 16,969; coverage 75,125 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v113 (generated FIRST)

Generator: `gen_corpus_v113.py holdout`. Reservations: profiles
P373/P374 only.

- generated **120**: RS 120 (2 profiles × 4 rules × 15 questions)
- prompt-overlap drops **0**
- final **120**: split held_out_v113
- independent verification `verify_v113_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v113.py`, `verify_v113_holdout.py`,
`verify_v113_rs.py` and `verify_v113_common.py` were written
after the plan commit 9b917c3a and are committed with this batch
(same as v20–v112 practice); no v113 generation preceded the plan
commit.

## Batch 2 — RS (`rs_tipv6`)

Generator: `gen_corpus_v113.py rs_tipv6`. Profiles P367–P372.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts allowed
  227 / not_allowed 133
- independent verification `verify_v113_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: 0 (RS records carry no yangson arbitration —
  profile rules, `validation: {tool: none}`, the v23–v111 RS
  precedent)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche — IV/SR/TE
  depth over these classes landed in v112; PM breadth exhausted
  at v21; PV NO_RENDERER
