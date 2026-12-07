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

## Drops summary (whole build)

- yangson drops: 0 (RS records carry no yangson arbitration —
  profile rules, `validation: {tool: none}`, the v23–v125 RS
  precedent)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche — IV/SR/TE
  depth over these classes landed in v126; PM breadth exhausted
  at v21; PV NO_RENDERER

## Finalize (2026-12-07)

`gen_corpus_v127.py finalize` assembled the RS part (360) into
`train_v127_additions.jsonl` (**335**) and
`dev_v127_additions.jsonl` (**25**) and wrote
`manifest_v127_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v126 set
+ v127 train/dev additions): **75,134 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,134 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v126**, the usual depth
pattern: every RS rule-target leaf was already evidenced by
v126, so this tranche adds RS depth, not new paths.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v127 (gated in-generator; independently verified by
verify_v127_holdout.py / verify_v127_rs.py, all 0 errors). Git
freeze check: the v127 commits (plan 6ade7dfa, batches bd2c1a7d
/ fc847033 and this finalize) touch only v127 files — no
v1–v126 corpus file, generator, or the scoped library was
modified.

Corpus totals after v127: **train 134,048 + 335 = 134,383**;
dev 6,841 + 25 = 6,866; holdouts 19,525 + 120 = 19,645.

MILESTONE: with v127 the ospfv3-under-FiftyGigabitEthernet subtree
has full IV/SR/TE/RS depth (103 classes; RS over 24 of the 99
range leaves, mirroring v116/v117's ospfv3-under-FortyGigabitEthernet).
Next frontiers: the remaining deferred protocol-under-FiftyGig
subtrees (isis first, then ip/ipv6 under-FiftyGig), the other
interface list types, cross-family compositions tranche 2+, or
the held B1 library extension. Blockers unchanged (B1,
VRF_DEF_MUST, NO_RENDERER); reserved pools stay holdout-only;
training held, $0 spend.
