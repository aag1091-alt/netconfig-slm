# Corpus v109 build log — DEPTH tranche 106 (RS, isis-under-TenGigabitEthernet profiles)

Plan: `yang-learn/CORPUS_V109_PLAN.md` (commit ba423084, committed
BEFORE any v109 generation). Built 2026-12-06 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v108 completed IV/SR/TE depth over the
isis-under-TenGigabitEthernet subtree; this tranche supplies
the RS profiles deferred there, mirroring v99's
isis-under-GigabitEthernet RS tranche with the list type changed.

Generator: `gen_corpus_v109.py` (adapted from gen_corpus_v99.py;
disclosed adaptations: GigabitEthernet → TenGigabitEthernet in
all 24 rule-leaf paths, profile ids P351–P356 train / P357/P358
holdout continuing the global sequence, part name rs_tisis,
finalize base-file set extended with the v99–v108 additions,
v109 ids/groups/origins, blockers text updated with the v104
probe's 63 NO-GO TenGigabitEthernet classes). Rule predicates,
thresholds and question values are carried from v99 unchanged —
the 24 leaves were re-verified in the v108 `classes()` table
2026-12-06 before generation: all present, ranges identical to
v99 §1, all range kind, must/when-free by the v108 class filter
(24 range classes in the v108 GO supply, which exactly fills the
train shape).

Baseline (counted on disk 2026-12-06, manifest accounting):
train 123,824 / dev 6,133 / holdouts 16,563; coverage 75,118 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v109 (generated FIRST)

Generator: `gen_corpus_v109.py holdout`. Reservations: profiles
P357/P358 only.

- generated **120**: RS 120 (2 profiles × 4 rules × 15 questions)
- prompt-overlap drops **0**
- final **120**: split held_out_v109
- independent verification `verify_v109_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v109.py`, `verify_v109_holdout.py`,
`verify_v109_rs.py` and `verify_v109_common.py` were written
after the plan commit ba423084 and are committed with this batch
(same as v20–v108 practice); no v109 generation preceded the plan
commit.

## Batch 2 — RS (`rs_tisis`)

Generator: `gen_corpus_v109.py rs_tisis`. Profiles P351–P356.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts allowed
  231 / not_allowed 129
- independent verification `verify_v109_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: 0 (RS records carry no yangson arbitration —
  profile rules, `validation: {tool: none}`, the v23–v107 RS
  precedent)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche — IV/SR/TE
  depth over these classes landed in v108; PM breadth exhausted
  at v21; PV NO_RENDERER

## Finalize (2026-12-06)

`gen_corpus_v109.py finalize` assembled the RS part (360) into
`train_v109_additions.jsonl` (**335**) and
`dev_v109_additions.jsonl` (**25**) and wrote
`manifest_v109_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v108 set
+ v109 train/dev additions): **75,118 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,118 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v108**, the usual depth
pattern: every RS rule-target leaf was already evidenced by
v108, so this tranche adds RS depth, not new paths.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v109 (gated in-generator; independently verified by
verify_v109_holdout.py / verify_v109_rs.py, all 0 errors). Git
freeze check: the v109 commits (plan ba423084, batches 20d9076a
/ 026c562e and this finalize) touch only v109 files — no
v1–v108 corpus file, generator, or the scoped library was
modified. (Interleaved parallel work on the candidate-v98
Tinker run — its commits and log files — touches no corpus
files and was left untouched by this job, per plan §3.)

Corpus totals after v109: **train 123,824 + 335 = 124,159**;
dev 6,133 + 25 = 6,158; holdouts 16,563 + 120 = 16,683.

MILESTONE: with v109 the isis-under-TenGigabitEthernet subtree
has full IV/SR/TE/RS depth (42 classes; RS over all 24 range
leaves, mirroring v97/v99's isis-under-GigabitEthernet). Next
frontiers: the remaining deferred protocol-under-TenGig
subtrees (ip, then ipv6 under-TenGig), the other interface list
types, cross-family compositions tranche 2+, or the held B1
library extension. Blockers unchanged (B1, VRF_DEF_MUST,
NO_RENDERER); reserved pools stay holdout-only; training held,
$0 spend.
