# Corpus v160 build log — DEPTH tranche 157 (IV + SR/TE, ip-under-FastEthernet)

Plan: `yang-learn/CORPUS_V160_PLAN.md` (commit cddd8b627, committed
BEFORE any v160 generation). Built 2026-12-08 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v158/v159 completed isis-under-FastEthernet
depth; this tranche takes the third protocol subtree v154
deferred — ip under FastEthernet — mirroring v150's
ip-under-FourHundredGigE tranche with the list type changed.
RS profiles over these classes are deferred to v161. This
tranche launches NO training, spends $0, and publishes nothing
to Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v160.py` (adapted from gen_corpus_v158.py;
disclosed adaptations in CORPUS_V160_PLAN.md §3: scope subtree
isis → ip in all paths, assertions 42 classes /
24 SR/TE-eligible → 35 classes / 27 SR/TE-eligible, holdout
IP 10.158.0.1 → 10.160.0.1, part names iv_feisis/srte_feisis →
iv_feip/srte_feip, NO_GO set carried unchanged (the v154
generator's 63-class FastEthernet set), finalize base-file set
extended with the v158–v159 additions, probe/deferral references
updated to the ip scope, RS deferral corrected to v161). The
adapted generator was diffed against gen_corpus_v158.py
(normalizing the renamed tokens) before any generation: the only
differences are the intended version/scope/count changes above.
The class derivation was run pre-generation as a confirmation
count on 2026-12-08: exactly 35 classes (35 range /
0 enumeration), 27 SR/TE-eligible, 0 PRE_EXCLUDED — matching the
v154 probe and the v150 FourHundredGigE set; the generator
asserts 35 / 27. No generator bring-up fixes were needed; all
files passed py_compile before any generation.

Baseline (counted on disk 2026-12-08, manifest accounting):
train 151,603 / dev 8,135 / holdouts 24,715; coverage 75,136 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v160 (generated FIRST)

Generator: `gen_corpus_v160.py holdout`. Reservations:
FastEthernet name 1/0/24 only, holdout IP 10.160.0.1.

- generated **124 final**: IV 70 / SR 27 / TE 27 (split
  held_out_v160)
- yangson drops: **0**; prompt-overlap drops 0
- independent verification `verify_v160_holdout.py`: **124
  checked, 0 errors** (first run clean; re-verified after the
  SR/TE batch landed: 124 checked, 0 errors)

Note: `gen_corpus_v160.py`, `verify_v160_holdout.py`,
`verify_v160_iv.py`, `verify_v160_srte.py` and
`verify_v160_common.py` were written after the plan commit
cddd8b627 and are committed with this batch (same as v20–v159
practice); no v160 generation preceded the plan commit.

## Batch 2 — IV (`iv_feip`)

Generator: `gen_corpus_v160.py iv_feip`. All 35 classes.

- generated **313**; yangson drops **0**; prompt dedupes **0**
- final **313**: splits train 286 / dev 27; verdicts invalid
  140 / valid 173
- independent verification `verify_v160_iv.py`: **313 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE (`srte_feip`)

Generator: `gen_corpus_v160.py srte_feip`. The 27 eligible
classes only.

- generated **216**; yangson drops **0**; prompt dedupes **0**
- final **216**: SR 108 / TE 108; splits train 190 / dev 26
- independent verification `verify_v160_srte.py`: **216
  checked, 0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: 0 across all batches
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v161; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize (2026-12-08)

`gen_corpus_v160.py finalize` assembled the IV part (313) and
the SR/TE part (216) into `train_v160_additions.jsonl` (**476**)
and `dev_v160_additions.jsonl` (**53**) and wrote
`manifest_v160_addendum.json`. By family: train = IV 286 /
SR 95 / TE 95; dev = IV 27 / SR 13 / TE 13.

Strict coverage (v3_coverage.py accounting, file set = v159 set
+ v160 train/dev additions): **75,136 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,136 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v159**, as planned: every
ip-under-FastEthernet leaf in scope was already
direct-evidenced by the v5–v21 interface PM breadth, so this
tranche adds IV/SR/TE depth, not new paths.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v160 (gated in-generator; independently verified by
verify_v160_holdout.py / verify_v160_iv.py /
verify_v160_srte.py, all 0 errors). Git freeze check: the v160
commits (plan cddd8b627, batches 996c60ca9 / 611f58502 /
ea1a3e46d and this finalize) touch only v160 files — no
v1–v159 corpus file, generator, or the scoped library was
modified. (The tinker-v143 training logs changing in the
working tree belong to the separately launched full-corpus
training run, not to this tranche.)

Corpus totals after v160: **train 151,603 + 476 = 152,079**;
dev 8,135 + 53 = 8,188; holdouts 24,715 + 124 = 24,839.

MILESTONE: with v160 the ip-under-FastEthernet subtree has
IV/SR/TE depth (35 classes; RS deferred to v161). Next
frontiers: RS profiles over these classes (v161), the remaining
deferred protocol-under-FastEthernet subtree (ipv6), the other
interface list types, cross-family compositions tranche 2+, or
the held B1 library extension. Blockers unchanged (B1,
VRF_DEF_MUST, NO_RENDERER); reserved pools stay holdout-only;
no training launched by this tranche, $0 spend.
