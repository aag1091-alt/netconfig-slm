# Corpus v169 build log — DEPTH tranche 166 (RS, isis-under-AppGigabitEthernet profiles)

Plan: `yang-learn/CORPUS_V169_PLAN.md` (commit 11a6c13fa, committed
BEFORE any v169 generation). Built 2026-12-08 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v168 completed IV/SR/TE depth over the
isis-under-AppGigabitEthernet subtree; this tranche supplies the
RS profiles deferred there, mirroring v159's
isis-under-FastEthernet RS tranche with the list type changed.
This tranche launches NO training, spends $0, and publishes
nothing to Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v169.py` (adapted from gen_corpus_v159.py;
disclosed adaptations: FastEthernet → AppGigabitEthernet in all
24 rule-leaf paths, profile ids P591–P596 train / P597/P598
holdout continuing the global sequence, part name rs_feisis →
rs_ageisis, scenario-group prefixes rs159/hrs159 → rs169/hrs169,
finalize base-file set extended with the v159–v168 additions,
v169 ids/groups/origins, tranche 156 → 166, blockers text updated
with the v164 probe's 63 NO-GO AppGigabitEthernet classes and the
v166/v168 SR/TE notes, validation-method list extended with
v159–v167). Rule predicates, thresholds and question values are
carried from v159 unchanged — the 24 leaves were re-verified in
the v168 `classes()` table 2026-12-08 before generation: all
present (derivation re-run this run: exactly 42 classes, 24
range / 18 enumeration; the 24 rule-leaf paths match the range
set exactly — set comparison this run: RS leaves == v168 range
set, no missing, no extra), ranges identical to the v159 §1
values after list-type normalization, all range kind,
must/when-free by the v168 class filter. The adapted generator
was diffed against gen_corpus_v159.py (normalizing the renamed
tokens) before any generation: the only differences are the
intended version/scope changes above. No generator bring-up
fixes were needed; all files passed py_compile before any
generation.

Baseline (counted on disk 2026-12-08, manifest accounting):
train 156,769 / dev 8,500 / holdouts 26,203; coverage 75,147 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v169 (generated FIRST)

Generator: `gen_corpus_v169.py holdout`. Reservations: profiles
P597/P598 only.

- generated **120**: RS 120 (2 profiles × 4 rules × 15 questions)
- prompt-overlap drops **0**
- final **120**: split held_out_v169
- independent verification `verify_v169_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v169.py`, `verify_v169_holdout.py`,
`verify_v169_rs.py` and `verify_v169_common.py` were written
after the plan commit 11a6c13fa and are committed with this batch
(same as v20–v168 practice); no v169 generation preceded the plan
commit.

## Batch 2 — RS (`rs_ageisis`)

Generator: `gen_corpus_v169.py rs_ageisis`. Profiles P591–P596.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts allowed
  231 / not_allowed 129 (identical counts to v159's RS batch, as
  expected — same predicates and question values, new list type)
- independent verification `verify_v169_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: 0 (RS records carry no yangson arbitration —
  profile rules, `validation: {tool: none}`, the v23–v167 RS
  precedent)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV/SR/TE depth over these classes landed in v168; PM breadth
  exhausted at v21; PV NO_RENDERER

## Finalize (2026-12-08)

`gen_corpus_v169.py finalize` assembled the RS part (360) into
`train_v169_additions.jsonl` (**335**) and
`dev_v169_additions.jsonl` (**25**) and wrote
`manifest_v169_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v168 set
+ v169 train/dev additions): **75,147 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,147 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v168**, as planned: every RS
rule-target leaf was already evidenced by v168; the tranche is
depth, not breadth.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v169 (gated in-generator; independently verified by
verify_v169_holdout.py / verify_v169_rs.py, all 0 errors). Git
freeze check: the v169 commits (plan 11a6c13fa, batches 87d4c300a
/ 340e391e6 and this finalize) touch only v169 files — no
v1–v168 corpus file, generator, or the scoped library was
modified. (The tinker-v143 training logs changing in the
working tree belong to the separately launched full-corpus
training run, not to this tranche.)

Corpus totals after v169: **train 156,769 + 335 = 157,104**;
dev 8,500 + 25 = 8,525; holdouts 26,203 + 120 = 26,323.

MILESTONE: with v169 the isis-under-AppGigabitEthernet subtree
has full IV/SR/TE/RS depth (RS over all 24 range leaves; the
18 enumeration classes keep IV/SR/TE depth only). Next
frontiers: the remaining deferred
protocol-under-AppGigabitEthernet subtrees (ip, then ipv6), the
other interface list types, cross-family compositions
tranche 2+, or the held B1 library extension. Blockers
unchanged (B1, VRF_DEF_MUST, NO_RENDERER); reserved pools stay
holdout-only; no training launched by this tranche, $0 spend.
