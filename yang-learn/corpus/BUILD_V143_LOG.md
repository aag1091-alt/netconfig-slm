# Corpus v143 build log — DEPTH tranche 140 (RS, ipv6-under-TwoHundredGigE profiles)

Plan: `yang-learn/CORPUS_V143_PLAN.md` (commit 4acb35e8, committed
BEFORE any v143 generation). Built 2026-12-07 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v142 completed IV/SR/TE depth over the
ipv6-under-TwoHundredGigE subtree; this tranche supplies
the RS profiles deferred there, mirroring v133's
ipv6-under-FiftyGigabitEthernet RS tranche with the list type
changed.

Generator: `gen_corpus_v143.py` (adapted from gen_corpus_v133.py;
disclosed adaptations in CORPUS_V143_PLAN.md: list type
FiftyGigabitEthernet → TwoHundredGigE in all 10 rule-leaf
paths, profile ids P447–P452 → P487–P492 train / P453/P454 →
P493/P494 holdout continuing the global sequence, part name
rs_50ipv6 → rs_200ipv6, id prefixes rs133/hrs133 → rs143/hrs143,
finalize base-file set extended with the v133–v142
additions, blocker text updated to the v134 probe's 61 NO-GO
TwoHundredGigE classes, RS method/validation lists extended
through v141, tranche 130 → 140, and the instance-incorporation
note reworded: ospf/process/instance is present in both the
v133 and v142 supplies, so its v133 rules are carried unchanged
rather than re-targeted). The adapted generator was diffed
against gen_corpus_v133.py (normalizing the renamed tokens)
before any generation: the only differences are the intended
version/list-type/profile/count changes above. Rule predicates,
thresholds and question values are carried from v133 unchanged —
the 10 leaves were re-verified in the v142 `classes()` table
2026-12-07 before generation: all present, ranges identical to
v133 §1, all range kind, must/when-free by the v142 class filter
(12 classes, 10 range / 2 enumeration in the v142 GO supply).

Baseline (counted on disk 2026-12-07, manifest accounting):
train 141,556 / dev 7,475 / holdouts 21,789; coverage 75,134 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v143 (generated FIRST)

Generator: `gen_corpus_v143.py holdout`. Reservations: profiles
P493/P494 only.

- generated **120**: RS 120 (2 profiles × 4 rules × 15 questions)
- prompt-overlap drops **0**
- final **120**: split held_out_v143
- independent verification `verify_v143_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v143.py`, `verify_v143_holdout.py`,
`verify_v143_rs.py` and `verify_v143_common.py` were written
after the plan commit 4acb35e8 and are committed with this batch
(same as v20–v142 practice); no v143 generation preceded the plan
commit.

## Batch 2 — RS (`rs_200ipv6`)

Generator: `gen_corpus_v143.py rs_200ipv6`. Profiles P487–P492.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts allowed
  228 / not_allowed 132
- independent verification `verify_v143_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: 0 (RS records carry no yangson arbitration —
  profile rules, `validation: {tool: none}`, the v23–v142 RS
  precedent)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche — IV/SR/TE
  depth over these classes landed in v142; PM breadth exhausted
  at v21; PV NO_RENDERER

## Finalize (2026-12-07)

`gen_corpus_v143.py finalize` assembled the RS part (360) into
`train_v143_additions.jsonl` (**335**) and
`dev_v143_additions.jsonl` (**25**) and wrote
`manifest_v143_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v142 set
+ v143 train/dev additions): **75,134 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,134 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v142**, the usual depth
pattern: every RS rule-target leaf was already evidenced by
v142, so this tranche adds RS depth, not new paths.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v143 (gated in-generator; independently verified by
verify_v143_holdout.py / verify_v143_rs.py, all 0 errors). Git
freeze check: the v143 commits (plan 4acb35e8, batches 4d4bcea0
/ b68371f9 and this finalize) touch only v143 files — no
v1–v142 corpus file, generator, or the scoped library was
modified.

Corpus totals after v143: **train 141,556 + 335 = 141,891**;
dev 7,475 + 25 = 7,500; holdouts 21,789 + 120 = 21,909.

MILESTONE: with v143 the ipv6-under-TwoHundredGigE subtree has
full IV/SR/TE/RS depth (12 classes; RS over all 10 range
leaves), and with it every protocol subtree deferred in v134
(ospfv3 v136/v137, isis v138/v139, ip v140/v141, ipv6
v142/v143) is complete — the TwoHundredGigE interface-type map
is at full depth. Next frontiers: the other interface list
types, cross-family compositions tranche 2+, or the held B1
library extension. Blockers unchanged (B1, VRF_DEF_MUST,
NO_RENDERER); reserved pools stay holdout-only; training held,
$0 spend.
