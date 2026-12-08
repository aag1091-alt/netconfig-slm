# Corpus v149 build log — DEPTH tranche 146 (RS, isis-under-FourHundredGigE profiles)

Plan: `yang-learn/CORPUS_V149_PLAN.md` (commit 8f059d18, committed
BEFORE any v149 generation). Built 2026-12-08 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v148 completed IV/SR/TE depth over the
isis-under-FourHundredGigE subtree; this tranche supplies the
RS profiles deferred there, mirroring v139's
isis-under-TwoHundredGigE RS tranche with the list type changed.
The full-corpus training run on the corrected v143 snapshot was
launched at Avinash's word on 2026-12-07 and proceeds separately;
this tranche launches NO training, spends $0, and publishes
nothing to Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v149.py` (adapted from gen_corpus_v139.py;
disclosed adaptations: TwoHundredGigE → FourHundredGigE in all
24 rule-leaf paths, profile ids P511–P516 train / P517/P518
holdout continuing the global sequence, part name rs_200isis →
rs_400isis, scenario-group prefixes rs149/hrs149, finalize
base-file set extended with the v139–v148 additions, v149
ids/groups/origins, tranche 136 → 146, blockers text updated
with the v144 probe's 61 NO-GO FourHundredGigE classes and the
v146/v148 SR/TE notes, validation-method list extended with
v139–v147). Rule predicates, thresholds and question values are
carried from v139 unchanged — the 24 leaves were re-verified in
the v148 `classes()` table 2026-12-08 before generation: all
present (derivation re-run this run: exactly 42 classes, 24
range / 18 enumeration; the 24 rule-leaf paths match the range
set exactly), ranges identical to the v139 §1 values after
list-type normalization, all range kind, must/when-free by the
v148 class filter. The adapted generator was diffed against
gen_corpus_v139.py (normalizing the renamed tokens) before any
generation: the only differences are the intended
version/scope changes above. No generator bring-up fixes were
needed; all files passed py_compile before any generation.

Baseline (counted on disk 2026-12-08, manifest accounting):
train 145,752 / dev 7,718 / holdouts 22,983; coverage 75,134 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v149 (generated FIRST)

Generator: `gen_corpus_v149.py holdout`. Reservations: profiles
P517/P518 only.

- generated **120**: RS 120 (2 profiles × 4 rules × 15 questions)
- prompt-overlap drops **0**
- final **120**: split held_out_v149
- independent verification `verify_v149_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v149.py`, `verify_v149_holdout.py`,
`verify_v149_rs.py` and `verify_v149_common.py` were written
after the plan commit 8f059d18 and are committed with this batch
(same as v20–v148 practice); no v149 generation preceded the plan
commit.

## Batch 2 — RS (`rs_400isis`)

Generator: `gen_corpus_v149.py rs_400isis`. Profiles P511–P516.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts allowed
  231 / not_allowed 129 (identical counts to v139's RS batch, as
  expected — same predicates and question values, new list type)
- independent verification `verify_v149_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: 0 (RS records carry no yangson arbitration —
  profile rules, `validation: {tool: none}`, the v23–v147 RS
  precedent)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV/SR/TE depth over these classes landed in v148; PM breadth
  exhausted at v21; PV NO_RENDERER

## Finalize (2026-12-08)

`gen_corpus_v149.py finalize` assembled the RS part (360) into
`train_v149_additions.jsonl` (**335**) and
`dev_v149_additions.jsonl` (**25**) and wrote
`manifest_v149_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v148 set
+ v149 train/dev additions): **75,134 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,134 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v148**, as planned: every RS
rule-target leaf was already evidenced by v148; the tranche is
depth, not breadth.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v149 (gated in-generator; independently verified by
verify_v149_holdout.py / verify_v149_rs.py, all 0 errors). Git
freeze check: the v149 commits (plan 8f059d18, batches 345c6499
/ f315d2b4 and this finalize) touch only v149 files — no
v1–v148 corpus file, generator, or the scoped library was
modified. (The tinker-v143 training logs changing in the
working tree belong to the separately launched full-corpus
training run, not to this tranche.)

Corpus totals after v149: **train 145,752 + 335 = 146,087**;
dev 7,718 + 25 = 7,743; holdouts 22,983 + 120 = 23,103.

MILESTONE: with v149 the isis-under-FourHundredGigE subtree
has full IV/SR/TE/RS depth (RS over all 24 range leaves; the
18 enumeration classes keep IV/SR/TE depth only). Next
frontiers: the remaining deferred protocol-under-FourHundredGigE
subtrees (ip, then ipv6), the other interface list types,
cross-family compositions tranche 2+, or the held B1 library
extension. Blockers unchanged (B1, VRF_DEF_MUST, NO_RENDERER);
reserved pools stay holdout-only; no training launched by this
tranche, $0 spend.
