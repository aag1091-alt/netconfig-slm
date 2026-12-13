# Corpus v255 build log — DEPTH tranche 252 (RS, LISP isis profiles)

Plan: `yang-learn/CORPUS_V255_PLAN.md` (committed BEFORE any v255
generation). Built 2026-12-13 by the hourly self-check
(netconfig-dataset-hourly-progress) under Avinash's standing
direction as clarified 2026-12-02: dataset generation runs freely;
the ONLY thing held is model TRAINING ($0 spend, no paid jobs, no
Hugging Face publishing). Codex acts as coordinator/reviewer on
the Muse Board; generation never waits on the board. v254
completed the LISP isis IV/SR/TE depth and deferred RS to this
tranche. This tranche supplies RS over all 24 range classes of
the v254 supply, leaf-disjoint across the six train profiles.
This tranche launches NO training, spends $0, and publishes
nothing to Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v255.py` (adapted from
gen_corpus_v253.py; disclosed adaptations in
CORPUS_V255_PLAN.md §3: scope LISP interface-native → LISP isis,
version v253 → v255, supply v252 → v254, profile ids
P919–P924/P925/P926 → P927–P932 train / P933/P934 holdout, part
name rs_lisp → rs_lispisis, path/noun table extended from the
9 LISP interface-native leaves to the 24 LISP isis range leaves,
profiles re-authored standalone-only (the v251 pattern),
finalize base-file set extended through v254, coverage dir
v253cov → v255cov, tranche 250 → 252). The adapted generator
was diffed against gen_corpus_v253.py (normalizing the renamed
tokens) before any generation: the only differences are the
intended version/scope/profile changes above (the three adapted
verifiers diffed identically clean in kind). The class
derivation was re-run pre-generation on 2026-12-13
(derive_v255.py + derive_out.txt in hidden_files/v255probe/):
exactly 42 classes (24 range / 18 enumeration), 24 eligible, 0
PRE_EXCLUDED — matching the v254 probe. All files passed
py_compile before any generation.

Baseline (counted on disk 2026-12-13, manifest accounting):
train 192,268 / dev 11,819 / holdouts 37,039; coverage 75,189
raw / 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v255 (generated FIRST)

Generator: `gen_corpus_v255.py holdout`. Reservations: profiles
P933/P934 only.

- generated **120**: RS 120 (P933 60 / P934 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v255
- independent verification `verify_v255_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v255.py`, `verify_v255_common.py`,
`verify_v255_holdout.py` and `verify_v255_rs.py` were written
after the plan commit eaa0a79 and are committed with this batch
(same as v20–v254 practice); no v255 generation preceded the
plan commit.

## Batch 2 — RS (`rs_lispisis`)

Generator: `gen_corpus_v255.py rs_lispisis`. Profiles
P927–P932 over all 24 range classes, leaf-disjoint.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts
  allowed 232 / not_allowed 128
- independent verification `verify_v255_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** (RS records carry no yangson arbitration;
  base ranges are pyang facts from the v254 classes() table)
- prompt dedupes: **0** (holdout 0, RS 0)
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche — RS
  only; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +335 / dev +25; holdout-v255 120
- corpus total after v255: **train 192,603** / dev 11,844 /
  holdouts 37,159
- coverage (strict, v3_coverage.py): before v255 75,189 raw /
  39,775 normalized → after v255 additions **75,189 raw /
  39,775 normalized** (flat — every RS rule-target leaf was
  already evidenced by v254; 97.6% of the 77,026 goal). This
  tranche's gain is RS depth over 24 classes, reported as such.
- manifest: `corpus/manifest_v255_addendum.json`
- git freeze check: no v1–v254 corpus file modified by this
  build (all v255 work in new files)
- MILESTONE: with v255 the LISP isis ground has full
  IV/SR/TE/RS depth over the v252 probe map (42 GO classes, RS
  over all 24 range leaves). Next frontier: the deferred LISP
  ipv6 subtree (3 GO classes) in its own IV/SR/TE + RS
  tranches; then Multilink, Vif, overlay and smaller types.
  Blockers unchanged (B1, VRF_DEF_MUST, NO_RENDERER,
  PCS_PARENT_MUST); reserved pools stay holdout-only;
  training held, $0 spend.
