# Corpus v275 build log — DEPTH tranche 272 (RS, Serial-subinterface profiles)

Plan: `yang-learn/CORPUS_V275_PLAN.md` (commit c81fe5686,
committed BEFORE any v275 generation). Built 2026-12-13 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v274 completed the Serial-subinterface
IV/SR/TE depth and deferred RS to this tranche. This tranche
supplies RS over all 8 range classes of the v274 supply (the
1 enumeration class is not an RS target here and keeps its
v274 depth), following the standard v273 shape with the plan's
reuse design: 6 train profiles × 4 rules × 15 questions over
the 8 distinct leaves, each leaf in exactly 3 train profiles
under three different predicates, 4 distinct leaves within
every profile. This tranche launches NO training, spends $0,
and publishes nothing to Hugging Face — its records land in
later snapshots.

Generator: `gen_corpus_v275.py` (adapted from
gen_corpus_v273.py; disclosed adaptations in
CORPUS_V275_PLAN.md §3: scope ATM-subinterface ATM →
Serial-subinterface Serial, version v273 → v275, supply
v272 → v274, profile ids P999–P1004/P1005/P1006 →
P1007–P1012 train / P1013/P1014 holdout, part name rs_atmsub
→ rs_serialsub, the 24 ATM-subinterface source paths replaced
with the 8 Serial-subinterface range-class paths and all
profile rules/question values authored fresh for the
Serial-subinterface ranges and the §2 reuse design, finalize
base-file set extended through v274, coverage dir v273cov →
v275cov, tranche 270 → 272, RS precedent lists extended
through v273, finalize blocker text updated for the
Serial-subinterface slice of the v272 probe round). The
adapted generator was diffed against gen_corpus_v273.py
(normalizing the renamed tokens) before any generation: the
only differences are the intended version/scope/profile
changes above (the three adapted verifiers diffed identically
clean in kind). The class derivation was re-run
pre-generation on 2026-12-13 (derive_v275.py in
hidden_files/v275probe/): exactly 9 classes (8 range /
1 enumeration), 3 SR/TE-eligible, 0 PRE_EXCLUDED, all 8 range
paths present in the wide facts with types identical to
plan §1, must/when-free, and present in the v274 records —
ALL_CLASSES_OK True. All files passed py_compile before any
generation.

Baseline (counted on disk 2026-12-13, manifest accounting):
train 196,699 / dev 12,539 / holdouts 38,611; coverage 75,189
raw / 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v275 (generated FIRST)

Generator: `gen_corpus_v275.py holdout`. Reservations: profiles
P1013/P1014 only.

- generated **120**: RS 120 (P1013 60 / P1014 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v275
- independent verification `verify_v275_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v275.py`, `verify_v275_common.py`,
`verify_v275_holdout.py` and `verify_v275_rs.py` were written
after the plan commit c81fe5686 and are committed with this
batch (same as v20–v274 practice); no v275 generation preceded
the plan commit.

## Batch 2 — RS (`rs_serialsub`)

Generator: `gen_corpus_v275.py rs_serialsub`. Profiles
P1007–P1012.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts
  allowed 232 / not_allowed 128
- independent verification `verify_v275_rs.py`: **360 checked,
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

- additions: train +335 / dev +25; holdout-v275 120
- corpus total after v275: **train 197,034** / dev 12,564 /
  holdouts 38,731
- coverage (strict, v3_coverage.py accounting): before v275
  75,189 raw / 39,775 normalized → after v275 additions
  **75,189 raw / 39,775 normalized** (flat — every RS
  rule-target leaf was already evidenced by v274; 97.6% of
  the 77,026 goal). This tranche's gain is RS depth over
  8 classes, reported as such.
- manifest: `corpus/manifest_v275_addendum.json`
- git freeze check: no v1–v274 corpus file modified by this
  build (all v275 work in new files)
- MILESTONE: with v275 the Serial-subinterface tree has full
  IV/SR/TE/RS depth on the v272 probe map (9 GO classes, RS
  over all 8 range classes; the 1 enumeration class keeps its
  v274 IV/SR/TE depth) — the twenty-sixth interface type
  completed and the second nested two-level subinterface type
  completed. Next frontier: the remaining newly arbitrable
  subinterface types (LISP-subinterface 9 GO,
  ATM-ACRsubinterface 24 GO), then cross-family compositions
  or a planned companion-state methodology extension for the
  Port-channel-subinterface / L2LISP-subinterface /
  MFR-subinterface ground. Blockers unchanged (B1,
  VRF_DEF_MUST, PCS_PARENT_MUST, NO_RENDERER); reserved
  pools stay holdout-only; training held, $0 spend.
