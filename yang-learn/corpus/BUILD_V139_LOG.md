# Corpus v139 build log — DEPTH tranche 136 (RS, isis-under-TwoHundredGigE profiles)

Plan: `yang-learn/CORPUS_V139_PLAN.md` (commit 9140039b, committed
BEFORE any v139 generation). Built 2026-12-07 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v138 completed IV/SR/TE depth over the
isis-under-TwoHundredGigE subtree; this tranche supplies
the RS profiles deferred there, mirroring v129's
isis-under-FiftyGigabitEthernet RS tranche with the list type
changed.

Generator: `gen_corpus_v139.py` (adapted from gen_corpus_v129.py;
disclosed adaptations: FiftyGigabitEthernet → TwoHundredGigE
in all 24 rule-leaf paths, profile ids P471–P476 train / P477/P478
holdout continuing the global sequence, part name rs_50isis →
rs_200isis, scenario-group prefixes rs129/hrs129 → rs139/hrs139
(corrected in this adaptation — v137's generator carried its
template's rs127/hrs127 prefixes unchanged), finalize base-file
set extended with the v129–v138 additions, v139 ids/groups/origins,
blockers text updated with the v134 probe's 61 NO-GO TwoHundredGigE
classes). Rule predicates, thresholds and
question values are carried from v129 unchanged — the 24 leaves
were re-verified in the v138 `classes()` table 2026-12-07 before
generation: all present, ranges identical to v129 §1, all range
kind, must/when-free by the v138 class filter (42 classes, 24
range / 18 enumeration in the v138 GO supply). The adapted
generator was diffed against gen_corpus_v129.py (normalizing the
renamed tokens) before any generation: the only differences are
the intended version/scope changes above. Two cosmetic string
fixes landed with the finalize commit (manifest tranche number
126 → 136 and the validation precedent list extended through
v137); no records changed. No other generator bring-up fixes were
needed; all files passed py_compile before any generation.

Baseline (counted on disk 2026-12-07, manifest accounting):
train 140,276 / dev 7,320 / holdouts 21,379; coverage 75,134 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v139 (generated FIRST)

Generator: `gen_corpus_v139.py holdout`. Reservations: profiles
P477/P478 only.

- generated **120**: RS 120 (2 profiles × 4 rules × 15 questions)
- prompt-overlap drops **0**
- final **120**: split held_out_v139
- independent verification `verify_v139_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v139.py`, `verify_v139_holdout.py`,
`verify_v139_rs.py` and `verify_v139_common.py` were written
after the plan commit 9140039b and are committed with this batch
(same as v20–v138 practice); no v139 generation preceded the plan
commit.

## Batch 2 — RS (`rs_200isis`)

Generator: `gen_corpus_v139.py rs_200isis`. Profiles P471–P476.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts allowed
  231 / not_allowed 129
- independent verification `verify_v139_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: 0 (RS records carry no yangson arbitration —
  profile rules, `validation: {tool: none}`, the v23–v137 RS
  precedent)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV/SR/TE depth over these classes landed in v138; PM breadth
  exhausted at v21; PV NO_RENDERER

## Finalize (2026-12-07)

`gen_corpus_v139.py finalize` assembled the RS part (360) into
`train_v139_additions.jsonl` (**335**) and
`dev_v139_additions.jsonl` (**25**) and wrote
`manifest_v139_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v138 set
+ v139 train/dev additions): **75,134 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,134 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v138**, as planned: every RS
rule-target leaf was already evidenced by v138; the tranche is
depth, not breadth.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v139 (gated in-generator; independently verified by
verify_v139_holdout.py / verify_v139_rs.py, all 0 errors). Git
freeze check: the v139 commits (plan 9140039b, batches 9a62fd25
/ 5d213ceb and this finalize) touch only v139 files — no
v1–v138 corpus file, generator, or the scoped library was
modified.

Corpus totals after v139: **train 140,276 + 335 = 140,611**;
dev 7,320 + 25 = 7,345; holdouts 21,379 + 120 = 21,499.

MILESTONE: with v139 the isis-under-TwoHundredGigE subtree
has full IV/SR/TE/RS depth (RS over all 24 range leaves;
the 18 enumeration classes keep IV/SR/TE depth only). Next
frontiers: the remaining deferred protocol-under-TwoHundredGigE
subtrees (ip, then ipv6), the other interface list types,
cross-family compositions tranche 2+, or the held B1 library
extension. Blockers unchanged (B1, VRF_DEF_MUST, NO_RENDERER);
reserved pools stay holdout-only; training held, $0 spend.
