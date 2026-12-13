# Corpus v249 build log — DEPTH tranche 246 (RS, vmi profiles)

Plan: `yang-learn/CORPUS_V249_PLAN.md` (commit 0ef95696a,
committed BEFORE any v249 generation). Built 2026-12-12 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v248 completed the vmi interface-native
IV depth on the v248 probe map (SR/TE empty by construction)
and deferred RS to this tranche. This tranche supplies that RS
over all 6 v248 range classes (6 train profiles P903–P908, 2
holdout profiles P909/P910). This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots.

Generator: `gen_corpus_v249.py` (adapted from gen_corpus_v179.py;
disclosed adaptations in CORPUS_V249_PLAN.md §3: scope
Dialer → vmi, version v179 → v249, supply v178 → v248, profile
ids P631–P636/P637/P638 → P903–P908 / P909/P910, part name
rs_dialer → rs_vmi, finalize base-file set extended through
v248, coverage dir v179cov → v249cov, tranche 176 → 246, RS
precedent lists extended through v247, finalize blocker text
updated for the v248 probe (4 NO-GO classes) plus the
PCS_PARENT_MUST blocker carried since v235). The adapted
generator was diffed against gen_corpus_v179.py (normalizing
the renamed tokens) before any generation: the only differences
are the intended version/scope/profile changes above (the three
adapted verifiers diffed identically clean in kind). The class
derivation was re-run pre-generation on 2026-12-12
(derive_out.txt in hidden_files/v249probe/): exactly 6 classes
(6 range / 0 enumeration), ranges identical to plan §1. All
files passed py_compile before any generation.

Baseline (counted on disk 2026-12-12, manifest accounting):
train 189,420 / dev 11,581 / holdouts 36,185; coverage 75,189
raw / 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v249 (generated FIRST)

Generator: `gen_corpus_v249.py holdout`. Reservations:
profiles P909/P910 only.

- generated **120**: RS 120 (P909 60 / P910 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v249
- independent verification `verify_v249_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v249.py`, `verify_v249_common.py`,
`verify_v249_holdout.py` and `verify_v249_rs.py` were written
after the plan commit 0ef95696a and are committed with this
batch (same as v20–v248 practice); no v249 generation preceded
the plan commit.

## Batch 2 — RS (`rs_vmi`)

Generator: `gen_corpus_v249.py rs_vmi`. Profiles P903–P908.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts
  allowed 231 / not_allowed 129
- independent verification `verify_v249_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  RS part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** across all batches (RS carries
  `validation: {tool: none}` — profile rules, no yangson
  arbitration, per the RS method)
- prompt dedupes: **0** (holdout 0, RS 0)
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV was supplied by v248 (SR/TE empty by construction);
  PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +335 / dev +25; holdout-v249 120
- corpus total after v249: **train 189,755** / dev 11,606 /
  holdouts 36,305
- coverage (strict, v3_coverage.py): before v249 75,189 raw /
  39,775 normalized → after v249 additions **75,189 raw /
  39,775 normalized** (flat — every RS rule-target leaf was
  already evidenced by v248; 97.6% of the 77,026 goal). This
  tranche's gain is RS depth over 6 classes, reported as such.
- manifest: `corpus/manifest_v249_addendum.json`
- git freeze check: no v1–v248 corpus file modified by this
  build (all v249 work in new files)
- MILESTONE: with v249 the vmi interface-native subtrees have
  full IV/RS depth over the v248 probe map — the twentieth
  interface type's native ground is complete. Next frontier:
  the deferred vmi ospfv3 subtree (103 GO classes, 68
  SR/TE-eligible) in its own IV/SR/TE + RS tranches; then
  LISP, Multilink, Vif, overlay and smaller types. Blockers
  unchanged (B1, VRF_DEF_MUST, NO_RENDERER, PCS_PARENT_MUST);
  reserved pools stay holdout-only; training held, $0 spend.
