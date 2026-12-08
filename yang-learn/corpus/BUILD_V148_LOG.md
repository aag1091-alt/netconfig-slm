# Corpus v148 build log — DEPTH tranche 145 (IV + SR/TE, isis-under-FourHundredGigE)

Plan: `yang-learn/CORPUS_V148_PLAN.md` (commit 96862b4c, committed
BEFORE any v148 generation). Built 2026-12-08 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v146/v147 completed ospfv3-under-FourHundredGigE
depth; this tranche takes the second protocol subtree v144
deferred — isis under FourHundredGigE — mirroring v138's
isis-under-TwoHundredGigE tranche with the list type changed.
RS profiles over these classes are deferred to v149. The
full-corpus training run on the corrected v143 snapshot was
launched at Avinash's word on 2026-12-07 and proceeds separately;
this tranche launches NO training, spends $0, and publishes
nothing to Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v148.py` (adapted from gen_corpus_v138.py;
disclosed adaptations in CORPUS_V148_PLAN.md §3: list type
TwoHundredGigE → FourHundredGigE in all paths, holdout
IP 10.138.0.1 → 10.148.0.1, part names iv_200isis/srte_200isis →
iv_400isis/srte_400isis, id prefixes vc_138/scen138 → vc_148/scen148,
NO_GO set carried with the FourHundredGigE rename (the v144
generator's 61-class set), finalize base-file set extended with
the v138–v147 additions and the v138 list's 138-in-place-of-128
slip corrected to the sequential list, probe references v134 →
v144 with the FourHundredGig probe numbers). The adapted generator
was diffed against gen_corpus_v138.py (normalizing the renamed
tokens) before any generation: the only differences are the
intended version/scope changes above. The class derivation was
run pre-generation as a confirmation count on 2026-12-08: exactly
42 classes (24 range / 18 enumeration), 24 SR/TE-eligible,
0 PRE_EXCLUDED — matching the v144 probe and the v138
TwoHundredGigE set; the generator asserts 42 / 24. No generator
bring-up fixes were needed; all files passed py_compile before
any generation.

Baseline (counted on disk 2026-12-08, manifest accounting):
train 145,336 / dev 7,661 / holdouts 22,853; coverage 75,134 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v148 (generated FIRST)

Generator: `gen_corpus_v148.py holdout`. Reservations:
FourHundredGigE name 1/0/24 only, holdout IP 10.148.0.1.

- generated **130 final**: IV 84 / SR 23 / TE 23 (split
  held_out_v148)
- yangson drops: **2** SR/TE records (one scenario pair whose
  intended `after` state yangson rejected — dropped, never
  relabeled, the standing rule); IV drops 0; prompt-overlap
  drops 0
- independent verification `verify_v148_holdout.py`: **130
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v148.py`, `verify_v148_holdout.py`,
`verify_v148_iv.py`, `verify_v148_srte.py` and
`verify_v148_common.py` were written after the plan commit
96862b4c and are committed with this batch (same as v20–v147
practice); no v148 generation preceded the plan commit.

## Batch 2 — IV (`iv_400isis`)

Generator: `gen_corpus_v148.py iv_400isis`. All 42 classes.

- generated **289**; yangson drops **0**; prompt dedupes **0**
- final **289**: splits train 258 / dev 31; verdicts invalid
  132 / valid 157
- independent verification `verify_v148_iv.py`: **289 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **130 checked, 0 errors**

## Batch 3 — SR/TE (`srte_400isis`)

Generator: `gen_corpus_v148.py srte_400isis`. The 24 eligible
classes only.

- generated **192**; yangson drops **8** (all `after:invalid` —
  intended labels yangson disagreed with, dropped never
  relabeled); prompt dedupes **0**
- final **184**: SR 92 / TE 92; splits train 158 / dev 26
- independent verification `verify_v148_srte.py`: **184
  checked, 0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: 10 (2 holdout SR/TE + 8 SR/TE train-part, all
  `after:invalid` intended-label disagreements — dropped, never
  relabeled)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v149; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize (2026-12-08)

`gen_corpus_v148.py finalize` assembled the IV part (289) and
the SR/TE part (184) into `train_v148_additions.jsonl` (**416**)
and `dev_v148_additions.jsonl` (**57**) and wrote
`manifest_v148_addendum.json`. By family: train = IV 258 /
SR 79 / TE 79; dev = IV 31 / SR 13 / TE 13.

Strict coverage (v3_coverage.py accounting, file set = v147 set
+ v148 train/dev additions): **75,134 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,134 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v147**, as planned: every
isis-under-FourHundredGigE leaf in scope was already
direct-evidenced by the v5–v21 interface PM breadth, so this
tranche adds IV/SR/TE depth, not new paths.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v148 (gated in-generator; independently verified by
verify_v148_holdout.py / verify_v148_iv.py /
verify_v148_srte.py, all 0 errors). Git freeze check: the v148
commits (plan 96862b4c, batches 87707fb4 / b904f49c / 7756a6f2
and this finalize) touch only v148 files — no v1–v147 corpus
file, generator, or the scoped library was modified. (The
tinker-v143 training logs changing in the working tree belong
to the separately launched full-corpus training run, not to
this tranche.)

Corpus totals after v148: **train 145,336 + 416 = 145,752**;
dev 7,661 + 57 = 7,718; holdouts 22,853 + 130 = 22,983.

MILESTONE: with v148 the isis-under-FourHundredGigE subtree has
IV/SR/TE depth (42 classes; RS deferred to v149). Next
frontiers: RS profiles over these classes (v149), the remaining
deferred protocol-under-FourHundredGigE subtrees (ip, then ipv6),
the other interface list types, cross-family compositions
tranche 2+, or the held B1 library extension. Blockers
unchanged (B1, VRF_DEF_MUST, NO_RENDERER); reserved pools stay
holdout-only; no training launched by this tranche, $0 spend.
