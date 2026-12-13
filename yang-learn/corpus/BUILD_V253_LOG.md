# Corpus v253 build log — DEPTH tranche 250 (RS, LISP interface-native profiles)

Plan: `yang-learn/CORPUS_V253_PLAN.md` (commit 1fa62c10f,
committed BEFORE any v253 generation). Built 2026-12-12 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v252 completed the LISP interface-native
IV/SR/TE depth on the v252 probe map and deferred RS to this
tranche. This tranche supplies that RS over all 9 v252 range
classes (6 train profiles P919–P924, 2 holdout profiles
P925/P926). This tranche launches NO training, spends $0, and
publishes nothing to Hugging Face — its records land in later
snapshots.

Generator: `gen_corpus_v253.py` (adapted from
gen_corpus_v249.py; disclosed adaptations in
CORPUS_V253_PLAN.md §3: scope vmi → LISP interface-native,
version v249 → v253, supply v248 → v252, profile ids
P903–P908/P909/P910 → P919–P924 / P925/P926, part name
rs_vmi → rs_lisp, profile functions re-authored over the 9
LISP range leaves, finalize base-file set extended through
v252, coverage dir v249cov → v253cov, tranche 246 → 250, RS
precedent lists extended through v251, denominator_normalized
set to 68250, finalize blocker text updated for the v252 probe
(22 NO-GO classes)). The adapted generator was diffed against
gen_corpus_v249.py (normalizing the renamed tokens) before any
generation: the only differences are the intended
version/scope/profile changes above (the three adapted
verifiers diffed identically clean in kind). The class
derivation was re-run pre-generation on 2026-12-12
(derive_out.txt in hidden_files/v253probe/): exactly 11 classes
(9 range / 2 enumeration), all 9 chosen range paths present,
ranges identical to plan §1. All files passed py_compile before
any generation.

Baseline (counted on disk 2026-12-12, manifest accounting):
train 191,511 / dev 11,737 / holdouts 36,787; coverage 75,189
raw / 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v253 (generated FIRST)

Generator: `gen_corpus_v253.py holdout`. Reservations:
profiles P925/P926 only.

- generated **120**: RS 120 (P925 60 / P926 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v253
- independent verification `verify_v253_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v253.py`, `verify_v253_common.py`,
`verify_v253_holdout.py` and `verify_v253_rs.py` were written
after the plan commit 1fa62c10f and are committed with this
batch (same as v20–v252 practice); no v253 generation preceded
the plan commit.

## Batch 2 — RS (`rs_lisp`)

Generator: `gen_corpus_v253.py rs_lisp`. Profiles P919–P924.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts
  allowed 232 / not_allowed 128
- independent verification `verify_v253_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  RS part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** across all batches (RS carries
  `validation: {tool: none}` — profile rules, no yangson
  arbitration, per the RS method)
- prompt dedupes: **0** (holdout 0, RS 0)
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV/SR/TE were supplied by v252; PM breadth exhausted at
  v21; PV NO_RENDERER

## Finalize

- additions: train +335 / dev +25; holdout-v253 120
- corpus total after v253: **train 191,846** / dev 11,762 /
  holdouts 36,907
- coverage (strict, v3_coverage.py): before v253 75,189 raw /
  39,775 normalized → after v253 additions **75,189 raw /
  39,775 normalized** (flat — every RS rule-target leaf was
  already evidenced by v252; 97.6% of the 77,026 goal). This
  tranche's gain is RS depth over 9 classes, reported as such.
- manifest: `corpus/manifest_v253_addendum.json`
- git freeze check: no v1–v252 corpus file modified by this
  build (all v253 work in new files)
- MILESTONE: with v253 the LISP interface-native ground has
  full IV/SR/TE/RS depth over the v252 probe map (11 GO
  classes; RS over all 9 range leaves). Next frontier: the
  deferred LISP isis subtree (42 GO classes) and ipv6 subtree
  (3 GO classes) in their own IV/SR/TE + RS tranches; then
  Multilink, Vif, overlay and smaller types. Blockers
  unchanged (B1, VRF_DEF_MUST, NO_RENDERER, PCS_PARENT_MUST);
  reserved pools stay holdout-only; training held, $0 spend.
