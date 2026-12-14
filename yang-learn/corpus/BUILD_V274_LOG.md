# Corpus v274 build log — DEPTH tranche 271 (IV + SR/TE, Serial-subinterface, all subtrees)

Plan: `yang-learn/CORPUS_V274_PLAN.md` (commit 2e147898a,
committed BEFORE any v274 generation). Built 2026-12-13 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v273 completed the ATM-subinterface tree and
named the other newly arbitrable subinterface types from the
v272 probe round as the next frontier; this tranche takes the
first of them, Serial-subinterface, in the v272 all-subtrees
shape, and defers RS to v275 (the v272→v273 pattern). This
tranche launches NO training, spends $0, and publishes nothing
to Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v274.py` (adapted from
gen_corpus_v272.py; disclosed adaptations in
CORPUS_V274_PLAN.md §3 / hidden_files/v274probe/make_gen.py:
scope ATM-subinterface/ATM → Serial-subinterface/Serial, version
v272 → v274, previous version v271 → v273, part names
iv_atmsub/srte_atmsub → iv_serialsub/srte_serialsub, NO_GO set
replaced wholesale with the 3 Serial NO-GO paths, class-count
asserts 33/15 → 9/3, holdout IP 10.99.72.1 → 10.99.74.1, tranche
269 → 271, RS deferral v273 → v275, finalize blocker text
rewritten for the Serial slice of the v272 probe round). The
adapted generator was diffed against gen_corpus_v272.py
(normalizing the renamed tokens) before any generation: the
only differences are the intended version/scope changes above
(the adapted verifiers diffed identically clean in kind; two
post-adaptation text fixes in the generator — the class-table
comment probe reference and the manifest corpus string counts —
were made before any generation, no data or labels affected).
The class derivation was re-run pre-generation on 2026-12-13
(derive_v274.py in hidden_files/v274probe/): exactly 9 classes
(8 range / 1 enumeration), 3 SR/TE-eligible, 0 PRE_EXCLUDED,
all 9 present in the wide facts with types identical to
plan §1, must/when-free, and identical to the v272 probe GO
set — ALL_CLASSES_OK True. All files passed py_compile before
any generation.

Baseline (counted on disk 2026-12-13, manifest accounting):
train 196,654 / dev 12,483 / holdouts 38,587; coverage 75,189
raw / 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v274 (generated FIRST)

Generator: `gen_corpus_v274.py holdout`. Reservations: nested
Serial list name "24.1" only, holdout IP 10.99.74.1.

- generated **24**: IV 18 / SR 3 / TE 3
- yangson drops **0** (IV 0, SR/TE 0); prompt-overlap drops **0**
- final **24**: split held_out_v274
- independent verification `verify_v274_holdout.py`: **24
  checked, 0 errors** (first run clean; re-verified clean after
  the train parts landed)

Note: `gen_corpus_v274.py`, `verify_v274_common.py`,
`verify_v274_holdout.py`, `verify_v274_iv.py` and
`verify_v274_srte.py` were written after the plan commit
2e147898a and are committed with this batch (same as v20–v273
practice); no v274 generation preceded the plan commit.

## Batch 2 — IV (`iv_serialsub`)

Generator: `gen_corpus_v274.py iv_serialsub`. All 9 classes.

- generated **77**; yangson drops **0**; prompt dedupes **0**
- final **77**: splits train 45 / dev 32; verdicts valid 43 /
  invalid 34
- independent verification `verify_v274_iv.py`: **77 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE (`srte_serialsub`)

Generator: `gen_corpus_v274.py srte_serialsub`. The 3 eligible
classes only.

- generated **24**; yangson drops **0**; prompt dedupes **0**
- final **24**: SR 12 / TE 12; splits dev 24 / train 0 — the
  whole-group dev-quota assignment (v4 assign_splits, quota 26)
  places every SR/TE scenario group in dev when the part totals
  24 records, the same small-tranche outcome as v262/v268
  (train additions 0 in those tranches); disclosed, not padded
  or re-split
- independent verification `verify_v274_srte.py`: **24 checked,
  0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: **0** across all batches
- prompt dedupes: **0** (holdout 0, IV 0, SR/TE 0)
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v275; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +45 / dev +56; holdout-v274 24
- corpus total after v274: **train 196,699** / dev 12,539 /
  holdouts 38,611
- coverage (strict, v3_coverage.py accounting): before v274
  75,189 raw / 39,775 normalized → after v274 additions
  **75,189 raw / 39,775 normalized** (flat — every
  Serial-subinterface leaf was already evidenced by PM breadth;
  97.6% of the 77,026 goal). This tranche's gain is IV/SR/TE
  depth over 9 classes, reported as such.
- manifest: `corpus/manifest_v274_addendum.json`
- git freeze check: no v1–v273 corpus file modified by this
  build (all v274 work in new files)
- MILESTONE: with v274 the Serial-subinterface tree has
  IV/SR/TE depth on the v272 probe map (9 GO classes, 3
  SR/TE-eligible) — the twenty-sixth interface type with depth.
  Next frontier: RS profiles over the Serial-subinterface
  supply (v275), then the remaining newly arbitrable
  subinterface types (LISP-subinterface 9 GO,
  ATM-ACRsubinterface 24 GO), then cross-family compositions
  or a planned companion-state methodology extension for the
  Port-channel-subinterface / L2LISP-subinterface /
  MFR-subinterface ground. Blockers unchanged (B1,
  VRF_DEF_MUST, PCS_PARENT_MUST, NO_RENDERER); reserved
  pools stay holdout-only; training held, $0 spend.
