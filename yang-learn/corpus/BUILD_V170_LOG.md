# Corpus v170 build log — DEPTH tranche 167 (IV + SR/TE, ip-under-AppGigabitEthernet)

Plan: `yang-learn/CORPUS_V170_PLAN.md` (commit 910e97cf6, committed
BEFORE any v170 generation). Built 2026-12-08 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v168/v169 completed isis-under-AppGigabitEthernet
depth; this tranche takes the third protocol subtree v164
deferred — ip under AppGigabitEthernet — mirroring v160's
ip-under-FastEthernet tranche with the list type changed.
RS profiles over these classes are deferred to v171. This
tranche launches NO training, spends $0, and publishes nothing
to Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v170.py` (adapted from gen_corpus_v160.py;
disclosed adaptations in CORPUS_V170_PLAN.md §3: FastEthernet →
AppGigabitEthernet in all paths, scope subtree ip unchanged,
assertions 35 classes / 27 SR/TE-eligible carried, holdout
IP 10.160.0.1 → 10.170.0.1, part names iv_feip/srte_feip →
iv_ageip/srte_ageip, NO_GO set replaced with the
AppGigabitEthernet version (identical to the v164/v168
generator's 63-class set), finalize base-file set extended with
the v160–v169 additions, probe references v154 → v164, RS
deferral corrected to v171, tranche 157 → 167). The adapted
generator was diffed against gen_corpus_v160.py (normalizing the
renamed tokens) before any generation: the only differences are
the intended version/scope changes above. The class derivation
was run pre-generation as a confirmation count on 2026-12-08:
exactly 35 classes (35 range / 0 enumeration), 27 SR/TE-eligible,
0 PRE_EXCLUDED — matching the v164 probe and the v160
FastEthernet set; the generator asserts 35 / 27. No generator
bring-up fixes were needed; all files passed py_compile before
any generation.

Baseline (counted on disk 2026-12-08, manifest accounting):
train 157,104 / dev 8,525 / holdouts 26,323; coverage 75,147 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v170 (generated FIRST)

Generator: `gen_corpus_v170.py holdout`. Reservations:
AppGigabitEthernet name 1/0/24 only, holdout IP 10.170.0.1.

- generated **124 final**: IV 70 / SR 27 / TE 27 (split
  held_out_v170)
- yangson drops: **0**; prompt-overlap drops 0
- independent verification `verify_v170_holdout.py`: **124
  checked, 0 errors** (first run clean; re-verified after the
  SR/TE batch landed: 124 checked, 0 errors)

Note: `gen_corpus_v170.py`, `verify_v170_holdout.py`,
`verify_v170_iv.py`, `verify_v170_srte.py` and
`verify_v170_common.py` were written after the plan commit
910e97cf6 and are committed with this batch (same as v20–v169
practice); no v170 generation preceded the plan commit.

## Batch 2 — IV (`iv_ageip`)

Generator: `gen_corpus_v170.py iv_ageip`. All 35 classes.

- generated **313**; yangson drops **0**; prompt dedupes **0**
- final **313**: splits train 286 / dev 27; verdicts invalid
  140 / valid 173
- independent verification `verify_v170_iv.py`: **313 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE (`srte_ageip`)

Generator: `gen_corpus_v170.py srte_ageip`. The 27 eligible
classes only.

- generated **216**; yangson drops **0**; prompt dedupes **0**
- final **216**: SR 108 / TE 108; splits train 190 / dev 26
- independent verification `verify_v170_srte.py`: **216
  checked, 0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: 0 across all batches
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v171; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize (2026-12-08)

`gen_corpus_v170.py finalize` assembled the IV part (313) and
the SR/TE part (216) into `train_v170_additions.jsonl` (**476**)
and `dev_v170_additions.jsonl` (**53**) and wrote
`manifest_v170_addendum.json`. By family: train = IV 286 /
SR 95 / TE 95; dev = IV 27 / SR 13 / TE 13.

Strict coverage (v3_coverage.py accounting, file set = v169 set
+ v170 train/dev additions): **75,147 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,147 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v169**, as planned: every
ip-under-AppGigabitEthernet leaf in scope was already
direct-evidenced, so this tranche adds IV/SR/TE depth, not new
paths.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v170 (gated in-generator; independently verified by
verify_v170_holdout.py / verify_v170_iv.py /
verify_v170_srte.py, all 0 errors). Git freeze check: the v170
commits (plan 910e97cf6, batches f52176e0b / 63a41ca1c /
5048cb40f and this finalize) touch only v170 files — no
v1–v169 corpus file, generator, or the scoped library was
modified. (The tinker-v143 training logs changing in the
working tree belong to the separately launched full-corpus
training run, not to this tranche.)

Corpus totals after v170: **train 157,104 + 476 = 157,580**;
dev 8,525 + 53 = 8,578; holdouts 26,323 + 124 = 26,447.

MILESTONE: with v170 the ip-under-AppGigabitEthernet subtree has
IV/SR/TE depth (35 classes; RS deferred to v171). Next
frontiers: RS profiles over these classes (v171), the remaining
deferred protocol-under-AppGigabitEthernet subtree (ipv6), the
other interface list types, cross-family compositions
tranche 2+, or the held B1 library extension. Blockers
unchanged (B1, VRF_DEF_MUST, NO_RENDERER); reserved pools stay
holdout-only; no training launched by this tranche, $0 spend.
