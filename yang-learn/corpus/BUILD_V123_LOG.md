# Corpus v123 build log — DEPTH tranche 120 (RS, ipv6-under-FortyGigabitEthernet profiles)

Plan: `yang-learn/CORPUS_V123_PLAN.md` (commit ff3a6013, committed
BEFORE any v123 generation). Built 2026-12-06 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v122 completed IV/SR/TE depth over the
ipv6-under-FortyGigabitEthernet subtree; this tranche supplies
the RS profiles deferred there, mirroring v113's
ipv6-under-TenGigabitEthernet RS tranche with the list type
changed.

Generator: `gen_corpus_v123.py` (adapted from gen_corpus_v113.py;
disclosed adaptations: TenGigabitEthernet → FortyGigabitEthernet
in all 9 rule-leaf paths, profile ids P407–P412 train / P413/P414
holdout continuing the global sequence, part name rs_fipv6,
finalize base-file set extended with the v113–v122 additions,
v123 ids/groups/origins, blockers text updated with the v114
probe's 63 NO-GO FortyGigabitEthernet classes). Rule predicates,
thresholds and question values are carried from v113 unchanged —
the 9 leaves were re-verified in the v122 `classes()` table
2026-12-06 before generation: exactly 11 classes (9 range / 2
enumeration), all present, ranges identical to v113 §1,
must/when-free by the v122 class filter (9 range leaves used as
RS rules under the v83/v103 small-supply pattern — leaves reused
across profiles with different predicates, never within one
profile; the remaining 2 enumeration classes keep v122 IV/SR/TE
depth only). No generator bring-up fixes were needed; all files
passed py_compile before any generation.

Baseline (counted on disk 2026-12-06, manifest accounting):
train 130,564 / dev 6,685 / holdouts 18,573; coverage 75,132 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v123 (generated FIRST)

Generator: `gen_corpus_v123.py holdout`. Reservations: profiles
P413/P414 only.

- generated **120**: RS 120 (2 profiles × 4 rules × 15 questions)
- prompt-overlap drops **0**
- final **120**: split held_out_v123
- independent verification `verify_v123_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v123.py`, `verify_v123_holdout.py`,
`verify_v123_rs.py` and `verify_v123_common.py` were written
after the plan commit ff3a6013 and are committed with this batch
(same as v20–v122 practice); no v123 generation preceded the plan
commit.

## Batch 2 — RS (`rs_fipv6`)

Generator: `gen_corpus_v123.py rs_fipv6`. Profiles P407–P412.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts allowed
  227 / not_allowed 133
- independent verification `verify_v123_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: 0 (RS records carry no yangson arbitration —
  profile rules, `validation: {tool: none}`, the v23–v122 RS
  precedent)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche — IV/SR/TE
  depth over these classes landed in v122; PM breadth exhausted
  at v21; PV NO_RENDERER

## Finalize (2026-12-06)

`gen_corpus_v123.py finalize` assembled the RS part (360) into
`train_v123_additions.jsonl` (**335**) and
`dev_v123_additions.jsonl` (**25**) and wrote
`manifest_v123_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v122 set
+ v123 train/dev additions): **75,132 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,132 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v122**, as planned: every RS
rule-target leaf was already evidenced by v122; the tranche is
depth, not breadth.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v123 (gated in-generator; independently verified by
verify_v123_holdout.py / verify_v123_rs.py, all 0 errors). Git
freeze check: the v123 commits (plan ff3a6013, batches f5f76aa5
/ 4298003e and this finalize) touch only v123 files — no
v1–v122 corpus file, generator, or the scoped library was
modified.

Corpus totals after v123: **train 130,564 + 335 = 130,899**;
dev 6,685 + 25 = 6,710; holdouts 18,573 + 120 = 18,693.

MILESTONE: with v123 the ipv6-under-FortyGigabitEthernet subtree
has full IV/SR/TE/RS depth (RS over all 9 range leaves; the 2
enumeration classes keep IV/SR/TE depth only), and with it every
protocol subtree deferred in v114 has full depth (ospfv3
v116/v117, isis v118/v119, ip v120/v121, ipv6 v122/v123). Next
frontiers: the other interface list types, cross-family
compositions tranche 2+, or the held B1 library extension.
Blockers unchanged (B1, VRF_DEF_MUST, NO_RENDERER); reserved
pools stay holdout-only; training held, $0 spend.
