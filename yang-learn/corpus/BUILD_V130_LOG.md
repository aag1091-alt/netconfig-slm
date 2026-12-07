# Corpus v130 build log — DEPTH tranche 127 (IV + SR/TE, ip-under-FiftyGigabitEthernet only)

Plan: `yang-learn/CORPUS_V130_PLAN.md` (commit 3b07462d, committed
BEFORE any v130 generation). Built 2026-12-07 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v128 completed IV/SR/TE depth over the
isis-under-FiftyGigabitEthernet subtree and v129 its RS profiles;
this tranche takes the third protocol subtree v124 deferred
(ip), mirroring v120's ip-under-FortyGigabitEthernet tranche with
the list type changed. RS over these classes is deferred to v131.

Generator: `gen_corpus_v130.py` (adapted from gen_corpus_v120.py;
disclosed adaptations in CORPUS_V130_PLAN.md §3:
FortyGigabitEthernet → FiftyGigabitEthernet in all paths,
v120 → v130, tranche 117 → 127, holdout IP 10.120.0.1 →
10.130.0.1, probe references v114 → v124 (367 candidates,
305 GO / 62 NO-GO / 1 PRE_EXCLUDED), frozen range v1–v119 →
v1–v129, RS deferral v121 → v131, finalize base-file set
extended with the v120–v129 additions, part names
iv_fip/srte_fip → iv_50ip/srte_50ip, id prefixes vc_120/scen120 →
vc_130/scen130). The NO_GO set was replaced with the v124
generator's 62-class FiftyGigabitEthernet set (the renamed v120
63-class set minus the one surplus ipv6/ospf/process/id entry).
The adapted generator was diffed against gen_corpus_v120.py
(normalizing the renamed tokens) before any generation: the only
differences are the intended version/list-type/count changes
above. The class derivation was run pre-generation as a
confirmation count on 2026-12-07: exactly 35 classes
(35 range / 0 enumeration), 27 SR/TE-eligible, 0 PRE_EXCLUDED —
matching the v124 probe and the v120 FortyGigabitEthernet set;
the generator asserts 35 / 27.

Baseline (counted on disk 2026-12-07, manifest accounting):
train 135,138 / dev 6,944 / holdouts 19,895; coverage 75,134 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v130 (generated FIRST)

Generator: `gen_corpus_v130.py holdout`. Reservations: interface
name 1/0/24 + holdout IP 10.130.0.1 only.

- generated **124**: IV 70 + SR 27 + TE 27
- yangson drops **0**; prompt-overlap drops **0**
- final **124**: IV 70 / SR 27 / TE 27, split held_out_v130 —
  exactly the v120 holdout shape (124)
- independent verification `verify_v130_holdout.py`: **124
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v130.py`, `verify_v130_holdout.py`,
`verify_v130_iv.py`, `verify_v130_srte.py` and
`verify_v130_common.py` were written after the plan commit
3b07462d and are committed with this batch (same as v20–v129
practice); no v130 generation preceded the plan commit.

## Batch 2 — IV (`iv_50ip`)

Generator: `gen_corpus_v130.py iv_50ip`. All 35 classes.

- generated **313**; yangson drops **0**; prompt dedupes **0**
- final **313**: valid 173 / invalid 140; splits train 279 / dev 34
  (dev quota 26 assigned by whole scenario groups, the v4
  assign_splits behaviour — v120's identical class set realized
  train 286 / dev 27 under the v120 corpus state, v110's realized
  the identical 279 / 34 split)
- independent verification `verify_v130_iv.py`: **313 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **124 checked, 0 errors**

## Batch 3 — SR/TE (`srte_50ip`)

Generator: `gen_corpus_v130.py srte_50ip`. 27 eligible classes, op
rotation set/add/unset, 4 variants per class.

- generated **216**; yangson drops **0**; prompt dedupes **0**
- final **216**: state_reconstruction 108 / typed_edit 108;
  splits train 190 / dev 26 — exactly the v120 SR/TE shape (216)
- independent verification `verify_v130_srte.py`: **216 checked,
  0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: 0 across all batches
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v131; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize (2026-12-07)

`gen_corpus_v130.py finalize` assembled the IV part (313) and the
SR/TE part (216) into `train_v130_additions.jsonl` (**469**) and
`dev_v130_additions.jsonl` (**60**) and wrote
`manifest_v130_addendum.json`. By family: train = IV 279 / SR 95 /
TE 95; dev = IV 34 / SR 13 / TE 13 (per-part splits as generated).

Strict coverage (v3_coverage.py accounting, file set = v129 set
+ v130 train/dev additions): **75,134 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,134 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v129**, the usual depth
pattern: every ip-under-FiftyGig class leaf was already
evidenced under the GigabitEthernet / TenGigabitEthernet /
FortyGigabitEthernet list types, so this tranche adds IV/SR/TE
depth under FiftyGigabitEthernet, not new paths.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v130 (gated in-generator; independently verified by
verify_v130_holdout.py / verify_v130_iv.py / verify_v130_srte.py,
all 0 errors). Git freeze check: the v130 commits (plan 3b07462d,
batches a26fd924 / 4c625589 / b6b2ca63 and this finalize) touch
only v130 files — no v1–v129 corpus file, generator, or the
scoped library was modified.

Corpus totals after v130: **train 135,138 + 469 = 135,607**;
dev 6,944 + 60 = 7,004; holdouts 19,895 + 124 = 20,019.

MILESTONE: with v130 the ip-under-FiftyGigabitEthernet subtree
has IV/SR/TE depth (35 classes; SR/TE over the 27 eligible
classes, mirroring v120's ip-under-FortyGigabitEthernet). Next
frontiers: RS profiles over these classes (v131), the last
deferred protocol-under-FiftyGig subtree (ipv6 under-FiftyGig),
the other interface list types, cross-family compositions
tranche 2+, or the held B1 library extension. Blockers
unchanged (B1, VRF_DEF_MUST, NO_RENDERER); reserved pools stay
holdout-only; training held, $0 spend.
