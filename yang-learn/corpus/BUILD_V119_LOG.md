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

## Batch 2 — RS (`rs_fisis`)

Generator: `gen_corpus_v119.py rs_fisis`. Profiles P391–P396.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts allowed
  231 / not_allowed 129
- independent verification `verify_v119_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: 0 (RS records carry no yangson arbitration —
  profile rules, `validation: {tool: none}`, the v23–v117 RS
  precedent)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche — IV/SR/TE
  depth over these classes landed in v118; PM breadth exhausted
  at v21; PV NO_RENDERER

## Finalize (2026-12-06)

`gen_corpus_v119.py finalize` assembled the RS part (360) into
`train_v119_additions.jsonl` (**335**) and
`dev_v119_additions.jsonl` (**25**) and wrote
`manifest_v119_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v118 set
+ v119 train/dev additions): **75,125 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,125 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v118**, the usual depth
pattern: every RS rule-target leaf was already evidenced by
v118, so this tranche adds RS depth, not new paths.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v119 (gated in-generator; independently verified by
verify_v119_holdout.py / verify_v119_rs.py, all 0 errors). Git
freeze check: the v119 commits (plan 6f6d2b0a, batches 902eba1b
/ 2039761c and this finalize) touch only v119 files — no
v1–v118 corpus file, generator, or the scoped library was
modified.

Corpus totals after v119: **train 129,302 + 335 = 129,637**;
dev 6,529 + 25 = 6,554; holdouts 18,167 + 120 = 18,287.

MILESTONE: with v119 the isis-under-FortyGigabitEthernet subtree
has full IV/SR/TE/RS depth (42 classes; RS over all 24 range
leaves, mirroring v108/v109's isis-under-TenGigabitEthernet).
Next frontiers: the remaining deferred protocol-under-FortyGig
subtrees (ip, then ipv6 under-FortyGig), the other interface
list types, cross-family compositions tranche 2+, or the held
B1 library extension. Blockers unchanged (B1, VRF_DEF_MUST,
NO_RENDERER); reserved pools stay holdout-only; training held,
$0 spend.
