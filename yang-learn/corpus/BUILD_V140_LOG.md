# Corpus v140 build log — DEPTH tranche 137 (IV + SR/TE, ip-under-TwoHundredGigE)

Plan: `yang-learn/CORPUS_V140_PLAN.md` (commit 4cc28ffa, committed
BEFORE any v140 generation). Built 2026-12-07 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v138/v139 completed isis-under-TwoHundredGigE
depth; this tranche takes the third protocol subtree v134
deferred — ip under TwoHundredGigE — mirroring v130's
ip-under-FiftyGigabitEthernet tranche with the list type changed.
RS profiles over these classes are deferred to v141.

Generator: `gen_corpus_v140.py` (adapted from gen_corpus_v130.py;
disclosed adaptations in CORPUS_V140_PLAN.md §3: list type
FiftyGigabitEthernet → TwoHundredGigE in all paths, holdout
IP 10.130.0.1 → 10.140.0.1, part names iv_50ip/srte_50ip →
iv_200ip/srte_200ip, id prefixes vc_130/scen130 → vc_140/scen140,
NO_GO set replaced with the v134/v138 generator's 61-class
TwoHundredGigE set, finalize base-file set extended with
the v130–v139 additions, probe references v124 → v134 with the
TwoHundredGigE probe numbers). The adapted generator was diffed
against gen_corpus_v130.py (normalizing the renamed tokens)
before any generation: the only differences are the intended
version/scope changes. The class derivation was run
pre-generation as a confirmation count on 2026-12-07: exactly 35
classes (35 range / 0 enumeration), 27 SR/TE-eligible,
0 PRE_EXCLUDED — matching the v134 probe and the v130
FiftyGigabitEthernet set; the generator asserts 35 / 27.

Baseline (counted on disk 2026-12-07, manifest accounting):
train 140,611 / dev 7,345 / holdouts 21,499; coverage 75,134 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v140 (generated FIRST)

Generator: `gen_corpus_v140.py holdout`. Reservations:
TwoHundredGigE name 1/0/24 only, holdout IP 10.140.0.1.

- generated **124 final**: IV 70 / SR 27 / TE 27 (split
  held_out_v140)
- yangson drops: **0** (IV 0, SR/TE 0); prompt-overlap drops 0
- independent verification `verify_v140_holdout.py`: **124
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v140.py`, `verify_v140_holdout.py`,
`verify_v140_iv.py`, `verify_v140_srte.py` and
`verify_v140_common.py` were committed with this batch (same as
v20–v139 practice); no v140 generation preceded the plan commit.

## Batch 2 — IV (`iv_200ip`)

Generator: `gen_corpus_v140.py iv_200ip`. All 35 classes.

- generated **313**; yangson drops **0**; prompt dedupes **0**
- final **313**: splits train 286 / dev 27; verdicts invalid
  140 / valid 173
- independent verification `verify_v140_iv.py`: **313 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **124 checked, 0 errors**

## Batch 3 — SR/TE (`srte_200ip`)

Generator: `gen_corpus_v140.py srte_200ip`. The 27 eligible
classes only.

- generated **216**; yangson drops **0**; prompt dedupes **0**
- final **216**: SR 108 / TE 108; splits train 190 / dev 26
- independent verification `verify_v140_srte.py`: **216
  checked, 0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: 0 across all batches
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v141; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize (2026-12-07)

`gen_corpus_v140.py finalize` assembled the IV part (313) and
the SR/TE part (216) into `train_v140_additions.jsonl` (**476**)
and `dev_v140_additions.jsonl` (**53**) and wrote
`manifest_v140_addendum.json`. By family: train = IV 286 /
SR 95 / TE 95; dev = IV 27 / SR 13 / TE 13.

Strict coverage (v3_coverage.py accounting, file set = v139 set
+ v140 train/dev additions): **75,134 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,134 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v139**, as planned: every
ip-under-TwoHundredGigE rule-target leaf was already evidenced
by the earlier interface tranches; the tranche is depth, not
breadth.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v140 (gated in-generator; independently verified by
verify_v140_holdout.py / verify_v140_iv.py /
verify_v140_srte.py, all 0 errors). Git freeze check: the v140
commits (plan 4cc28ffa, batches 78310a57 / e4b9a57f / 020863f7
and this finalize) touch only v140 files — no v1–v139 corpus
file, generator, or the scoped library was modified.

Corpus totals after v140: **train 140,611 + 476 = 141,087**;
dev 7,345 + 53 = 7,398; holdouts 21,499 + 124 = 21,623.

MILESTONE: with v140 the ip-under-TwoHundredGigE subtree has
IV/SR/TE depth (35 classes; RS deferred to v141). Next
frontiers: RS profiles over these classes (v141), the last
deferred protocol-under-TwoHundredGigE subtree (ipv6), the
other interface list types, cross-family compositions
tranche 2+, or the held B1 library extension. Blockers
unchanged (B1, VRF_DEF_MUST, NO_RENDERER); reserved pools stay
holdout-only; training held, $0 spend.
