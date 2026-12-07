# Corpus v128 build log — DEPTH tranche 125 (IV + SR/TE, isis-under-FiftyGigabitEthernet)

Plan: `yang-learn/CORPUS_V128_PLAN.md` (commit e1da26a5, committed
BEFORE any v128 generation). Built 2026-12-07 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v126/v127 completed ospfv3-under-FiftyGigabitEthernet
depth; this tranche takes the second protocol subtree v124
deferred — isis under FiftyGigabitEthernet — mirroring v118's
isis-under-FortyGigabitEthernet tranche with the list type changed.
RS profiles over these classes are deferred to v129.

Generator: `gen_corpus_v128.py` (adapted from gen_corpus_v118.py;
disclosed adaptations in CORPUS_V128_PLAN.md §3: list type
FortyGigabitEthernet → FiftyGigabitEthernet in all paths, holdout
IP 10.118.0.1 → 10.128.0.1, part names iv_fisis/srte_fisis →
iv_50isis/srte_50isis, id prefixes vc_118/scen118 → vc_128/scen128,
NO_GO set replaced with the v124 generator's 62-class
FiftyGigabitEthernet set, finalize base-file set extended with
the v118–v127 additions, probe references v114 → v124 with the
FiftyGig probe numbers). The class derivation was run
pre-generation as a confirmation count on 2026-12-07: exactly 42
classes (24 range / 18 enumeration), 24 SR/TE-eligible,
0 PRE_EXCLUDED — matching the v124 probe and the v118
FortyGigabitEthernet set; the generator asserts 42 / 24.

Baseline (counted on disk 2026-12-07, manifest accounting):
train 134,383 / dev 6,866 / holdouts 19,645; coverage 75,134 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v128 (generated FIRST)

Generator: `gen_corpus_v128.py holdout`. Reservations:
FiftyGigabitEthernet1/0/24 only, holdout IP 10.128.0.1.

- generated **130 final**: IV 84 / SR 23 / TE 23 (split
  held_out_v128)
- yangson drops: **2** SR/TE records (one scenario pair whose
  intended label yangson disagreed with — dropped, never
  relabeled, the standing rule); IV drops 0; prompt-overlap
  drops 0
- independent verification `verify_v128_holdout.py`: **130
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v128.py`, `verify_v128_holdout.py`,
`verify_v128_iv.py`, `verify_v128_srte.py` and
`verify_v128_common.py` were written after the plan commit
e1da26a5 and are committed with this batch (same as v20–v127
practice); no v128 generation preceded the plan commit.

## Batch 2 — IV (`iv_50isis`)

Generator: `gen_corpus_v128.py iv_50isis`. All 42 classes.

- generated **289**; yangson drops **0**; prompt dedupes **0**
- final **289**: splits train 262 / dev 27; verdicts invalid
  132 / valid 157
- independent verification `verify_v128_iv.py`: **289 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **130 checked, 0 errors**

## Batch 3 — SR/TE (`srte_50isis`)

Generator: `gen_corpus_v128.py srte_50isis`. The 24 eligible
classes only.

- generated **192**; yangson drops **8** (all `after:invalid` —
  intended labels yangson disagreed with, dropped never
  relabeled); prompt dedupes **0**
- final **184**: SR 92 / TE 92; splits train 158 / dev 26
- independent verification `verify_v128_srte.py`: **184
  checked, 0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: 10 (2 holdout SR/TE + 8 SR/TE train-part, all
  `after:invalid` intended-label disagreements — dropped, never
  relabeled)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v129; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize (2026-12-07)

`gen_corpus_v128.py finalize` assembled the IV part (289) and
the SR/TE part (184) into `train_v128_additions.jsonl` (**420**)
and `dev_v128_additions.jsonl` (**53**) and wrote
`manifest_v128_addendum.json`. By family: train = IV 262 /
SR 79 / TE 79; dev = IV 27 / SR 13 / TE 13.

Strict coverage (v3_coverage.py accounting, file set = v127 set
+ v128 train/dev additions): **75,134 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,134 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v127**, the usual depth
pattern: every isis-under-FiftyGig rule-target leaf's canonical
path was already evidenced by the GigabitEthernet /
TenGigabitEthernet / FortyGigabitEthernet isis tranches, so this
tranche adds IV/SR/TE depth, not new paths.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v128 (gated in-generator; independently verified by
verify_v128_holdout.py / verify_v128_iv.py /
verify_v128_srte.py, all 0 errors). Git freeze check: the v128
commits (plan e1da26a5, batches 72d8c1e5 / 425a4b8b / cf758862
and this finalize) touch only v128 files — no v1–v127 corpus
file, generator, or the scoped library was modified.

Corpus totals after v128: **train 134,383 + 420 = 134,803**;
dev 6,866 + 53 = 6,919; holdouts 19,645 + 130 = 19,775.

MILESTONE: with v128 the isis-under-FiftyGigabitEthernet subtree
has IV/SR/TE depth (42 classes; RS deferred to v129, mirroring
v118/v119's isis-under-FortyGigabitEthernet). Next frontiers: RS
profiles over these classes (v129), the remaining deferred
protocol-under-FiftyGig subtrees (ip, then ipv6), the other
interface list types, cross-family compositions tranche 2+, or
the held B1 library extension. Blockers unchanged (B1,
VRF_DEF_MUST, NO_RENDERER); reserved pools stay holdout-only;
training held, $0 spend.
