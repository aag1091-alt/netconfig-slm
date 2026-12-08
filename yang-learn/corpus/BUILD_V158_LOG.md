# Corpus v158 build log — DEPTH tranche 155 (IV + SR/TE, isis-under-FastEthernet)

Plan: `yang-learn/CORPUS_V158_PLAN.md` (commit a0eeee19f, committed
BEFORE any v158 generation). Built 2026-12-08 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v156/v157 completed ospfv3-under-FastEthernet
depth; this tranche takes the second protocol subtree v154
deferred — isis under FastEthernet — mirroring v148's
isis-under-FourHundredGigE tranche with the list type changed.
RS profiles over these classes are deferred to v159. This
tranche launches NO training, spends $0, and publishes nothing
to Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v158.py` (adapted from gen_corpus_v156.py;
disclosed adaptations in CORPUS_V158_PLAN.md §3: scope subtree
ospfv3 → isis in all paths, assertions 103 classes /
67 SR/TE-eligible → 42 classes / 24 SR/TE-eligible, holdout
IP 10.156.0.1 → 10.158.0.1, part names iv_feospf/srte_feospf →
iv_feisis/srte_feisis, NO_GO set carried unchanged (the v154
generator's 63-class FastEthernet set), finalize base-file set
extended with the v156–v157 additions, probe/deferral references
updated to the isis scope, RS deferral corrected to v159). The
adapted generator was diffed against gen_corpus_v156.py before
any generation: the only differences are the intended
version/scope/count changes above. The class derivation was run
pre-generation as a confirmation count on 2026-12-08: exactly
42 classes (24 range / 18 enumeration), 24 SR/TE-eligible,
0 PRE_EXCLUDED — matching the v154 probe and the v148
FourHundredGigE set; the generator asserts 42 / 24. No generator
bring-up fixes were needed; all files passed py_compile before
any generation.

Baseline (counted on disk 2026-12-08, manifest accounting):
train 150,847 / dev 8,058 / holdouts 24,465; coverage 75,136 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v158 (generated FIRST)

Generator: `gen_corpus_v158.py holdout`. Reservations:
FastEthernet name 1/0/24 only, holdout IP 10.158.0.1.

- generated **130 final**: IV 84 / SR 23 / TE 23 (split
  held_out_v158)
- yangson drops: **2** SR/TE records (one scenario pair — the
  isis-lan authentication mode/options class — whose intended
  `after` state yangson rejected — dropped, never relabeled,
  the standing rule); IV drops 0; prompt-overlap drops 0
- independent verification `verify_v158_holdout.py`: **130
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v158.py`, `verify_v158_holdout.py`,
`verify_v158_iv.py`, `verify_v158_srte.py` and
`verify_v158_common.py` were written after the plan commit
a0eeee19f and are committed with this batch (same as v20–v157
practice); no v158 generation preceded the plan commit.

## Batch 2 — IV (`iv_feisis`)

Generator: `gen_corpus_v158.py iv_feisis`. All 42 classes.

- generated **289**; yangson drops **0**; prompt dedupes **0**
- final **289**: splits train 263 / dev 26; verdicts invalid
  132 / valid 157
- independent verification `verify_v158_iv.py`: **289 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE (`srte_feisis`)

Generator: `gen_corpus_v158.py srte_feisis`. The 24 eligible
classes only.

- generated **192**; yangson drops **8** (all `after:invalid` —
  the four variants of the same authentication mode/options
  class whose holdout pair also dropped; intended labels
  yangson disagreed with, dropped never relabeled); prompt
  dedupes **0**
- final **184**: SR 92 / TE 92; splits train 158 / dev 26
- independent verification `verify_v158_srte.py`: **184
  checked, 0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: 10 (2 holdout SR/TE + 8 SR/TE train-part, all
  `after:invalid` intended-label disagreements on the
  authentication mode/options class — dropped, never relabeled)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v159; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize (2026-12-08)

`gen_corpus_v158.py finalize` assembled the IV part (289) and
the SR/TE part (184) into `train_v158_additions.jsonl` (**421**)
and `dev_v158_additions.jsonl` (**52**) and wrote
`manifest_v158_addendum.json`. By family: train = IV 263 /
SR 79 / TE 79; dev = IV 26 / SR 13 / TE 13.

Strict coverage (v3_coverage.py accounting, file set = v157 set
+ v158 train/dev additions): **75,136 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,136 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v157**, as planned: every
isis-under-FastEthernet leaf in scope was already
direct-evidenced by the v5–v21 interface PM breadth, so this
tranche adds IV/SR/TE depth, not new paths.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v158 (gated in-generator; independently verified by
verify_v158_holdout.py / verify_v158_iv.py /
verify_v158_srte.py, all 0 errors). Git freeze check: the v158
commits (plan a0eeee19f, batches 3f1404d0f / 7ceaa7290 /
fa766bc02 and this finalize) touch only v158 files — no
v1–v157 corpus file, generator, or the scoped library was
modified. (The tinker-v143 training logs changing in the
working tree belong to the separately launched full-corpus
training run, not to this tranche.)

Corpus totals after v158: **train 150,847 + 421 = 151,268**;
dev 8,058 + 52 = 8,110; holdouts 24,465 + 130 = 24,595.

MILESTONE: with v158 the isis-under-FastEthernet subtree has
IV/SR/TE depth (42 classes; RS deferred to v159). Next
frontiers: RS profiles over these classes (v159), the remaining
deferred protocol-under-FastEthernet subtrees (ip, then ipv6),
the other interface list types, cross-family compositions
tranche 2+, or the held B1 library extension. Blockers
unchanged (B1, VRF_DEF_MUST, NO_RENDERER); reserved pools stay
holdout-only; no training launched by this tranche, $0 spend.
