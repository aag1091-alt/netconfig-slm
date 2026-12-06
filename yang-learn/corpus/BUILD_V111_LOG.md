# Corpus v111 build log — DEPTH tranche 108 (RS, ip-under-TenGigabitEthernet profiles)

Plan: `yang-learn/CORPUS_V111_PLAN.md` (commit a38d3e67, committed
BEFORE any v111 generation). Built 2026-12-06 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v110 completed IV/SR/TE depth over the
ip-under-TenGigabitEthernet subtree; this tranche supplies the
RS profiles deferred there, mirroring v101's
ip-under-GigabitEthernet RS tranche with the list type changed.

Generator: `gen_corpus_v111.py` (adapted from gen_corpus_v101.py;
disclosed adaptations: GigabitEthernet → TenGigabitEthernet in
all 24 rule-leaf paths, profile ids P359–P364 train / P365/P366
holdout continuing the global sequence, part name rs_tip,
finalize base-file set extended with the v101–v110 additions,
v111 ids/groups/origins, blockers text updated with the v104
probe's 63 NO-GO TenGigabitEthernet classes). Rule predicates,
thresholds and question values are carried from v101 unchanged —
the 24 leaves were re-verified in the v110 `classes()` table
2026-12-06 before generation: all present, ranges identical to
v101 §1, all range kind, must/when-free by the v110 class filter
(35 range classes in the v110 GO supply; 24 used as leaf-disjoint
train rules, the remaining 11 keep v110 IV/SR/TE depth only).

Baseline (counted on disk 2026-12-06, manifest accounting):
train 124,628 / dev 6,218 / holdouts 16,807; coverage 75,118 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v111 (generated FIRST)

Generator: `gen_corpus_v111.py holdout`. Reservations: profiles
P365/P366 only.

- generated **120**: RS 120 (2 profiles × 4 rules × 15 questions)
- prompt-overlap drops **0**
- final **120**: split held_out_v111
- independent verification `verify_v111_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v111.py`, `verify_v111_holdout.py`,
`verify_v111_rs.py` and `verify_v111_common.py` were written
after the plan commit a38d3e67 and are committed with this batch
(same as v20–v110 practice); no v111 generation preceded the plan
commit.

## Batch 2 — RS (`rs_tip`)

Generator: `gen_corpus_v111.py rs_tip`. Profiles P359–P364.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts allowed
  231 / not_allowed 129
- independent verification `verify_v111_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: 0 (RS records carry no yangson arbitration —
  profile rules, `validation: {tool: none}`, the v23–v109 RS
  precedent)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche — IV/SR/TE
  depth over these classes landed in v110; PM breadth exhausted
  at v21; PV NO_RENDERER

## Finalize (2026-12-06)

`gen_corpus_v111.py finalize` assembled the RS part (360) into
`train_v111_additions.jsonl` (**335**) and
`dev_v111_additions.jsonl` (**25**) and wrote
`manifest_v111_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v110 set
+ v111 train/dev additions): **75,118 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,118 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v110**, the usual depth
pattern: every RS rule-target leaf was already evidenced by
v110, so this tranche adds RS depth, not new paths.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v111 (gated in-generator; independently verified by
verify_v111_holdout.py / verify_v111_rs.py, all 0 errors). Git
freeze check: the v111 commits (plan a38d3e67, batches 0e2ae1f2
/ 0176fd66 and this finalize) touch only v111 files — no
v1–v110 corpus file, generator, or the scoped library was
modified. (Interleaved parallel work on the candidate-v98
Tinker run — its commits and log files — touches no corpus
files and was left untouched by this job, per plan §3.)

Corpus totals after v111: **train 124,628 + 335 = 124,963**;
dev 6,218 + 25 = 6,243; holdouts 16,807 + 120 = 16,927.

MILESTONE: with v111 the ip-under-TenGigabitEthernet subtree
has full IV/SR/TE/RS depth (35 classes; RS over 24 of the 35
range leaves, mirroring v101's ip-under-GigabitEthernet). Next
frontiers: the last deferred protocol-under-TenGig subtree
(ipv6 under-TenGig, 11 GO classes), the other interface list
types, cross-family compositions tranche 2+, or the held B1
library extension. Blockers unchanged (B1, VRF_DEF_MUST,
NO_RENDERER); reserved pools stay holdout-only; training held,
$0 spend.
