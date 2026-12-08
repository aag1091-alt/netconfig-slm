# Corpus v152 build log — DEPTH tranche 149 (IV + SR/TE, ipv6-under-FourHundredGigE)

Plan: `yang-learn/CORPUS_V152_PLAN.md` (commit 594be098, committed
BEFORE any v152 generation). Built 2026-12-08 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v146/v147 completed ospfv3-under-FourHundredGigE
depth, v148/v149 completed isis-under-FourHundredGigE depth and
v150/v151 completed ip-under-FourHundredGigE depth; this tranche
takes the fourth and last protocol subtree v144 deferred — ipv6
under FourHundredGigE — mirroring v142's ipv6-under-
TwoHundredGigE tranche with the list type changed. RS profiles
over these classes are deferred to v153. The full-corpus training
run on the corrected v143 snapshot was launched at Avinash's word
on 2026-12-07 and proceeds separately; this tranche launches NO
training, spends $0, and publishes nothing to Hugging Face — its
records land in later snapshots.

Generator: `gen_corpus_v152.py` (adapted from gen_corpus_v142.py;
disclosed adaptations in CORPUS_V152_PLAN.md §3: list type
TwoHundredGigE → FourHundredGigE in all paths, v142 → v152,
tranche 139 → 149, holdout IP 10.142.0.1 → 10.152.0.1, part names
iv_200ipv6/srte_200ipv6 → iv_400ipv6/srte_400ipv6, id prefixes
vc_142/scen142 → vc_152/scen152, NO_GO set carried with the
FourHundredGigE rename (verified equal to the v150 generator's
61-class FourHundredGigE set), finalize base-file set extended
with the v142–v151 additions, probe references v134 → v144 with
the FourHundredGig probe numbers, RS deferral v143 → v153,
assertions UNCHANGED at 12 classes / 11 SR-TE-eligible). The
adapted generator was diffed against gen_corpus_v142.py
(normalizing the renamed tokens) before any generation: the only
difference is the intended finalize base-file tuple extension
plus the renamed tokens above. The class derivation was run
pre-generation as a confirmation count on 2026-12-08: exactly
12 classes (10 range / 2 enumeration), 11 SR/TE-eligible,
0 PRE_EXCLUDED — matching the v144 probe and the v142
TwoHundredGigE set after list-type normalization. No generator
bring-up fixes were needed; all files passed py_compile before
any generation. (One operational note: the first IV invocation
was interrupted by a service restart before any part file was
written — disk check confirmed no parts_v152 existed — and the
batch was re-run cleanly; no partial records were produced or
kept.)

Baseline (counted on disk 2026-12-08, manifest accounting):
train 146,898 / dev 7,821 / holdouts 23,347; coverage 75,134 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v152 (generated FIRST)

Generator: `gen_corpus_v152.py holdout`. Reservations:
FourHundredGigE name 1/0/24 only, holdout IP 10.152.0.1.

- generated **46 final**: IV 24 / SR 11 / TE 11 (split
  held_out_v152)
- yangson drops: **0**; prompt-overlap drops 0
- independent verification `verify_v152_holdout.py`: **46
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v152.py`, `verify_v152_holdout.py`,
`verify_v152_iv.py`, `verify_v152_srte.py` and
`verify_v152_common.py` were written after the plan commit
594be098 and are committed with this batch (same as v20–v151
practice); no v152 generation preceded the plan commit.

## Batch 2 — IV (`iv_400ipv6`)

Generator: `gen_corpus_v152.py iv_400ipv6`. All 12 classes.

- generated **98**; yangson drops **0**; prompt dedupes **0**
- final **98**: splits train 71 / dev 27; verdicts invalid
  44 / valid 54
- independent verification `verify_v152_iv.py`: **98 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **46 checked, 0 errors**

## Batch 3 — SR/TE (`srte_400ipv6`)

Generator: `gen_corpus_v152.py srte_400ipv6`. The 11 eligible
classes only.

- generated **88**; yangson drops **0**; prompt dedupes **0**
- final **88**: SR 44 / TE 44; splits train 62 / dev 26
- independent verification `verify_v152_srte.py`: **88
  checked, 0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: 0 across all batches
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v153; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize (2026-12-08)

`gen_corpus_v152.py finalize` assembled the IV part (98) and
the SR/TE part (88) into `train_v152_additions.jsonl` (**133**)
and `dev_v152_additions.jsonl` (**53**) and wrote
`manifest_v152_addendum.json`. By family: train = IV 71 /
SR 31 / TE 31; dev = IV 27 / SR 13 / TE 13.

Strict coverage (v3_coverage.py accounting, file set = v151 set
+ v152 train/dev additions): **75,134 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,134 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v151**, as planned: every
ipv6-under-FourHundredGigE leaf in scope was already
direct-evidenced by the v5–v21 interface PM breadth, so this
tranche adds IV/SR/TE depth, not new paths.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v152 (gated in-generator; independently verified by
verify_v152_holdout.py / verify_v152_iv.py /
verify_v152_srte.py, all 0 errors). Git freeze check: the v152
commits (plan 594be098, batches eb31d303 / 10999b1e / 494c6c9f
and this finalize) touch only v152 files — no v1–v151 corpus
file, generator, or the scoped library was modified. (The
tinker-v143 training logs changing in the working tree belong
to the separately launched full-corpus training run, not to
this tranche.)

Corpus totals after v152: **train 146,898 + 133 = 147,031**;
dev 7,821 + 53 = 7,874; holdouts 23,347 + 46 = 23,393.

MILESTONE: with v152 the ipv6-under-FourHundredGigE subtree has
IV/SR/TE depth (12 classes) and every protocol subtree deferred
in v144 is now built except its RS pass (v153). Next frontiers:
RS profiles over the ipv6-under-FourHundredGigE range leaves
(v153 — with it the FourHundredGigE interface-type map reaches
full depth), the other interface list types, cross-family
compositions tranche 2+, or the held B1 library extension.
Blockers unchanged (B1, VRF_DEF_MUST, NO_RENDERER); reserved
pools stay holdout-only; no training launched by this tranche,
$0 spend.
