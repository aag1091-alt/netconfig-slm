# Corpus v217 build log — DEPTH tranche 214 (RS, Vlan interface-native profiles)

Plan: `yang-learn/CORPUS_V217_PLAN.md` (commit 083a0a254,
committed BEFORE any v217 generation). Built 2026-12-11 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v216 completed IV/SR/TE depth over the
Vlan interface-native subtrees and named the next frontier: RS
profiles over these classes (v217). This tranche supplies that
RS over 24 of the 71 v216 range leaves (the v207 pattern);
three v207-targeted leaves absent under Vlan (lacp/pagp) are
replaced by the three glbp range leaves, disclosed in the plan.
This tranche launches NO training, spends $0, and publishes
nothing to Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v217.py` (adapted from gen_corpus_v207.py;
disclosed adaptations in CORPUS_V217_PLAN.md §3: scope
Virtual-Template → Vlan, version v207 → v217, supply references
v206 → v216, profile ids P743–P748/P749/P750 → P783–P788 train /
P789/P790 holdout, part name rs_virtualtemplate → rs_vlan, the
three aggregation leaves replaced by the glbp range leaves with
question values re-ranged to their base ranges, finalize
base-file set extended through v216, coverage dir v207cov →
v217cov, tranche 204 → 214, finalize blocker text updated for
the v216 supply (94 GO / 56 NO-GO)). The adapted generator was
diffed against gen_corpus_v207.py (normalizing the renamed
tokens) before any generation: the only differences are the
intended version/scope/profile changes above (the three adapted
verifiers diffed identically clean). The class derivation was
re-run pre-generation on 2026-12-11
(derive_v217.py + derive_out.txt in hidden_files/v217probe/):
exactly 94 classes (71 range / 23 enumeration), 0 PRE_EXCLUDED,
all 24 RS-targeted leaves present with the plan §1 ranges and
evidenced in the v216 records. All files passed py_compile
before any generation.

Baseline (counted on disk 2026-12-11, manifest accounting):
train 178,022 / dev 10,375 / holdouts 32,627; coverage 75,175 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v217 (generated FIRST)

Generator: `gen_corpus_v217.py holdout`. Reservations:
profiles P789/P790 only.

- generated **120**: RS 120 (P789 60 / P790 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v217
- independent verification `verify_v217_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v217.py`, `verify_v217_common.py`,
`verify_v217_holdout.py` and `verify_v217_rs.py` were written
after the plan commit 083a0a254 and are committed with this
batch (same as v20–v216 practice); no v217 generation preceded
the plan commit.

## Batch 2 — RS (`rs_vlan`)

Generator: `gen_corpus_v217.py rs_vlan`. Profiles P783–P788,
24 distinct range leaves.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts
  allowed 227 / not_allowed 133
- independent verification `verify_v217_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**
