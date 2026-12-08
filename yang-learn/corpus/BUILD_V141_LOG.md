# Corpus v141 build log — DEPTH tranche 138 (RS, ip-under-TwoHundredGigE profiles)

Plan: `yang-learn/CORPUS_V141_PLAN.md` (commit 8159aa65, committed
BEFORE any v141 generation). Built 2026-12-07 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v140 completed IV/SR/TE depth over the
ip-under-TwoHundredGigE subtree; this tranche supplies
the RS profiles deferred there, mirroring v131's
ip-under-FiftyGigabitEthernet RS tranche with the list type
changed.

Generator: `gen_corpus_v141.py` (adapted from gen_corpus_v131.py;
disclosed adaptations in CORPUS_V141_PLAN.md: list type
FiftyGigabitEthernet → TwoHundredGigE in all 24 rule-leaf
paths, profile ids P439–P444 → P479–P484 train / P445/P446 →
P485/P486 holdout continuing the global sequence, part name
rs_50ip → rs_200ip, id prefixes rs131/hrs131 → rs141/hrs141
(v131's group prefixes had retained the v121 rs121/hrs121
strings; v141 uses the correct rs141/hrs141, the v139
pattern), finalize base-file set extended with the v131–v140
additions, blocker text updated to the v134 probe's 61 NO-GO
TwoHundredGigE classes). The adapted generator was diffed
against gen_corpus_v131.py (normalizing the renamed tokens)
before any generation: the only differences are the intended
version/list-type/profile/count changes above. Rule predicates,
thresholds and question values are carried from v131 unchanged —
the 24 leaves were re-verified in the v140 `classes()` table
2026-12-07 before generation: all present, ranges identical to
v131 §1, all range kind, must/when-free by the v140 class filter
(35 classes, 35 range / 0 enumeration in the v140 GO supply).

Baseline (counted on disk 2026-12-07, manifest accounting):
train 141,087 / dev 7,398 / holdouts 21,623; coverage 75,134 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v141 (generated FIRST)

Generator: `gen_corpus_v141.py holdout`. Reservations: profiles
P485/P486 only.

- generated **120**: RS 120 (2 profiles × 4 rules × 15 questions)
- prompt-overlap drops **0**
- final **120**: split held_out_v141
- independent verification `verify_v141_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v141.py`, `verify_v141_holdout.py`,
`verify_v141_rs.py` and `verify_v141_common.py` were written
after the plan commit 8159aa65 and are committed with this batch
(same as v20–v140 practice); no v141 generation preceded the plan
commit.

## Batch 2 — RS (`rs_200ip`)

Generator: `gen_corpus_v141.py rs_200ip`. Profiles P479–P484.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts allowed
  231 / not_allowed 129
- independent verification `verify_v141_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: 0 (RS records carry no yangson arbitration —
  profile rules, `validation: {tool: none}`, the v23–v140 RS
  precedent)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche — IV/SR/TE
  depth over these classes landed in v140; PM breadth exhausted
  at v21; PV NO_RENDERER

## Finalize (2026-12-07)

`gen_corpus_v141.py finalize` assembled the RS part (360) into
`train_v141_additions.jsonl` (**335**) and
`dev_v141_additions.jsonl` (**25**) and wrote
`manifest_v141_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v140 set
+ v141 train/dev additions): **75,134 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,134 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v140**, the usual depth
pattern: every RS rule-target leaf was already evidenced by
v140, so this tranche adds RS depth, not new paths.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v141 (gated in-generator; independently verified by
verify_v141_holdout.py / verify_v141_rs.py, all 0 errors). Git
freeze check: the v141 commits (plan 8159aa65, batches bb896f4b
/ a26c4893 and this finalize) touch only v141 files — no
v1–v140 corpus file, generator, or the scoped library was
modified.

Corpus totals after v141: **train 141,087 + 335 = 141,422**;
dev 7,398 + 25 = 7,423; holdouts 21,623 + 120 = 21,743.

MILESTONE: with v141 the ip-under-TwoHundredGigE subtree has
full IV/SR/TE/RS depth (35 classes; RS over 24 of 35 range
leaves, mirroring v130/v131's ip-under-FiftyGigabitEthernet).
Next frontiers: the last deferred protocol-under-TwoHundredGigE
subtree (ipv6 under TwoHundredGigE, 12 GO classes), the other
interface list types, cross-family compositions tranche 2+, or
the held B1 library extension. Blockers unchanged (B1,
VRF_DEF_MUST, NO_RENDERER); reserved pools stay holdout-only;
training held, $0 spend.
