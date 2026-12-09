# Corpus v171 build log — DEPTH tranche 168 (RS, ip-under-AppGigabitEthernet profiles)

Plan: `yang-learn/CORPUS_V171_PLAN.md` (commit 4b3766cd2, committed
BEFORE any v171 generation). Built 2026-12-08 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v170 completed IV/SR/TE depth over the
ip-under-AppGigabitEthernet subtree; this tranche supplies the
RS profiles deferred there, mirroring v161's
ip-under-FastEthernet RS tranche with the list type changed.
This tranche launches NO training, spends $0, and publishes
nothing to Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v171.py` (adapted from gen_corpus_v161.py;
disclosed adaptations: FastEthernet → AppGigabitEthernet in all
24 rule-leaf paths, profile ids P599–P604 train / P605/P606
holdout continuing the global sequence, part name rs_feip →
rs_ageip, scenario-group prefixes rs161/hrs161 → rs171/hrs171,
finalize base-file set extended with the v161–v170 additions,
v171 ids/groups/origins, tranche 158 → 168, blockers text updated
with the v164 probe's 63 NO-GO AppGigabitEthernet classes,
validation-method list extended with v161–v169). Rule predicates,
thresholds and question values are carried from v161 unchanged —
the 24 leaves were re-verified in the v170 `classes()` table
2026-12-08 before generation: all present (derivation re-run
this run: exactly 35 classes, 35 range / 0 enumeration; the 24
rule-leaf paths are a subset of the v170 range set — set
comparison this run: no missing, ranges identical to the v161 §1
values after list-type normalization), all range kind,
must/when-free by the v170 class filter. The adapted generator
was diffed against gen_corpus_v161.py (normalizing the renamed
tokens) before any generation: the only differences are the
intended version/scope changes above. No generator bring-up
fixes were needed; all files passed py_compile before any
generation.

Baseline (counted on disk 2026-12-08, manifest accounting):
train 157,580 / dev 8,578 / holdouts 26,447; coverage 75,147 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v171 (generated FIRST)

Generator: `gen_corpus_v171.py holdout`. Reservations: profiles
P605/P606 only.

- generated **120**: RS 120 (2 profiles × 4 rules × 15 questions)
- prompt-overlap drops **0**
- final **120**: split held_out_v171
- independent verification `verify_v171_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v171.py`, `verify_v171_holdout.py`,
`verify_v171_rs.py` and `verify_v171_common.py` were written
after the plan commit 4b3766cd2 and are committed with this batch
(same as v20–v170 practice); no v171 generation preceded the plan
commit.

## Batch 2 — RS (`rs_ageip`)

Generator: `gen_corpus_v171.py rs_ageip`. Profiles P599–P604.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts allowed
  231 / not_allowed 129 (identical counts to v161's RS batch, as
  expected — same predicates and question values, new list type)
- independent verification `verify_v171_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: 0 (RS records carry no yangson arbitration —
  profile rules, `validation: {tool: none}`, the v23–v169 RS
  precedent)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV/SR/TE depth over these classes landed in v170; PM breadth
  exhausted at v21; PV NO_RENDERER

## Finalize (2026-12-08)

`gen_corpus_v171.py finalize` assembled the RS part (360) into
`train_v171_additions.jsonl` (**335**) and
`dev_v171_additions.jsonl` (**25**) and wrote
`manifest_v171_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v170 set
+ v171 train/dev additions): **75,147 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,147 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v170**, as planned: every RS
rule-target leaf was already evidenced by v170; the tranche is
depth, not breadth.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v171 (gated in-generator; independently verified by
verify_v171_holdout.py / verify_v171_rs.py, all 0 errors). Git
freeze check: the v171 commits (plan 4b3766cd2, batches 70a5d046e
/ a543a281b and this finalize) touch only v171 files — no
v1–v170 corpus file, generator, or the scoped library was
modified. (The tinker-v143 training logs changing in the
working tree belong to the separately launched full-corpus
training run, not to this tranche.)

Corpus totals after v171: **train 157,580 + 335 = 157,915**;
dev 8,578 + 25 = 8,603; holdouts 26,447 + 120 = 26,567.

MILESTONE: with v171 the ip-under-AppGigabitEthernet subtree
has full IV/SR/TE/RS depth (RS over 24 of 35 range leaves; the
remaining 11 range leaves keep IV/SR/TE depth only). Next
frontiers: the remaining deferred
protocol-under-AppGigabitEthernet subtree (ipv6), the
other interface list types, cross-family compositions
tranche 2+, or the held B1 library extension. Blockers
unchanged (B1, VRF_DEF_MUST, NO_RENDERER); reserved pools stay
holdout-only; no training launched by this tranche, $0 spend.
