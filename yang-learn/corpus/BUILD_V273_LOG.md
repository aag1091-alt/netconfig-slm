# Corpus v273 build log — DEPTH tranche 270 (RS, ATM-subinterface profiles)

Plan: `yang-learn/CORPUS_V273_PLAN.md` (commit 1106e9dfb,
committed BEFORE any v273 generation). Built 2026-12-13 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v272 completed the ATM-subinterface
IV/SR/TE depth and deferred RS to this tranche. This tranche
supplies RS over 24 of the 29 range classes of the v272 supply
(the 4 enumeration classes and the 5 remaining range classes
are not RS targets here and keep their v272 depth), following
the standard v271 shape: 6 train profiles × 4 rules × 15
questions over 24 distinct leaves (no reuse needed — 24 slots,
24 chosen leaves; the v23 within-profile distinct-leaf guard
held in full). This tranche launches NO training, spends $0,
and publishes nothing to Hugging Face — its records land in
later snapshots.

Generator: `gen_corpus_v273.py` (adapted from
gen_corpus_v271.py; disclosed adaptations in
CORPUS_V273_PLAN.md §3: scope CEM-ACR pvc → ATM-subinterface
ATM, version v271 → v273, supply v270 → v272, profile ids
P991–P996/P997/P998 → P999–P1004 train / P1005/P1006 holdout,
part name rs_cemacr → rs_atmsub, the 21 CEM-ACR source paths
replaced with the 24 ATM-subinterface range-class paths and
all profile rules/question values authored fresh for the
ATM-subinterface ranges, finalize base-file set extended
through v272, coverage dir v271cov → v273cov, tranche
268 → 270, RS precedent lists extended through v271, finalize
blocker text updated for the v272 probe round). The adapted
generator was diffed against gen_corpus_v271.py (normalizing
the renamed tokens) before any generation: the only
differences are the intended version/scope/profile changes
above (the three adapted verifiers diffed identically clean
in kind). Two sweep artifacts were caught and fixed in the
generated file before any generation (the docstring precedent
endpoint and tranche line, both restored by make_gen.py steps
5b/5c; no data or labels affected). The class derivation was
re-run pre-generation on 2026-12-13 (derive_v273.py in
hidden_files/v273probe/): exactly 33 classes (29 range /
4 enumeration), 15 SR/TE-eligible, 0 PRE_EXCLUDED, all 33
present in the wide facts with types identical to plan §1,
must/when-free, and present in the v272 records —
ALL_CLASSES_OK True. All files passed py_compile before any
generation.

Baseline (counted on disk 2026-12-13, manifest accounting):
train 196,319 / dev 12,458 / holdouts 38,467; coverage 75,189
raw / 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v273 (generated FIRST)

Generator: `gen_corpus_v273.py holdout`. Reservations: profiles
P1005/P1006 only.

- generated **120**: RS 120 (P1005 60 / P1006 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v273
- independent verification `verify_v273_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v273.py`, `verify_v273_common.py`,
`verify_v273_holdout.py` and `verify_v273_rs.py` were written
after the plan commit 1106e9dfb and are committed with this
batch (same as v20–v272 practice); no v273 generation preceded
the plan commit.

## Batch 2 — RS (`rs_atmsub`)

Generator: `gen_corpus_v273.py rs_atmsub`. Profiles P999–P1004.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts
  allowed 231 / not_allowed 129
- independent verification `verify_v273_rs.py`: **360 checked,
  0 errors** (first run clean)
- holdout re-verified after the train part landed:
  **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** (RS records carry no yangson arbitration;
  base ranges are pyang facts from the v272 classes() table)
- prompt dedupes: **0** (holdout 0, RS 0)
- relabels: 0; padding: none
- IV / SR/TE / PM / PV: not generated in this tranche — RS
  only; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +335 / dev +25; holdout-v273 120
- corpus total after v273: **train 196,654** / dev 12,483 /
  holdouts 38,587
- coverage (strict, v3_coverage.py accounting): before v273
  75,189 raw / 39,775 normalized → after v273 additions
  **75,189 raw / 39,775 normalized** (flat — every RS
  rule-target leaf was already evidenced by v272; 97.6% of
  the 77,026 goal). This tranche's gain is RS depth over
  24 classes, reported as such.
- manifest: `corpus/manifest_v273_addendum.json`
- git freeze check: no v1–v272 corpus file modified by this
  build (all v273 work in new files)
- MILESTONE: with v273 the ATM-subinterface tree has full
  IV/SR/TE/RS depth on the v272 probe map (33 GO classes, RS
  over 24 of the 29 range classes; the remaining 5 range
  leaves and the 4 enumeration classes keep their v272
  IV/SR/TE depth) — the twenty-fifth interface type completed
  and the first nested two-level subinterface type completed.
  Next frontier: the other newly arbitrable subinterface
  types (Serial-subinterface 9 GO, LISP-subinterface 9 GO,
  ATM-ACRsubinterface 24 GO), then cross-family compositions
  or a planned companion-state methodology extension for the
  Port-channel-subinterface / L2LISP-subinterface /
  MFR-subinterface ground. Blockers unchanged (B1,
  VRF_DEF_MUST, PCS_PARENT_MUST, NO_RENDERER); reserved
  pools stay holdout-only; training held, $0 spend.
