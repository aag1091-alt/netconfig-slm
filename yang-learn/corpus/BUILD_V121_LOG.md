# Corpus v121 build log — DEPTH tranche 118 (RS, ip-under-FortyGigabitEthernet profiles)

Plan: `yang-learn/CORPUS_V121_PLAN.md` (commit 8233d0ac, committed
BEFORE any v121 generation). Built 2026-12-06 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v120 completed IV/SR/TE depth over the
ip-under-FortyGigabitEthernet subtree; this tranche supplies
the RS profiles deferred there, mirroring v111's
ip-under-TenGigabitEthernet RS tranche with the list type
changed.

Generator: `gen_corpus_v121.py` (adapted from gen_corpus_v111.py;
disclosed adaptations: TenGigabitEthernet → FortyGigabitEthernet
in all 24 rule-leaf paths, profile ids P399–P404 train / P405/P406
holdout continuing the global sequence, part name rs_fip,
finalize base-file set extended with the v111–v120 additions,
v121 ids/groups/origins, blockers text updated with the v114
probe's 63 NO-GO FortyGigabitEthernet classes). Rule predicates,
thresholds and question values are carried from v111 unchanged —
the 24 leaves were re-verified in the v120 `classes()` table
2026-12-06 before generation: all present, ranges identical to
v111 §1, all range kind, must/when-free by the v120 class filter
(35 classes, 35 range / 0 enumeration in the v120 GO supply).

Baseline (counted on disk 2026-12-06, manifest accounting):
train 130,113 / dev 6,607 / holdouts 18,411; coverage 75,125 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v121 (generated FIRST)

Generator: `gen_corpus_v121.py holdout`. Reservations: profiles
P405/P406 only.

- generated **120**: RS 120 (2 profiles × 4 rules × 15 questions)
- prompt-overlap drops **0**
- final **120**: split held_out_v121
- independent verification `verify_v121_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v121.py`, `verify_v121_holdout.py`,
`verify_v121_rs.py` and `verify_v121_common.py` were written
after the plan commit 8233d0ac and are committed with this batch
(same as v20–v120 practice); no v121 generation preceded the plan
commit.

## Batch 2 — RS (`rs_fip`)

Generator: `gen_corpus_v121.py rs_fip`. Profiles P399–P404.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts allowed
  231 / not_allowed 129
- independent verification `verify_v121_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: 0 (RS records carry no yangson arbitration —
  profile rules, `validation: {tool: none}`, the v23–v120 RS
  precedent)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche — IV/SR/TE
  depth over these classes landed in v120; PM breadth exhausted
  at v21; PV NO_RENDERER

## Finalize (2026-12-06)

`gen_corpus_v121.py finalize` assembled the RS part (360) into
`train_v121_additions.jsonl` (**335**) and
`dev_v121_additions.jsonl` (**25**) and wrote
`manifest_v121_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v120 set
+ v121 train/dev additions): **75,125 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,125 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v120**, the usual depth
pattern: every RS rule-target leaf was already evidenced by
v120, so this tranche adds RS depth, not new paths.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v121 (gated in-generator; independently verified by
verify_v121_holdout.py / verify_v121_rs.py, all 0 errors). Git
freeze check: the v121 commits (plan 8233d0ac, batches 1c031176
/ 7095022e and this finalize) touch only v121 files — no
v1–v120 corpus file, generator, or the scoped library was
modified.

Corpus totals after v121: **train 130,113 + 335 = 130,448**;
dev 6,607 + 25 = 6,632; holdouts 18,411 + 120 = 18,531.

MILESTONE: with v121 the ip-under-FortyGigabitEthernet subtree
has full IV/SR/TE/RS depth (35 classes; RS over 24 of 35 range
leaves, mirroring v110/v111's ip-under-TenGigabitEthernet).
Next frontiers: the last deferred protocol-under-FortyGig
subtree (ipv6 under-FortyGig, 11 GO classes), the other
interface list types, cross-family compositions tranche 2+, or
the held B1 library extension. Blockers unchanged (B1,
VRF_DEF_MUST, NO_RENDERER); reserved pools stay holdout-only;
training held, $0 spend.
