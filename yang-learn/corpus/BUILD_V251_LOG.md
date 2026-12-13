# Corpus v251 build log — DEPTH tranche 248 (RS, vmi ospfv3 profiles)

Plan: `yang-learn/CORPUS_V251_PLAN.md` (commit 6ca64c70d,
committed BEFORE any v251 generation). Built 2026-12-12 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v250 completed the vmi ospfv3 IV/SR/TE
depth over the 103 GO classes of the v248 probe and deferred
RS to this tranche. This tranche supplies that RS over 24 of
the 99 v250 range classes, leaf-disjointly (6 train profiles
P911–P916, 2 holdout profiles P917/P918). This tranche launches
NO training, spends $0, and publishes nothing to Hugging
Face — its records land in later snapshots.

Generator: `gen_corpus_v251.py` (adapted from gen_corpus_v249.py;
disclosed adaptations in CORPUS_V251_PLAN.md §3: scope vmi
interface-native → vmi ospfv3, version v249 → v251, supply
v248 → v250, profile ids P903–P908/P909/P910 → P911–P916 /
P917/P918, part name rs_vmi → rs_vmiospf, finalize base-file
set extended through v250, coverage dir v249cov → v251cov,
tranche 246 → 248; the RS precedent list, corrupted to
"v249-v247" in v249 by its own token replacement, was restored
from v247's complete list and extended through v249/v251, and
denominator_normalized was set to 68250, the v250 manifest
value). The adapted generator was diffed against
gen_corpus_v249.py (normalizing the renamed tokens) before any
generation: the only differences are the intended
version/scope/profile changes above (the three adapted
verifiers diffed identically clean in kind). The class
derivation was re-run pre-generation on 2026-12-12
(derive_v251.py + derive_out.txt in hidden_files/v251probe/):
exactly 103 classes (99 range / 4 enumeration), all 24 chosen
paths present, ranges identical to plan §1. All files passed
py_compile before any generation.

Baseline (counted on disk 2026-12-12, manifest accounting):
train 191,109 / dev 11,659 / holdouts 36,637; coverage 75,189
raw / 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v251 (generated FIRST)

Generator: `gen_corpus_v251.py holdout`. Reservations:
profiles P917/P918 only.

- generated **120**: RS 120 (P917 60 / P918 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v251
- independent verification `verify_v251_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v251.py`, `verify_v251_common.py`,
`verify_v251_holdout.py` and `verify_v251_rs.py` were written
after the plan commit 6ca64c70d and are committed with this
batch (same as v20–v250 practice); no v251 generation preceded
the plan commit.

## Batch 2 — RS (`rs_vmiospf`)

Generator: `gen_corpus_v251.py rs_vmiospf`. Profiles P911–P916.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts
  allowed 232 / not_allowed 128
- independent verification `verify_v251_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  RS part landed: **120 checked, 0 errors**
