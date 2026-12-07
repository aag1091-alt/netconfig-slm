# Corpus v117 build log — DEPTH tranche 114 (RS, ospfv3-under-FortyGigabitEthernet profiles)

Plan: `yang-learn/CORPUS_V117_PLAN.md` (commit 9e1f158c, committed
BEFORE any v117 generation). Built 2026-12-06 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v116 completed IV/SR/TE depth over the
ospfv3-under-FortyGigabitEthernet subtree; this tranche supplies
the RS profiles deferred there, mirroring v107's
ospfv3-under-TenGigabitEthernet RS tranche with the list type
changed.

Generator: `gen_corpus_v117.py` (adapted from gen_corpus_v107.py;
disclosed adaptations: TenGigabitEthernet → FortyGigabitEthernet
in all 24 rule-leaf paths, profile ids P383–P388 train / P389/P390
holdout continuing the global sequence, part name rs_fospf,
finalize base-file set extended with the v107–v116 additions,
v117 ids/groups/origins, blockers text updated with the v114
probe's 63 NO-GO FortyGigabitEthernet classes and the v116
multi-area-id-cost note). Rule predicates, thresholds and
question values are carried from v107 unchanged — the 24 leaves
were re-verified in the v116 `classes()` table 2026-12-06 before
generation: all present, ranges identical to v107 §1, all range
kind, must/when-free by the v116 class filter (103 classes, 99
range / 4 enumeration in the v116 GO supply).

Baseline (counted on disk 2026-12-06, manifest accounting):
train 128,546 / dev 6,452 / holdouts 17,917; coverage 75,125 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v117 (generated FIRST)

Generator: `gen_corpus_v117.py holdout`. Reservations: profiles
P389/P390 only.

- generated **120**: RS 120 (2 profiles × 4 rules × 15 questions)
- prompt-overlap drops **0**
- final **120**: split held_out_v117
- independent verification `verify_v117_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v117.py`, `verify_v117_holdout.py`,
`verify_v117_rs.py` and `verify_v117_common.py` were written
after the plan commit 9e1f158c and are committed with this batch
(same as v20–v116 practice); no v117 generation preceded the plan
commit.

## Batch 2 — RS (`rs_fospf`)

Generator: `gen_corpus_v117.py rs_fospf`. Profiles P383–P388.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts allowed
  233 / not_allowed 127
- independent verification `verify_v117_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: 0 (RS records carry no yangson arbitration —
  profile rules, `validation: {tool: none}`, the v23–v115 RS
  precedent)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche — IV/SR/TE
  depth over these classes landed in v116; PM breadth exhausted
  at v21; PV NO_RENDERER

## Finalize (2026-12-06)

`gen_corpus_v117.py finalize` assembled the RS part (360) into
`train_v117_additions.jsonl` (**335**) and
`dev_v117_additions.jsonl` (**25**) and wrote
`manifest_v117_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v116 set
+ v117 train/dev additions): **75,125 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,125 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v116**, the usual depth
pattern: every RS rule-target leaf was already evidenced by
v116, so this tranche adds RS depth, not new paths.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v117 (gated in-generator; independently verified by
verify_v117_holdout.py / verify_v117_rs.py, all 0 errors). Git
freeze check: the v117 commits (plan 9e1f158c, batches fd1e431c
/ 730ecca9 and this finalize) touch only v117 files — no
v1–v116 corpus file, generator, or the scoped library was
modified.

Corpus totals after v117: **train 128,546 + 335 = 128,881**;
dev 6,452 + 25 = 6,477; holdouts 17,917 + 120 = 18,037.

MILESTONE: with v117 the ospfv3-under-FortyGigabitEthernet subtree
has full IV/SR/TE/RS depth (103 classes; RS over 24 of the 99
range leaves, mirroring v106/v107's ospfv3-under-TenGigabitEthernet).
Next frontiers: the remaining deferred protocol-under-FortyGig
subtrees (isis, then ip/ipv6 under-FortyGig), the other interface
list types, cross-family compositions tranche 2+, or the held
B1 library extension. Blockers unchanged (B1, VRF_DEF_MUST,
NO_RENDERER); reserved pools stay holdout-only; training held,
$0 spend.
