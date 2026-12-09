# Corpus v168 build log — DEPTH tranche 165 (IV + SR/TE, isis-under-AppGigabitEthernet)

Plan: `yang-learn/CORPUS_V168_PLAN.md` (commit 7ef8e5e90, committed
BEFORE any v168 generation). Built 2026-12-08 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v166/v167 completed ospfv3-under-AppGigabitEthernet
depth; this tranche takes the second protocol subtree v164
deferred — isis under AppGigabitEthernet — mirroring v158's
isis-under-FastEthernet tranche with the list type changed.
RS profiles over these classes are deferred to v169. This
tranche launches NO training, spends $0, and publishes nothing
to Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v168.py` (adapted from gen_corpus_v158.py;
disclosed adaptations in CORPUS_V168_PLAN.md §3: FastEthernet →
AppGigabitEthernet in all paths, scope subtree isis unchanged,
assertions 42 classes / 24 SR/TE-eligible, holdout
IP 10.158.0.1 → 10.168.0.1, part names iv_feisis/srte_feisis →
iv_ageisis/srte_ageisis, NO_GO set replaced with the
AppGigabitEthernet version (the global list-type rename achieves
this; verified identical to the v164/v166 generator's 63-class
set by direct set comparison — symdiff ∅ — and its NO_GO comment
block updated to the v164 wording), finalize base-file set
extended with the v158–v167 additions, probe references
v154 → v164, RS deferral corrected to v169, tranche 155 → 165,
coverage dir v158cov → v168cov). The adapted generator was
diffed against gen_corpus_v158.py before any generation: the
only differences are the intended version/list-type changes
above (one bring-up correction during the diff review: the
finalize base-file tuple was re-checked and holds exactly
93–167 in order). The class derivation was run pre-generation
as a confirmation count on 2026-12-08 (in-memory, no generator
file written before the plan): exactly 42 classes (24 range /
18 enumeration), 24 SR/TE-eligible, 0 PRE_EXCLUDED — matching
the v164 probe and the v158 FastEthernet set; the generator
asserts 42 / 24. All files passed py_compile before any
generation.

Baseline (counted on disk 2026-12-08, manifest accounting):
train 156,349 / dev 8,447 / holdouts 26,073; coverage 75,147 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v168 (generated FIRST)

Generator: `gen_corpus_v168.py holdout`. Reservations:
AppGigabitEthernet name 1/0/24 only, holdout IP 10.168.0.1.

- generated **130 final**: IV 84 / SR 23 / TE 23 (split
  held_out_v168)
- yangson drops: **2** SR/TE records (one scenario pair — the
  isis-lan authentication mode/options class — whose intended
  `after` state yangson rejected — dropped, never relabeled,
  the standing rule); IV drops 0; prompt-overlap drops 0
- independent verification `verify_v168_holdout.py`: **130
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v168.py`, `verify_v168_holdout.py`,
`verify_v168_iv.py`, `verify_v168_srte.py` and
`verify_v168_common.py` were written after the plan commit
7ef8e5e90 and are committed with this batch (same as v20–v167
practice); no v168 generation preceded the plan commit.

## Batch 2 — IV (`iv_ageisis`)

Generator: `gen_corpus_v168.py iv_ageisis`. All 42 classes.

- generated **289**; yangson drops **0**; prompt dedupes **0**
- final **289**: splits train 262 / dev 27; verdicts invalid
  132 / valid 157
- independent verification `verify_v168_iv.py`: **289 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE (`srte_ageisis`)

Generator: `gen_corpus_v168.py srte_ageisis`. The 24 eligible
classes only.

- generated **192**; yangson drops **8** (all `after:invalid` —
  the four variants of the same authentication mode/options
  class whose holdout pair also dropped; intended labels
  yangson disagreed with, dropped never relabeled); prompt
  dedupes **0**
- final **184**: SR 92 / TE 92; splits train 158 / dev 26
- independent verification `verify_v168_srte.py`: **184
  checked, 0 errors** (first run clean); holdout re-verified
  after the train parts landed: **130 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: 10 (2 holdout SR/TE + 8 SR/TE train-part, all
  `after:invalid` intended-label disagreements on the
  authentication mode/options class — dropped, never relabeled)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v169; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize (2026-12-08)

`gen_corpus_v168.py finalize` assembled the IV part (289) and
the SR/TE part (184) into `train_v168_additions.jsonl` (**420**)
and `dev_v168_additions.jsonl` (**53**) and wrote
`manifest_v168_addendum.json`. By family: train = IV 262 /
SR 79 / TE 79; dev = IV 27 / SR 13 / TE 13.

Strict coverage (v3_coverage.py accounting, file set = v167 set
+ v168 train/dev additions): **75,147 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,147 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v167**, as planned: every
isis-under-AppGigabitEthernet leaf in scope was already
direct-evidenced by the v5–v21 interface PM breadth, so this
tranche adds IV/SR/TE depth, not new paths.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v168 (gated in-generator; independently verified by
verify_v168_holdout.py / verify_v168_iv.py /
verify_v168_srte.py, all 0 errors). Git freeze check: the v168
commits (plan 7ef8e5e90, batches a0daa7794 / c58cb508b /
c683f1c74 and this finalize) touch only v168 files — no
v1–v167 corpus file, generator, or the scoped library was
modified. (The tinker-v143 training logs changing in the
working tree belong to the separately launched full-corpus
training run, not to this tranche.)

Corpus totals after v168: **train 156,349 + 420 = 156,769**;
dev 8,447 + 53 = 8,500; holdouts 26,073 + 130 = 26,203.

MILESTONE: with v168 the isis-under-AppGigabitEthernet subtree
has IV/SR/TE depth over the v164 probe map, mirroring v158's
isis-under-FastEthernet. Next frontiers: RS profiles over these
classes (v169), then the remaining deferred
protocol-under-AppGigabitEthernet subtrees (ip, then ipv6), the
other interface list types, cross-family compositions
tranche 2+, or the held B1 library extension. Blockers
unchanged (B1, VRF_DEF_MUST, NO_RENDERER); reserved pools stay
holdout-only; no training launched by this tranche, $0 spend.
