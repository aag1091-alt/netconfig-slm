# Corpus v120 build log — DEPTH tranche 117 (IV + SR/TE, ip-under-FortyGigabitEthernet only)

Plan: `yang-learn/CORPUS_V120_PLAN.md` (commit 6aa314cd, committed
BEFORE any v120 generation). Built 2026-12-06 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v118 completed IV/SR/TE depth over the
isis-under-FortyGigabitEthernet subtree and v119 its RS profiles;
this tranche takes the third protocol subtree v114 deferred
(ip), mirroring v110's ip-under-TenGigabitEthernet tranche with
the list type changed. RS over these classes is deferred to v121.

Generator: `gen_corpus_v120.py` (adapted from gen_corpus_v110.py;
disclosed adaptations in CORPUS_V120_PLAN.md §3:
TenGigabitEthernet → FortyGigabitEthernet in all paths,
v110 → v120, tranche 107 → 117, holdout IP 10.110.0.1 →
10.120.0.1, probe references v104 → v114 (366 candidates,
303 GO / 63 NO-GO / 1 PRE_EXCLUDED), frozen range v1–v109 →
v1–v119, RS deferral v111 → v121, finalize base-file set
extended with the v110–v119 additions, part names
iv_tip/srte_tip → iv_fip/srte_fip, id prefixes vc_110/scen110 →
vc_120/scen120). The class derivation was run pre-generation as
a confirmation count on 2026-12-06: exactly 35 classes
(35 range / 0 enumeration), 27 SR/TE-eligible, 0 PRE_EXCLUDED —
matching the v114 probe and the v110 TenGigabitEthernet set;
the generator asserts 35 / 27. The NO_GO set after the
list-type rename equals the v118 FortyGigabitEthernet NO_GO
set exactly (63/63, verified 2026-12-06).

Baseline (counted on disk 2026-12-06, manifest accounting):
train 129,637 / dev 6,554 / holdouts 18,287; coverage 75,125 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v120 (generated FIRST)

Generator: `gen_corpus_v120.py holdout`. Reservations: interface
name 1/0/24 + holdout IP 10.120.0.1 only.

- generated **124**: IV 70 + SR 27 + TE 27
- yangson drops **0**; prompt-overlap drops **0**
- final **124**: IV 70 / SR 27 / TE 27, split held_out_v120 —
  exactly the v110 holdout shape (124)
- independent verification `verify_v120_holdout.py`: **124
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v120.py`, `verify_v120_holdout.py`,
`verify_v120_iv.py`, `verify_v120_srte.py` and
`verify_v120_common.py` were written after the plan commit
6aa314cd and are committed with this batch (same as v20–v119
practice); no v120 generation preceded the plan commit.

## Batch 2 — IV (`iv_fip`)

Generator: `gen_corpus_v120.py iv_fip`. All 35 classes.

- generated **313**; yangson drops **0**; prompt dedupes **0**
- final **313**: valid 173 / invalid 140; splits train 286 / dev 27
  (dev quota 26 assigned by whole scenario groups, the v4
  assign_splits behaviour — v110's identical class set realized
  train 279 / dev 34 under the v110 corpus state)
- independent verification `verify_v120_iv.py`: **313 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **124 checked, 0 errors**

## Batch 3 — SR/TE (`srte_fip`)

Generator: `gen_corpus_v120.py srte_fip`. 27 eligible classes, op
rotation set/add/unset, 4 variants per class.

- generated **216**; yangson drops **0**; prompt dedupes **0**
- final **216**: state_reconstruction 108 / typed_edit 108;
  splits train 190 / dev 26 — exactly the v110 SR/TE shape (216)
- independent verification `verify_v120_srte.py`: **216 checked,
  0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: 0 across all batches
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v121; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize (2026-12-06)

`gen_corpus_v120.py finalize` assembled the IV part (313) and the
SR/TE part (216) into `train_v120_additions.jsonl` (**476**) and
`dev_v120_additions.jsonl` (**53**) and wrote
`manifest_v120_addendum.json`. By family: train = IV 286 / SR 95 /
TE 95; dev = IV 27 / SR 13 / TE 13 (per-part splits as generated).

Strict coverage (v3_coverage.py accounting, file set = v119 set
+ v120 train/dev additions): **75,125 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,125 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v119**, the usual depth
pattern: every ip-under-FortyGig class leaf was already
evidenced under the GigabitEthernet / TenGigabitEthernet list
types, so this tranche adds IV/SR/TE depth under
FortyGigabitEthernet, not new paths.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v120 (gated in-generator; independently verified by
verify_v120_holdout.py / verify_v120_iv.py / verify_v120_srte.py,
all 0 errors). Git freeze check: the v120 commits (plan 6aa314cd,
batches 679ee3b4 / 9fbbe15e / 4f51f0c6 and this finalize) touch
only v120 files — no v1–v119 corpus file, generator, or the
scoped library was modified.

Corpus totals after v120: **train 129,637 + 476 = 130,113**;
dev 6,554 + 53 = 6,607; holdouts 18,287 + 124 = 18,411.

MILESTONE: with v120 the ip-under-FortyGigabitEthernet subtree
has IV/SR/TE depth (35 classes; SR/TE over the 27 eligible
classes, mirroring v110's ip-under-TenGigabitEthernet). Next
frontiers: RS profiles over these classes (v121), the last
deferred protocol-under-FortyGig subtree (ipv6 under-FortyGig),
the other interface list types, cross-family compositions
tranche 2+, or the held B1 library extension. Blockers
unchanged (B1, VRF_DEF_MUST, NO_RENDERER); reserved pools stay
holdout-only; training held, $0 spend.
