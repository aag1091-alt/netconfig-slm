# Corpus v282 build log — DEPTH tranche 279 (RS, Port-channel-subinterface profiles, second pass)

Plan: `yang-learn/CORPUS_V282_PLAN.md` (commit 9f12b4f6f,
committed BEFORE any v282 generation). Built 2026-12-14 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex
acts as coordinator/reviewer on the Muse Board; generation
never waits on the board. v281 supplied RS over the first 24
selected range classes of the v280 supply; this tranche is the
second RS pass over the next 24 distinct range classes of the
same supply (disjoint from v281's 24 by construction),
following the standard RS shape: 6 train profiles × 4 rules ×
15 questions over 24 distinct leaves, every leaf in exactly 1
train profile, 4 distinct leaves within every profile. This
tranche launches NO training, spends $0, and publishes
nothing to Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v282.py` (adapted from
gen_corpus_v281.py; disclosed adaptations in
CORPUS_V282_PLAN.md §3: version v281 → v282, profile ids
P1031–P1036/P1037/P1038 → P1039–P1044 train / P1045/P1046
holdout, part name rs_pcsub unchanged, the 24 v281 source
paths replaced with the 24 second-pass range-class paths and
the §2 profile design authored for those ranges, finalize
base-file set extended through v281, coverage dir v281cov →
v282cov, tranche 278 → 279, RS precedent lists extended
through v281, finalize blocker text updated for the second
RS pass). The class derivation was re-run pre-generation on
2026-12-14 (derive_v282.py in hidden_files/v282probe/):
exactly 285 classes (238 range / 47 enumeration), 187
SR/TE-eligible, 0 PRE_EXCLUDED, all 24 selected range paths
present in the wide facts with types identical to plan §1,
must/when-free, and present in the v280 records —
ALL_CLASSES_OK True. All files passed py_compile before any
generation.

Baseline (counted on disk 2026-12-14, manifest accounting):
train 202,104 / dev 12,795 / holdouts 40,127; coverage 75,194
raw / 39,780 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v282 (generated FIRST)

Generator: `gen_corpus_v282.py holdout`. Reservations: profiles
P1045/P1046 only.

- generated **120**: RS 120 (P1045 60 / P1046 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v282
- independent verification `verify_v282_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v282.py`, `verify_v282_common.py`,
`verify_v282_holdout.py` and `verify_v282_rs.py` were written
after the plan commit 9f12b4f6f and are committed with this
batch (same as v20–v281 practice); no v282 generation preceded
the plan commit.

## Batch 2 — RS (`rs_pcsub`)

Generator: `gen_corpus_v282.py rs_pcsub`. Profiles
P1039–P1044.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts
  allowed 228 / not_allowed 132
- independent verification `verify_v282_rs.py`: **360 checked,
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

- additions: train +335 / dev +25; holdout-v282 120
- corpus total after v282: **train 202,439** / dev 12,820 /
  holdouts 40,247
- coverage (strict, v3_coverage.py accounting): before v282
  75,194 raw / 39,780 normalized → after v282 additions
  **75,194 raw / 39,780 normalized** (flat — every RS
  rule-target leaf was already evidenced by v280; 97.6% of
  the 77,026 goal). This tranche's gain is RS depth over
  24 further classes, reported as such.
- manifest: `corpus/manifest_v282_addendum.json`
- git freeze check: no v1–v281 corpus file modified by this
  build (all v282 work in new files)
- MILESTONE: with v282 the Port-channel-subinterface tree has
  RS depth over 48 of the 238 v280 range classes cumulatively
  (24 in v281 + 24 here); the other 190 range classes and the
  47 enumeration classes keep their v280 IV/SR/TE depth.
  Next frontier: further RS passes over the remaining range
  classes, then cross-family compositions;
  L2LISP-subinterface / MFR-subinterface remain blocked
  (companion parents are reserved holdout lists).
  Blockers otherwise unchanged (B1, VRF_DEF_MUST,
  NO_RENDERER); reserved pools stay holdout-only; training
  held for this tranche, $0 spend.
