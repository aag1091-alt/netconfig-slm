# Corpus v118 build log — DEPTH tranche 115 (IV + SR/TE, isis-under-FortyGigabitEthernet)

Plan: `yang-learn/CORPUS_V118_PLAN.md` (commit 02dd4842, committed
BEFORE any v118 generation). Built 2026-12-06 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v116/v117 completed ospfv3-under-FortyGigabitEthernet
depth; this tranche takes the second protocol subtree v114
deferred — isis under FortyGigabitEthernet — mirroring v108's
isis-under-TenGigabitEthernet tranche with the list type changed.
RS profiles over these classes are deferred to v119.

Generator: `gen_corpus_v118.py` (adapted from gen_corpus_v108.py;
disclosed adaptations in CORPUS_V118_PLAN.md §3: list type
TenGigabitEthernet → FortyGigabitEthernet in all paths, holdout
IP 10.108.0.1 → 10.118.0.1, part names iv_tisis/srte_tisis →
iv_fisis/srte_fisis, id prefixes vc_108/scen108 → vc_118/scen118,
finalize base-file set extended with the v108–v117 additions,
probe references v104 → v114 with the FortyGig probe numbers).
The class derivation was run pre-generation as a confirmation
count on 2026-12-06: exactly 42 classes (24 range / 18
enumeration), 24 SR/TE-eligible, 0 PRE_EXCLUDED — matching the
v114 probe and the v108 TenGigabitEthernet set; the generator
asserts 42 / 24.

Baseline (counted on disk 2026-12-06, manifest accounting):
train 128,881 / dev 6,477 / holdouts 18,037; coverage 75,125 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v118 (generated FIRST)

Generator: `gen_corpus_v118.py holdout`. Reservations:
FortyGigabitEthernet1/0/24 only, holdout IP 10.118.0.1.

- generated **130 final**: IV 84 / SR 23 / TE 23 (split
  held_out_v118)
- yangson drops: **2** SR/TE records (one scenario pair whose
  intended label yangson disagreed with — dropped, never
  relabeled, the standing rule); IV drops 0; prompt-overlap
  drops 0
- independent verification `verify_v118_holdout.py`: **130
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v118.py`, `verify_v118_holdout.py`,
`verify_v118_iv.py`, `verify_v118_srte.py` and
`verify_v118_common.py` were written after the plan commit
02dd4842 and are committed with this batch (same as v20–v117
practice); no v118 generation preceded the plan commit.

## Batch 2 — IV (`iv_fisis`)

Generator: `gen_corpus_v118.py iv_fisis`. All 42 classes.

- generated **289**; yangson drops **0**; prompt dedupes **0**
- final **289**: splits train 263 / dev 26; verdicts invalid
  132 / valid 157
- independent verification `verify_v118_iv.py`: **289 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **130 checked, 0 errors**

## Batch 3 — SR/TE (`srte_fisis`)

Generator: `gen_corpus_v118.py srte_fisis`. The 24 eligible
classes only.

- generated **192**; yangson drops **8** (all `after:invalid` —
  intended labels yangson disagreed with, dropped never
  relabeled); prompt dedupes **0**
- final **184**: SR 92 / TE 92; splits train 158 / dev 26
- independent verification `verify_v118_srte.py`: **184
  checked, 0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: 10 (2 holdout SR/TE + 8 SR/TE train-part, all
  `after:invalid` intended-label disagreements — dropped, never
  relabeled)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v119; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize (2026-12-06)

`gen_corpus_v118.py finalize` assembled the IV part (289) and
the SR/TE part (184) into `train_v118_additions.jsonl` (**421**)
and `dev_v118_additions.jsonl` (**52**) and wrote
`manifest_v118_addendum.json`. By family: train = IV 263 /
SR 79 / TE 79; dev = IV 26 / SR 13 / TE 13.

Strict coverage (v3_coverage.py accounting, file set = v117 set
+ v118 train/dev additions): **75,125 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,125 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v117**, the usual depth
pattern: every isis-under-FortyGig rule-target leaf's canonical
path was already evidenced by the GigabitEthernet /
TenGigabitEthernet isis tranches, so this tranche adds IV/SR/TE
depth, not new paths.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v118 (gated in-generator; independently verified by
verify_v118_holdout.py / verify_v118_iv.py /
verify_v118_srte.py, all 0 errors). Git freeze check: the v118
commits (plan 02dd4842, batches 26c243e9 / bb78b6b4 / 8fc6fc3e
and this finalize) touch only v118 files — no v1–v117 corpus
file, generator, or the scoped library was modified.

Corpus totals after v118: **train 128,881 + 421 = 129,302**;
dev 6,477 + 52 = 6,529; holdouts 18,037 + 130 = 18,167.

MILESTONE: with v118 the isis-under-FortyGigabitEthernet subtree
has IV/SR/TE depth (42 classes; RS deferred to v119, mirroring
v108/v109's isis-under-TenGigabitEthernet). Next frontiers: RS
profiles over these classes (v119), the remaining deferred
protocol-under-FortyGig subtrees (ip, then ipv6), the other
interface list types, cross-family compositions tranche 2+, or
the held B1 library extension. Blockers unchanged (B1,
VRF_DEF_MUST, NO_RENDERER); reserved pools stay holdout-only;
training held, $0 spend.
