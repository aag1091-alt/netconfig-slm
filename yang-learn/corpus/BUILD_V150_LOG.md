# Corpus v150 build log — DEPTH tranche 147 (IV + SR/TE, ip-under-FourHundredGigE)

Plan: `yang-learn/CORPUS_V150_PLAN.md` (commit 470ebc15, committed
BEFORE any v150 generation). Built 2026-12-08 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v146/v147 completed ospfv3-under-FourHundredGigE
depth and v148/v149 completed isis-under-FourHundredGigE depth;
this tranche takes the third protocol subtree v144
deferred — ip under FourHundredGigE — mirroring v140's
ip-under-TwoHundredGigE tranche with the list type changed.
RS profiles over these classes are deferred to v151. The
full-corpus training run on the corrected v143 snapshot was
launched at Avinash's word on 2026-12-07 and proceeds separately;
this tranche launches NO training, spends $0, and publishes
nothing to Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v150.py` (adapted from gen_corpus_v140.py;
disclosed adaptations in CORPUS_V150_PLAN.md §3: list type
TwoHundredGigE → FourHundredGigE in all paths, holdout
IP 10.140.0.1 → 10.150.0.1, part names iv_200ip/srte_200ip →
iv_400ip/srte_400ip, id prefixes vc_140/scen140 → vc_150/scen150,
NO_GO set carried with the FourHundredGigE rename (the v144
generator's 61-class set), finalize base-file set extended with
the v140–v149 additions, probe references v134 →
v144 with the FourHundredGig probe numbers, RS deferral
v141 → v151, tranche 137 → 147). The adapted generator
was diffed against gen_corpus_v140.py (normalizing the renamed
tokens) before any generation: the only differences are the
intended version/scope changes above. The class derivation was
run pre-generation as a confirmation count on 2026-12-08: exactly
35 classes (35 range / 0 enumeration), 27 SR/TE-eligible,
0 PRE_EXCLUDED — matching the v144 probe and the v140
TwoHundredGigE set; the generator asserts 35 / 27. No generator
bring-up fixes were needed; all files passed py_compile before
any generation.

Baseline (counted on disk 2026-12-08, manifest accounting):
train 146,087 / dev 7,743 / holdouts 23,103; coverage 75,134 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v150 (generated FIRST)

Generator: `gen_corpus_v150.py holdout`. Reservations:
FourHundredGigE name 1/0/24 only, holdout IP 10.150.0.1.

- generated **124 final**: IV 70 / SR 27 / TE 27 (split
  held_out_v150)
- yangson drops: **0**; prompt-overlap drops 0
- independent verification `verify_v150_holdout.py`: **124
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v150.py`, `verify_v150_holdout.py`,
`verify_v150_iv.py`, `verify_v150_srte.py` and
`verify_v150_common.py` were written after the plan commit
470ebc15 and are committed with this batch (same as v20–v149
practice); no v150 generation preceded the plan commit.

## Batch 2 — IV (`iv_400ip`)

Generator: `gen_corpus_v150.py iv_400ip`. All 35 classes.

- generated **313**; yangson drops **0**; prompt dedupes **0**
- final **313**: splits train 286 / dev 27; verdicts invalid
  140 / valid 173
- independent verification `verify_v150_iv.py`: **313 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **124 checked, 0 errors**

## Batch 3 — SR/TE (`srte_400ip`)

Generator: `gen_corpus_v150.py srte_400ip`. The 27 eligible
classes only.

- generated **216**; yangson drops **0**; prompt dedupes **0**
- final **216**: SR 108 / TE 108; splits train 190 / dev 26
- independent verification `verify_v150_srte.py`: **216
  checked, 0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: 0 across all batches
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v151; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize (2026-12-08)

`gen_corpus_v150.py finalize` assembled the IV part (313) and
the SR/TE part (216) into `train_v150_additions.jsonl` (**476**)
and `dev_v150_additions.jsonl` (**53**) and wrote
`manifest_v150_addendum.json`. By family: train = IV 286 /
SR 95 / TE 95; dev = IV 27 / SR 13 / TE 13.

Strict coverage (v3_coverage.py accounting, file set = v149 set
+ v150 train/dev additions): **75,134 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,134 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v149**, as planned: every
ip-under-FourHundredGigE leaf in scope was already
direct-evidenced by the v5–v21 interface PM breadth, so this
tranche adds IV/SR/TE depth, not new paths.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v150 (gated in-generator; independently verified by
verify_v150_holdout.py / verify_v150_iv.py /
verify_v150_srte.py, all 0 errors). Git freeze check: the v150
commits (plan 470ebc15, batches 3d7dd8da / bdd6e073 / ab264594
and this finalize) touch only v150 files — no v1–v149 corpus
file, generator, or the scoped library was modified. (The
tinker-v143 training logs changing in the working tree belong
to the separately launched full-corpus training run, not to
this tranche.)

Corpus totals after v150: **train 146,087 + 476 = 146,563**;
dev 7,743 + 53 = 7,796; holdouts 23,103 + 124 = 23,227.

MILESTONE: with v150 the ip-under-FourHundredGigE subtree has
IV/SR/TE depth (35 classes; RS deferred to v151). Next
frontiers: RS profiles over these classes (v151), the remaining
deferred protocol-under-FourHundredGigE subtree (ipv6),
the other interface list types, cross-family compositions
tranche 2+, or the held B1 library extension. Blockers
unchanged (B1, VRF_DEF_MUST, NO_RENDERER); reserved pools stay
holdout-only; no training launched by this tranche, $0 spend.
