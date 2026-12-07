# Corpus v137 build log — DEPTH tranche 134 (RS, ospfv3-under-TwoHundredGigE profiles)

Plan: `yang-learn/CORPUS_V137_PLAN.md` (commit f34f7287, committed
BEFORE any v137 generation). Built 2026-12-07 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v136 completed IV/SR/TE depth over the
ospfv3-under-TwoHundredGigE subtree; this tranche supplies
the RS profiles deferred there, mirroring v127's
ospfv3-under-FiftyGigabitEthernet RS tranche with the list type
changed.

Generator: `gen_corpus_v137.py` (adapted from gen_corpus_v127.py;
disclosed adaptations: FiftyGigabitEthernet → TwoHundredGigE
in all 24 rule-leaf paths, profile ids P463–P468 train / P469/P470
holdout continuing the global sequence, part name rs_50ospf →
rs_200ospf, finalize base-file set extended with the v127–v136
additions, v137 ids/groups/origins, blockers text updated with the
v134 probe's 61 NO-GO TwoHundredGigE classes and the v136
multi-area-id-cost note). Rule predicates, thresholds and
question values are carried from v127 unchanged — the 24 leaves
were re-verified in the v136 `classes()` table 2026-12-07 before
generation: all present, ranges identical to v127 §1, all range
kind, must/when-free by the v136 class filter (103 classes, 99
range / 4 enumeration in the v136 GO supply). The adapted
generator was diffed against gen_corpus_v127.py (normalizing the
renamed tokens) before any generation: the only differences are
the intended version/scope changes above.

Baseline (counted on disk 2026-12-07, manifest accounting):
train 139,525 / dev 7,238 / holdouts 21,129; coverage 75,134 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v137 (generated FIRST)

Generator: `gen_corpus_v137.py holdout`. Reservations: profiles
P469/P470 only.

- generated **120**: RS 120 (2 profiles × 4 rules × 15 questions)
- prompt-overlap drops **0**
- final **120**: split held_out_v137
- independent verification `verify_v137_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v137.py`, `verify_v137_holdout.py`,
`verify_v137_rs.py` and `verify_v137_common.py` were written
after the plan commit f34f7287 and are committed with this batch
(same as v20–v136 practice); no v137 generation preceded the plan
commit.

## Batch 2 — RS (`rs_200ospf`)

Generator: `gen_corpus_v137.py rs_200ospf`. Profiles P463–P468.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts allowed
  233 / not_allowed 127
- independent verification `verify_v137_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: 0 (RS records carry no yangson arbitration —
  profile rules, `validation: {tool: none}`, the v23–v135 RS
  precedent)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV/SR/TE depth over these classes landed in v136; PM breadth
  exhausted at v21; PV NO_RENDERER

## Finalize (2026-12-07)

`gen_corpus_v137.py finalize` assembled the RS part (360) into
`train_v137_additions.jsonl` (**335**) and
`dev_v137_additions.jsonl` (**25**) and wrote
`manifest_v137_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v136 set
+ v137 train/dev additions): **75,134 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,134 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v136**, as planned: every RS
rule-target leaf was already evidenced by v136; the tranche is
depth, not breadth.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v137 (gated in-generator; independently verified by
verify_v137_holdout.py / verify_v137_rs.py, all 0 errors). Git
freeze check: the v137 commits (plan f34f7287, batches 51fdbf2d
/ 215ba5ff and this finalize) touch only v137 files — no
v1–v136 corpus file, generator, or the scoped library was
modified.

Corpus totals after v137: **train 139,525 + 335 = 139,860**;
dev 7,238 + 25 = 7,263; holdouts 21,129 + 120 = 21,249.

MILESTONE: with v137 the ospfv3-under-TwoHundredGigE subtree
has full IV/SR/TE/RS depth (RS over 24 of the 99 range leaves;
the remaining 75 range leaves and the enumeration classes keep
IV/SR/TE depth only). Next frontiers: the remaining deferred
protocol-under-TwoHundredGigE subtrees (isis, then ip/ipv6),
the other interface list types, cross-family compositions
tranche 2+, or the held B1 library extension. Blockers
unchanged (B1, VRF_DEF_MUST, NO_RENDERER); reserved pools stay
holdout-only; training held, $0 spend.
