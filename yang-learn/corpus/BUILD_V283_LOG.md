# Corpus v283 build log — DEPTH tranche 280 (RS, Port-channel-subinterface profiles, third pass)

Plan: `yang-learn/CORPUS_V283_PLAN.md` (commit 6af3b200f,
committed BEFORE any v283 generation). Built 2026-12-14 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex
acts as coordinator/reviewer on the Muse Board; generation
never waits on the board. v281 supplied RS over the first 24
selected range classes of the v280 supply and v282 over the
next 24; this tranche is the third RS pass over the next 24
distinct range classes of the same supply (disjoint from
v281's and v282's 48 by construction), following the standard
RS shape: 6 train profiles × 4 rules × 15 questions over 24
distinct leaves, every leaf in exactly 1 train profile, 4
distinct leaves within every profile. Selection for this pass
relaxed the width floor from ≥20 to ≥6 (disclosed in plan §1),
admitting 5 narrow classes. This tranche launches NO
training, spends $0, and publishes nothing to Hugging Face —
its records land in later snapshots.

Generator: `gen_corpus_v283.py` (adapted from
gen_corpus_v282.py; disclosed adaptations in
CORPUS_V283_PLAN.md §3: version v282 → v283, profile ids
P1039–P1044/P1045/P1046 → P1047–P1052 train / P1053/P1054
holdout, part name rs_pcsub unchanged, the 24 v282 source
paths replaced with the 24 third-pass range-class paths and
the §2 profile design authored for those ranges, finalize
base-file set extended through v282, coverage dir v282cov →
v283cov, tranche 279 → 280, RS precedent lists extended
through v282, finalize blocker text updated for the third
RS pass, and the multiple-of question-value helper capped at
the leaf's range maximum and cycled for the narrow classes).
The class derivation was re-run pre-generation on
2026-12-14 (derive_v283.py in hidden_files/v283probe/):
exactly 285 classes (238 range / 47 enumeration), 187
SR/TE-eligible, 0 PRE_EXCLUDED, all 24 selected range paths
present in the wide facts with types identical to plan §1,
must/when-free, and present in the v280 records —
ALL_CLASSES_OK True. All files passed py_compile before any
generation.

Baseline (counted on disk 2026-12-14, manifest accounting):
train 202,439 / dev 12,820 / holdouts 40,247; coverage 75,194
raw / 39,780 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v283 (generated FIRST)

Generator: `gen_corpus_v283.py holdout`. Reservations: profiles
P1053/P1054 only.

- generated **120**: RS 120 (P1053 60 / P1054 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v283
- independent verification `verify_v283_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v283.py`, `verify_v283_common.py`,
`verify_v283_holdout.py` and `verify_v283_rs.py` were written
after the plan commit 6af3b200f and are committed with this
batch (same as v20–v282 practice); no v283 generation preceded
the plan commit.

## Batch 2 — RS (`rs_pcsub`)

Generator: `gen_corpus_v283.py rs_pcsub`. Profiles
P1047–P1052.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts
  allowed 228 / not_allowed 132
- independent verification `verify_v283_rs.py`: **360 checked,
  0 errors** (first run clean)
- holdout re-verified after the train part landed:
  **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** (RS records carry no yangson arbitration;
  base ranges are pyang facts from the v280 classes() table)
- prompt dedupes: **0** (holdout 0, RS 0)
- relabels: 0; padding: none
- IV / SR/TE / PM / PV: not generated in this tranche — RS
  only; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +335 / dev +25; holdout-v283 120
- corpus total after v283: **train 202,774** / dev 12,845 /
  holdouts 40,367
- coverage (strict, v3_coverage.py accounting): before v283
  75,194 raw / 39,780 normalized → after v283 additions
  **75,194 raw / 39,780 normalized** (flat — every RS
  rule-target leaf was already evidenced by v280; 97.6% of
  the 77,026 goal). This tranche's gain is RS depth over
  24 further classes, reported as such.
- manifest: `corpus/manifest_v283_addendum.json`
- git freeze check: no v1–v282 corpus file modified by this
  build (all v283 work in new files)
- MILESTONE: with v283 the Port-channel-subinterface tree has
  RS depth over 72 of the 238 v280 range classes cumulatively
  (24 in v281 + 24 in v282 + 24 here); the other 166 range
  classes and the 47 enumeration classes keep their v280
  IV/SR/TE depth. The remaining range classes are digit-noun
  or multi-range classes, which need a fresh methodology
  call; then cross-family compositions;
  L2LISP-subinterface / MFR-subinterface remain blocked
  (companion parents are reserved holdout lists).
  Blockers otherwise unchanged (B1, VRF_DEF_MUST,
  NO_RENDERER); reserved pools stay holdout-only; training
  held for this tranche, $0 spend.
