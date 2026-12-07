# Corpus v138 build log — DEPTH tranche 135 (IV + SR/TE, isis-under-TwoHundredGigE)

Plan: `yang-learn/CORPUS_V138_PLAN.md` (commit ca32555c, committed
BEFORE any v138 generation). Built 2026-12-07 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v136/v137 completed ospfv3-under-TwoHundredGigE
depth; this tranche takes the second protocol subtree v134
deferred — isis under TwoHundredGigE — mirroring v128's
isis-under-FiftyGigabitEthernet tranche with the list type changed.
RS profiles over these classes are deferred to v139.

Generator: `gen_corpus_v138.py` (adapted from gen_corpus_v128.py;
disclosed adaptations in CORPUS_V138_PLAN.md §3: list type
FiftyGigabitEthernet → TwoHundredGigE in all paths, holdout
IP 10.128.0.1 → 10.138.0.1, part names iv_50isis/srte_50isis →
iv_200isis/srte_200isis, id prefixes vc_128/scen128 → vc_138/scen138,
NO_GO set replaced with the v134/v136 generator's 61-class
TwoHundredGigE set, finalize base-file set extended with
the v128–v137 additions, probe references v124 → v134 with the
TwoHundredGig probe numbers). The adapted generator was diffed
against gen_corpus_v128.py (normalizing the renamed tokens)
before any generation: the only differences are the intended
version/scope changes. The class derivation was run
pre-generation as a confirmation count on 2026-12-07: exactly 42
classes (24 range / 18 enumeration), 24 SR/TE-eligible,
0 PRE_EXCLUDED — matching the v134 probe and the v128
FiftyGigabitEthernet set; the generator asserts 42 / 24.

Baseline (counted on disk 2026-12-07, manifest accounting):
train 139,860 / dev 7,263 / holdouts 21,249; coverage 75,134 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v138 (generated FIRST)

Generator: `gen_corpus_v138.py holdout`. Reservations:
TwoHundredGigE name 1/0/24 only, holdout IP 10.138.0.1.

- generated **130 final**: IV 84 / SR 23 / TE 23 (split
  held_out_v138)
- yangson drops: **2** SR/TE records (one scenario pair whose
  intended `after` state yangson rejected — dropped, never
  relabeled, the standing rule); IV drops 0; prompt-overlap
  drops 0
- independent verification `verify_v138_holdout.py`: **130
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v138.py`, `verify_v138_holdout.py`,
`verify_v138_iv.py`, `verify_v138_srte.py` and
`verify_v138_common.py` were written after the plan commit
ca32555c and are committed with this batch (same as v20–v137
practice); no v138 generation preceded the plan commit.

## Batch 2 — IV (`iv_200isis`)

Generator: `gen_corpus_v138.py iv_200isis`. All 42 classes.

- generated **289**; yangson drops **0**; prompt dedupes **0**
- final **289**: splits train 258 / dev 31; verdicts invalid
  132 / valid 157
- independent verification `verify_v138_iv.py`: **289 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **130 checked, 0 errors**

## Batch 3 — SR/TE (`srte_200isis`)

Generator: `gen_corpus_v138.py srte_200isis`. The 24 eligible
classes only.

- generated **192**; yangson drops **8** (all `after:invalid` —
  intended labels yangson disagreed with, dropped never
  relabeled); prompt dedupes **0**
- final **184**: SR 92 / TE 92; splits train 158 / dev 26
- independent verification `verify_v138_srte.py`: **184
  checked, 0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: 10 (2 holdout SR/TE + 8 SR/TE train-part, all
  `after:invalid` intended-label disagreements — dropped, never
  relabeled)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v139; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize (2026-12-07)

`gen_corpus_v138.py finalize` assembled the IV part (289) and
the SR/TE part (184) into `train_v138_additions.jsonl` (**416**)
and `dev_v138_additions.jsonl` (**57**) and wrote
`manifest_v138_addendum.json`. By family: train = IV 258 /
SR 79 / TE 79; dev = IV 31 / SR 13 / TE 13.

Strict coverage (v3_coverage.py accounting, file set = v137 set
+ v138 train/dev additions): **75,134 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,134 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v137**, as planned: every
isis-under-TwoHundredGigE rule-target leaf was already evidenced
by v136-era paths / the earlier interface tranches; the tranche
is depth, not breadth.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v138 (gated in-generator; independently verified by
verify_v138_holdout.py / verify_v138_iv.py /
verify_v138_srte.py, all 0 errors). Git freeze check: the v138
commits (plan ca32555c, batches 3e59f0b9 / 99a90cfd / 24e56a88
and this finalize) touch only v138 files — no v1–v137 corpus
file, generator, or the scoped library was modified.

Corpus totals after v138: **train 139,860 + 416 = 140,276**
(crosses 140k); dev 7,263 + 57 = 7,320; holdouts 21,249 + 130 =
21,379.

MILESTONE: with v138 the isis-under-TwoHundredGigE subtree has
IV/SR/TE depth (42 classes; RS deferred to v139). Next
frontiers: RS profiles over these classes (v139), the remaining
deferred protocol-under-TwoHundredGigE subtrees (ip, then ipv6),
the other interface list types, cross-family compositions
tranche 2+, or the held B1 library extension. Blockers
unchanged (B1, VRF_DEF_MUST, NO_RENDERER); reserved pools stay
holdout-only; training held, $0 spend.
