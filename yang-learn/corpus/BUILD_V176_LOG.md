# Corpus v176 build log — DEPTH tranche 173 (IV + SR/TE, ATM)

Plan: `yang-learn/CORPUS_V176_PLAN.md` (commit f8703d6f8, committed
BEFORE any v176 generation). Built 2026-12-09 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v175 completed the Cellular RS profiles (Cellular
tree at full depth, ninth interface type finished); this tranche
opens the remaining interface list types with ATM — a small slice
(67 candidates, 33 GO in the fresh v176 probe), scoped as the
WHOLE ATM tree in one pass (no protocol subtrees to defer; RS
profiles deferred to v177). This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots.

Generator: `gen_corpus_v176.py` (adapted from gen_corpus_v174.py;
disclosed adaptations in CORPUS_V176_PLAN.md §3: scope
Cellular → the whole ATM tree, NO_GO set replaced with the 34
v176-probe ATM NO-GO classes, class-count assertions 29/17 →
33/15, part names iv_cell/srte_cell → iv_atm/srte_atm, holdout
IP 10.174.0.1 → 10.176.0.1, finalize base-file set extended with
the v174–v175 additions, probe references v174 → v176, RS
deferral v175 → v177, tranche 171 → 173). The adapted generator
was diffed against gen_corpus_v174.py (normalizing the renamed
tokens) before any generation: the only differences are the
intended version/scope/count changes above. The class
derivation was run pre-generation as a confirmation count on
2026-12-09: exactly 33 classes (29 range / 4 enumeration), 15
SR/TE-eligible, 0 PRE_EXCLUDED — identical to the v176 probe GO
list. No generator bring-up fixes were needed; all files passed
py_compile before any generation.

Baseline (counted on disk 2026-12-09, manifest accounting):
train 159,032 / dev 8,759 / holdouts 26,941; coverage 75,154 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v176 (generated FIRST)

Generator: `gen_corpus_v176.py holdout`. Reservations:
ATM name 1/0/24 only, holdout IP 10.176.0.1.

- generated **96 final**: IV 66 / SR 15 / TE 15 (split
  held_out_v176)
- yangson drops: **0** (IV 0, SR/TE 0); prompt-overlap drops 0
- independent verification `verify_v176_holdout.py`: **96
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v176.py`, `verify_v176_holdout.py`,
`verify_v176_iv.py`, `verify_v176_srte.py` and
`verify_v176_common.py` were written after the plan commit
f8703d6f8 and are committed with this batch (same as v20–v175
practice); no v176 generation preceded the plan commit.

## Batch 2 — IV (`iv_atm`)

Generator: `gen_corpus_v176.py iv_atm`. All 33 classes.

- generated **277**; yangson drops **0**; prompt dedupes **0**
- final **277**: splits train 250 / dev 27; verdicts invalid
  124 / valid 153
- independent verification `verify_v176_iv.py`: **277 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE (`srte_atm`)

Generator: `gen_corpus_v176.py srte_atm`. The 15 eligible
classes only.

- generated **120**; yangson drops **0**; prompt dedupes **2**
  → **118 final**: SR 59 / TE 59; splits train 92 / dev 26
  (the 2 dedupes are the small-enum variant collisions: with
  2-member enumerations the v0/v2 variants share a train context
  and an old→new pair, so their prompts coincide — dropped by
  the dedupe gate, never relabeled or padded)
- independent verification `verify_v176_srte.py`: **118
  checked, 0 errors** (first run clean); holdout re-verified
  after the SR/TE batch landed: **96 checked, 0 errors**

## Finalize

- additions: train +342 / dev +53; holdout-v176 96
- corpus total after v176: **train 159,374** / dev 8,812 /
  holdouts 27,037
- coverage (strict, v3_coverage.py): before v176 75,154 raw /
  39,775 normalized → after v176 additions **75,154 raw /
  39,775 normalized** (flat by design — all 848
  /native/interface/ATM leaves were already evidenced by
  the v5–v21 PM breadth; verified directly in the before/after
  coverage files: 848 ATM leaves covered in both, 0 new;
  97.5% of the 77,026 goal)
- manifest: `corpus/manifest_v176_addendum.json`
- git freeze check: no v1–v175 corpus file modified by this
  build (all v176 work in new files)
- MILESTONE: with v176 the ATM tree has IV/SR/TE depth
  over the v176 probe map (all 33 GO classes; the 18
  choice-ancestor / single-member-enum classes have IV depth
  only). Next frontier: RS profiles over the ATM range
  classes (v177), then the remaining non-reserved interface
  list types. Blockers unchanged (B1, VRF_DEF_MUST,
  NO_RENDERER); reserved pools stay holdout-only; training
  held, $0 spend.
