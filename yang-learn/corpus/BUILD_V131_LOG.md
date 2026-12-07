# Corpus v131 build log — DEPTH tranche 128 (RS, ip-under-FiftyGigabitEthernet profiles)

Plan: `yang-learn/CORPUS_V131_PLAN.md` (commit 1433597d, committed
BEFORE any v131 generation). Built 2026-12-07 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v130 completed IV/SR/TE depth over the
ip-under-FiftyGigabitEthernet subtree; this tranche supplies
the RS profiles deferred there, mirroring v121's
ip-under-FortyGigabitEthernet RS tranche with the list type
changed.

Generator: `gen_corpus_v131.py` (adapted from gen_corpus_v121.py;
disclosed adaptations in CORPUS_V131_PLAN.md: list type
FortyGigabitEthernet → FiftyGigabitEthernet in all 24 rule-leaf
paths, profile ids P399–P404 → P439–P444 train / P405/P406 →
P445/P446 holdout continuing the global sequence, part name
rs_fip → rs_50ip, id prefixes rs121/hrs121 → rs131/hrs131,
finalize base-file set extended with the v121–v130 additions,
blocker text updated to the v124 probe's 62 NO-GO
FiftyGigabitEthernet classes). The adapted generator was diffed
against gen_corpus_v121.py (normalizing the renamed tokens)
before any generation: the only differences are the intended
version/list-type/profile/count changes above. Rule predicates,
thresholds and question values are carried from v121 unchanged —
the 24 leaves were re-verified in the v130 `classes()` table
2026-12-07 before generation: all present, ranges identical to
v121 §1, all range kind, must/when-free by the v130 class filter
(35 classes, 35 range / 0 enumeration in the v130 GO supply).

Baseline (counted on disk 2026-12-07, manifest accounting):
train 135,607 / dev 7,004 / holdouts 20,019; coverage 75,134 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v131 (generated FIRST)

Generator: `gen_corpus_v131.py holdout`. Reservations: profiles
P445/P446 only.

- generated **120**: RS 120 (2 profiles × 4 rules × 15 questions)
- prompt-overlap drops **0**
- final **120**: split held_out_v131
- independent verification `verify_v131_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v131.py`, `verify_v131_holdout.py`,
`verify_v131_rs.py` and `verify_v131_common.py` were written
after the plan commit 1433597d and are committed with this batch
(same as v20–v130 practice); no v131 generation preceded the plan
commit.

## Batch 2 — RS (`rs_50ip`)

Generator: `gen_corpus_v131.py rs_50ip`. Profiles P439–P444.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts allowed
  231 / not_allowed 129
- independent verification `verify_v131_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: 0 (RS records carry no yangson arbitration —
  profile rules, `validation: {tool: none}`, the v23–v130 RS
  precedent)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche — IV/SR/TE
  depth over these classes landed in v130; PM breadth exhausted
  at v21; PV NO_RENDERER

## Finalize (2026-12-07)

`gen_corpus_v131.py finalize` assembled the RS part (360) into
`train_v131_additions.jsonl` (**335**) and
`dev_v131_additions.jsonl` (**25**) and wrote
`manifest_v131_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v130 set
+ v131 train/dev additions): **75,134 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,134 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v130**, the usual depth
pattern: every RS rule-target leaf was already evidenced by
v130, so this tranche adds RS depth, not new paths.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v131 (gated in-generator; independently verified by
verify_v131_holdout.py / verify_v131_rs.py, all 0 errors). Git
freeze check: the v131 commits (plan 1433597d, batches beaa8de8
/ dd5866a8 and this finalize) touch only v131 files — no
v1–v130 corpus file, generator, or the scoped library was
modified.

Corpus totals after v131: **train 135,607 + 335 = 135,942**;
dev 7,004 + 25 = 7,029; holdouts 20,019 + 120 = 20,139.

MILESTONE: with v131 the ip-under-FiftyGigabitEthernet subtree
has full IV/SR/TE/RS depth (35 classes; RS over 24 of 35 range
leaves, mirroring v120/v121's ip-under-FortyGigabitEthernet).
Next frontiers: the last deferred protocol-under-FiftyGig
subtree (ipv6 under-FiftyGig, 12 GO classes), the other
interface list types, cross-family compositions tranche 2+, or
the held B1 library extension. Blockers unchanged (B1,
VRF_DEF_MUST, NO_RENDERER); reserved pools stay holdout-only;
training held, $0 spend.
