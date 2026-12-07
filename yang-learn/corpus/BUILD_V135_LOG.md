# Corpus v135 build log — DEPTH tranche 132 (RS, /native/interface/TwoHundredGigE interface-native profiles)

Plan: `yang-learn/CORPUS_V135_PLAN.md` (commit 3f6fa9e6, committed
BEFORE any v135 generation). Built 2026-12-07 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v134 completed IV/SR/TE depth over the
TwoHundredGigE interface-native subtrees; this tranche supplies
the RS profiles deferred there, mirroring v125's
FiftyGigabitEthernet RS tranche with the list type changed.

Generator: `gen_corpus_v135.py` (adapted from gen_corpus_v125.py;
disclosed adaptations: FiftyGigabitEthernet → TwoHundredGigE in
all rule-leaf paths, profile ids P455–P460 train / P461/P462
holdout continuing the global sequence, part name rs_200g,
finalize base-file set extended with the v125–v134 additions,
v135 ids/groups/origins, blockers text updated with the v134
probe's 61 NO-GO TwoHundredGigE classes, and the ONE disclosed
leaf substitution: the v125 rule leaf `cts/manual/policy/static/
sgt` does not exist under TwoHundredGigE (the whole cts subtree
is absent, v134 plan §1), so P456 rule (1) is re-targeted to
`mpls/traffic-eng/administrative-weight` (uint32 0..4294967295)
keeping the v125 cap-32768 predicate and question values, all
inside the leaf's range). Rule predicates, thresholds and
question values are otherwise carried from v125 unchanged — the
24 rule leaves were re-verified in the v134 `classes()` table
2026-12-07 before generation: exactly 111 classes (84 range /
27 enumeration), all 24 chosen paths present, ranges as in the
plan §1, must/when-free by the v134 class filter. The adapted
generator was diffed against gen_corpus_v125.py (normalizing the
renamed tokens) before any generation: the only differences are
the intended version/scope changes above and the disclosed
substitution. No generator bring-up fixes were needed; all files
passed py_compile before any generation.

Baseline (counted on disk 2026-12-07, manifest accounting):
train 137,836 / dev 7,160 / holdouts 20,677; coverage 75,134 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v135 (generated FIRST)

Generator: `gen_corpus_v135.py holdout`. Reservations: profiles
P461/P462 only.

- generated **120**: RS 120 (2 profiles × 4 rules × 15 questions)
- prompt-overlap drops **0**
- final **120**: split held_out_v135
- independent verification `verify_v135_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v135.py`, `verify_v135_holdout.py`,
`verify_v135_rs.py` and `verify_v135_common.py` were written
after the plan commit 3f6fa9e6 and are committed with this batch
(same as v20–v134 practice); no v135 generation preceded the plan
commit.

## Batch 2 — RS (`rs_200g`)

Generator: `gen_corpus_v135.py rs_200g`. Profiles P455–P460.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts allowed
  231 / not_allowed 129
- independent verification `verify_v135_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: 0 (RS records carry no yangson arbitration —
  profile rules, `validation: {tool: none}`, the v23–v133 RS
  precedent)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV/SR/TE depth over these classes landed in v134; PM breadth
  exhausted at v21; PV NO_RENDERER

## Finalize (2026-12-07)

`gen_corpus_v135.py finalize` assembled the RS part (360) into
`train_v135_additions.jsonl` (**335**) and
`dev_v135_additions.jsonl` (**25**) and wrote
`manifest_v135_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v134 set
+ v135 train/dev additions): **75,134 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,134 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v134**, as planned: every RS
rule-target leaf was already evidenced by v134; the tranche is
depth, not breadth.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v135 (gated in-generator; independently verified by
verify_v135_holdout.py / verify_v135_rs.py, all 0 errors). Git
freeze check: the v135 commits (plan 3f6fa9e6, batches 56771434
/ fb79941a and this finalize) touch only v135 files — no
v1–v134 corpus file, generator, or the scoped library was
modified.

Corpus totals after v135: **train 137,836 + 335 = 138,171**;
dev 7,160 + 25 = 7,185; holdouts 20,677 + 120 = 20,797.

MILESTONE: with v135 the TwoHundredGigE interface-native
subtrees have full IV/SR/TE/RS depth (RS over 24 of the 84
range leaves, incl. the substituted mpls traffic-eng
administrative-weight leaf; the remaining 60 range leaves and
the enumeration classes keep IV/SR/TE depth only). Next
frontiers: the deferred protocol-under-TwoHundredGigE subtrees
(ospfv3 first, the v95/v106/v116 order), the remaining interface
list types, cross-family compositions tranche 2+, or the held
B1 library extension. Blockers unchanged (B1, VRF_DEF_MUST,
NO_RENDERER); reserved pools stay holdout-only; training held,
$0 spend.
