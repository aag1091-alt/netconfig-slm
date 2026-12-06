# Corpus v110 build log — DEPTH tranche 107 (IV + SR/TE, ip-under-TenGigabitEthernet only)

Plan: `yang-learn/CORPUS_V110_PLAN.md` (commit ddf26475, committed
BEFORE any v110 generation). Built 2026-12-06 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v108 completed IV/SR/TE depth over the
isis-under-TenGigabitEthernet subtree and v109 its RS profiles;
this tranche takes the third protocol subtree v104 deferred
(ip, the v95/v97/v100 order), mirroring v100's
ip-under-GigabitEthernet tranche with the list type changed.
RS over these classes is deferred to v111.

Generator: `gen_corpus_v110.py` (adapted from gen_corpus_v108.py;
disclosed adaptations: SCOPE_SUBTREE isis → ip, assertions 35
classes / 27 SR/TE-eligible (derivation confirmed pre-generation
2026-12-06: exactly 35 classes, 35 range / 0 enumeration,
0 PRE_EXCLUDED — identical to the v100 GigabitEthernet set),
holdout IP 10.110.0.1 new for v110, part names iv_tip/srte_tip,
finalize base-file set extended with the v108–v109 additions,
v110 ids/groups/origins, blockers text updated with the v104
probe's 63 NO-GO TenGigabitEthernet classes).

Baseline (counted on disk 2026-12-06, manifest accounting):
train 124,159 / dev 6,158 / holdouts 16,683; coverage 75,118 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v110 (generated FIRST)

Generator: `gen_corpus_v110.py holdout`. Reservations: interface
name 1/0/24 + holdout IP 10.110.0.1 only.

- generated **124**: IV 70 + SR 27 + TE 27
- yangson drops **0**; prompt-overlap drops **0**
- final **124**: IV 70 / SR 27 / TE 27, split held_out_v110 —
  exactly the v100 holdout shape (124)
- independent verification `verify_v110_holdout.py`: **124
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v110.py`, `verify_v110_holdout.py`,
`verify_v110_iv.py`, `verify_v110_srte.py` and
`verify_v110_common.py` were written after the plan commit
ddf26475 and are committed with this batch (same as v20–v109
practice); no v110 generation preceded the plan commit.

## Batch 2 — IV (`iv_tip`)

Generator: `gen_corpus_v110.py iv_tip`. All 35 classes.

- generated **313**; yangson drops **0**; prompt dedupes **0**
- final **313**: valid 173 / invalid 140; splits train 279 / dev 34
  (dev quota 26 assigned by whole scenario groups, the v4
  assign_splits behaviour — v100's identical class set realized
  train 286 / dev 27 under the v100 corpus state)
- independent verification `verify_v110_iv.py`: **313 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **124 checked, 0 errors**

## Batch 3 — SR/TE (`srte_tip`)

Generator: `gen_corpus_v110.py srte_tip`. 27 eligible classes, op
rotation set/add/unset, 4 variants per class.

- generated **216**; yangson drops **0**; prompt dedupes **0**
- final **216**: state_reconstruction 108 / typed_edit 108;
  splits train 190 / dev 26 — exactly the v100 SR/TE shape (216)
- independent verification `verify_v110_srte.py`: **216 checked,
  0 errors** (first run clean)
