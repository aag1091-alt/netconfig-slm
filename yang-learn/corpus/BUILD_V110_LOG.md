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

## Drops summary (whole build)

- yangson drops: 0 across all batches
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v111; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize (2026-12-06)

`gen_corpus_v110.py finalize` assembled the IV part (313) and the
SR/TE part (216) into `train_v110_additions.jsonl` (**469**) and
`dev_v110_additions.jsonl` (**60**) and wrote
`manifest_v110_addendum.json`. By family: train = IV 279 / SR 95 /
TE 95; dev = IV 34 / SR 13 / TE 13 (per-part splits as generated).

Strict coverage (v3_coverage.py accounting, file set = v109 set
+ v110 train/dev additions): **75,118 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,118 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v109**, the usual TenGig depth
pattern (v104–v109 precedent): every class leaf was already
evidenced under the GigabitEthernet list type, so this tranche
adds IV/SR/TE depth under TenGigabitEthernet, not new paths.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v110 (gated in-generator; independently verified by
verify_v110_holdout.py / verify_v110_iv.py / verify_v110_srte.py,
all 0 errors). Git freeze check: the v110 commits (plan ddf26475,
batches and this finalize) touch only v110 files — no v1–v109
corpus file, generator, or the scoped library was modified.
(Interleaved parallel work on the candidate-v98 Tinker run — its
commits and log files — touches no corpus files and was left
untouched by this job, per plan §3.)

Corpus totals after v110: **train 124,159 + 469 = 124,628**;
dev 6,158 + 60 = 6,218; holdouts 16,683 + 124 = 16,807.

MILESTONE: with v110 the ip-under-TenGigabitEthernet subtree has
IV/SR/TE depth (35 classes; SR/TE over the 27 eligible classes,
mirroring v100's ip-under-GigabitEthernet). Next frontiers: RS
profiles over these classes (v111), the last deferred
protocol-under-TenGig subtree (ipv6 under-TenGig), the other
interface list types, cross-family compositions tranche 2+, or
the held B1 library extension. Blockers unchanged (B1,
VRF_DEF_MUST, NO_RENDERER); reserved pools stay holdout-only;
training held, $0 spend.
