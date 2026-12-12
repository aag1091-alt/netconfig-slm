# Corpus v247 build log — DEPTH tranche 244 (RS, Serial profiles)

Plan: `yang-learn/CORPUS_V247_PLAN.md` (commit 67f33a8db,
committed BEFORE any v247 generation). Built 2026-12-12 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v246 completed the Serial tree's IV/SR/TE
depth on the v246 probe map and deferred RS to this tranche.
This tranche supplies that RS over 24 of the 26 v246 range
classes (6 train profiles P895–P900, 2 holdout profiles
P901/P902). This tranche launches NO training, spends $0, and
publishes nothing to Hugging Face — its records land in later
snapshots.

Generator: `gen_corpus_v247.py` (adapted from gen_corpus_v243.py;
disclosed adaptations in CORPUS_V247_PLAN.md §3: scope
ucse/interface-native → Serial, version v243 → v247, supply
v242 → v246, profile ids P879–P884/P885/P886 → P895–P900 /
P901/P902, part name rs_ucse → rs_serial, group prefixes
rs243/hrs243 → rs247/hrs247, the 24 Serial source paths and
nouns of plan §1, finalize base-file set extended through v246,
coverage dir v243cov → v247cov, tranche 240 → 244, RS precedent
lists extended through v245, finalize blocker text updated for
the v246 Serial supply (7 NO-GO classes)). The adapted generator
was diffed against gen_corpus_v243.py (normalizing the renamed
tokens) before any generation: the only differences are the
intended version/scope/profile changes above (the three adapted
verifiers diffed identically clean). The class derivation was
re-run pre-generation on 2026-12-12 (derive_out.txt in
hidden_files/v247probe/): exactly 28 classes (26 range / 2
enumeration), ranges identical to plan §1. All files passed
py_compile before any generation.

Baseline (counted on disk 2026-12-12, manifest accounting):
train 189,058 / dev 11,529 / holdouts 36,053; coverage 75,189
raw / 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v247 (generated FIRST)

Generator: `gen_corpus_v247.py holdout`. Reservations:
profiles P901/P902 only.

- generated **120**: RS 120 (P901 60 / P902 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v247
- independent verification `verify_v247_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v247.py`, `verify_v247_common.py`,
`verify_v247_holdout.py` and `verify_v247_rs.py` were written
after the plan commit 67f33a8db and are committed with this
batch (same as v20–v246 practice); no v247 generation preceded
the plan commit.

## Batch 2 — RS (`rs_serial`)

Generator: `gen_corpus_v247.py rs_serial`. Profiles P895–P900.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts
  allowed 182 / not_allowed 178
- independent verification `verify_v247_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  RS part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** across all batches (RS carries
  `validation: {tool: none}` — profile rules, no yangson
  arbitration, per the RS method)
- prompt dedupes: **0** (holdout 0, RS 0)
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV/SR/TE were supplied by v246; PM breadth exhausted at v21;
  PV NO_RENDERER

## Finalize

- additions: train +335 / dev +25; holdout-v247 120
- corpus total after v247: **train 189,393** / dev 11,554 /
  holdouts 36,173
- coverage (strict, v3_coverage.py): before v247 75,189 raw /
  39,775 normalized → after v247 additions **75,189 raw /
  39,775 normalized** (flat — every RS rule-target leaf was
  already evidenced by v246; 97.6% of the 77,026 goal). This
  tranche's gain is RS depth over 24 classes, reported as such.
- manifest: `corpus/manifest_v247_addendum.json`
- git freeze check: no v1–v246 corpus file modified by this
  build (all v247 work in new files)
- MILESTONE: with v247 the Serial tree has full IV/SR/TE/RS
  depth over the v246 probe map — Serial is the nineteenth
  interface type, complete on the current probe map. Next
  frontier: the other remaining non-reserved single-level
  interface list types (vmi, LISP, Multilink, Vif, overlay and
  smaller types), cross-family compositions, or a planned
  companion-state extension for the v235
  Port-channel-subinterface ground. Blockers unchanged (B1,
  VRF_DEF_MUST, NO_RENDERER, PCS_PARENT_MUST); reserved pools
  stay holdout-only; training held, $0 spend.
