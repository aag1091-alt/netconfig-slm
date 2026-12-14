# Corpus v277 build log — DEPTH tranche 274 (RS, LISP-subinterface profiles)

Plan: `yang-learn/CORPUS_V277_PLAN.md` (commit f10e88f54,
committed BEFORE any v277 generation). Built 2026-12-14 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v276 completed the LISP-subinterface
IV/SR/TE depth and deferred RS to this tranche. This tranche
supplies RS over all 8 range classes of the v276 supply (the
1 enumeration class is not an RS target here and keeps its
v276 depth), following the standard v275 shape with the plan's
reuse design: 6 train profiles × 4 rules × 15 questions over
the 8 distinct leaves, each leaf in exactly 3 train profiles
under three different predicates, 4 distinct leaves within
every profile. This tranche launches NO training, spends $0,
and publishes nothing to Hugging Face — its records land in
later snapshots.

Generator: `gen_corpus_v277.py` (adapted from
gen_corpus_v275.py; disclosed adaptations in
CORPUS_V277_PLAN.md §3: scope Serial-subinterface Serial →
LISP-subinterface LISP, version v275 → v277, supply
v274 → v276, profile ids P1007–P1012/P1013/P1014 →
P1015–P1020 train / P1021/P1022 holdout, part name rs_serialsub
→ rs_lispsub, the 8 Serial-subinterface source paths replaced
with the 8 LISP-subinterface range-class paths (identical
suffixes and ranges) and the §2 profile design carried over
for the identical ranges, finalize
base-file set extended through v276, coverage dir v275cov →
v277cov, tranche 272 → 274, RS precedent lists extended
through v275, finalize blocker text updated for the
LISP-subinterface slice of the v272 probe round). The
adapted generator was diffed against gen_corpus_v275.py
(normalizing the renamed tokens) before any generation: the
only differences are the intended version/scope/profile
changes above (the three adapted verifiers diffed identically
clean in kind). The class derivation was re-run
pre-generation on 2026-12-14 (derive_v277.py in
hidden_files/v277probe/): exactly 9 classes (8 range /
1 enumeration), 3 SR/TE-eligible, 0 PRE_EXCLUDED, all 8 range
paths present in the wide facts with types identical to
plan §1, must/when-free, and present in the v276 records —
ALL_CLASSES_OK True. All files passed py_compile before any
generation.

Baseline (counted on disk 2026-12-14, manifest accounting):
train 197,084 / dev 12,615 / holdouts 38,755; coverage 75,189
raw / 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v277 (generated FIRST)

Generator: `gen_corpus_v277.py holdout`. Reservations: profiles
P1021/P1022 only.

- generated **120**: RS 120 (P1021 60 / P1022 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v277
- independent verification `verify_v277_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v277.py`, `verify_v277_common.py`,
`verify_v277_holdout.py` and `verify_v277_rs.py` were written
after the plan commit f10e88f54 and are committed with this
batch (same as v20–v276 practice); no v277 generation preceded
the plan commit.

## Batch 2 — RS (`rs_lispsub`)

Generator: `gen_corpus_v277.py rs_lispsub`. Profiles
P1015–P1020.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts
  allowed 232 / not_allowed 128
- independent verification `verify_v277_rs.py`: **360 checked,
  0 errors** (first run clean)
- holdout re-verified after the train part landed:
  **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** (RS records carry no yangson arbitration;
  base ranges are pyang facts from the v274 classes() table)
- prompt dedupes: **0** (holdout 0, RS 0)
- relabels: 0; padding: none
- IV / SR/TE / PM / PV: not generated in this tranche — RS
  only; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +335 / dev +25; holdout-v277 120
- corpus total after v277: **train 197,419** / dev 12,640 /
  holdouts 38,875
- coverage (strict, v3_coverage.py accounting): before v277
  75,189 raw / 39,775 normalized → after v277 additions
  **75,189 raw / 39,775 normalized** (flat — every RS
  rule-target leaf was already evidenced by v276; 97.6% of
  the 77,026 goal). This tranche's gain is RS depth over
  8 classes, reported as such.
- manifest: `corpus/manifest_v277_addendum.json`
- git freeze check: no v1–v276 corpus file modified by this
  build (all v277 work in new files)
- MILESTONE: with v277 the LISP-subinterface tree has full
  IV/SR/TE/RS depth on the v272 probe map (9 GO classes, RS
  over all 8 range classes; the 1 enumeration class keeps its
  v276 IV/SR/TE depth) — the twenty-seventh interface type
  completed and the third nested two-level subinterface type
  completed. Next frontier: the remaining newly arbitrable
  subinterface type (ATM-ACRsubinterface 24 GO), then
  cross-family compositions
  or a planned companion-state methodology extension for the
  Port-channel-subinterface / L2LISP-subinterface /
  MFR-subinterface ground. Blockers unchanged (B1,
  VRF_DEF_MUST, PCS_PARENT_MUST, NO_RENDERER); reserved
  pools stay holdout-only; training held, $0 spend.
