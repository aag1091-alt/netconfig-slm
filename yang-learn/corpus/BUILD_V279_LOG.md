# Corpus v279 build log — DEPTH tranche 276 (RS, ATM-ACRsubinterface profiles)

Plan: `yang-learn/CORPUS_V279_PLAN.md` (commit f6db38093,
committed BEFORE any v279 generation). Built 2026-12-14 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v278 completed the ATM-ACRsubinterface
IV/SR/TE depth and deferred RS to this tranche. This tranche
supplies RS over all 21 range classes of the v278 supply (the
3 enumeration classes are not RS targets here and keep their
v278 depth), following the standard RS shape with the plan's
reuse design: 6 train profiles × 4 rules × 15 questions over
the 21 distinct leaves, three leaves (bridge encap, dialer
pool-member, encapsulation autoppp Virtual-Template) in
exactly 2 train profiles each under two different predicates,
4 distinct leaves within every profile. This tranche launches
NO training, spends $0, and publishes nothing to Hugging
Face — its records land in later snapshots.

Generator: `gen_corpus_v279.py` (adapted from
gen_corpus_v277.py; disclosed adaptations in
CORPUS_V279_PLAN.md §3: scope LISP-subinterface LISP →
ATM-ACRsubinterface ATM-ACR, version v277 → v279, supply
v276 → v278, profile ids P1015–P1020/P1021/P1022 →
P1023–P1028 train / P1029/P1030 holdout, part name rs_lispsub
→ rs_atmacrsub, the 8 LISP-subinterface source paths replaced
with the 21 ATM-ACRsubinterface range-class paths and the §2
profile design authored for the ATM-ACRsubinterface ranges,
finalize base-file set extended through v278, coverage dir
v277cov → v279cov, tranche 274 → 276, RS precedent lists
extended through v277, finalize blocker text updated for the
ATM-ACRsubinterface slice of the v272 probe round). The
adapted generator was diffed against gen_corpus_v277.py
(normalizing the renamed tokens, with the paths/profiles
blocks and docstring stripped) before any generation: the
only difference in the remainder is the intended finalize
blocker text (21 NO-GO / 21 range / 24 GO / 3 enumeration);
the paths and profiles blocks are the plan §1/§2 material.
The class derivation was re-run pre-generation on 2026-12-14
(derive_v279.py in hidden_files/v279probe/): exactly 24
classes (21 range / 3 enumeration), 12 SR/TE-eligible,
0 PRE_EXCLUDED, all 21 range paths present in the wide facts
with types identical to plan §1, must/when-free, and present
in the v278 records — ALL_CLASSES_OK True. COUNT NOTE: the
v278 plan/log text's "22 range / 2 enumeration" split was a
miscount; the derivation gives 21 range / 3 enumeration and
the class set is unchanged (disclosed in the plan). All
files passed py_compile before any generation.

Baseline (counted on disk 2026-12-14, manifest accounting):
train 197,660 / dev 12,693 / holdouts 38,947; coverage 75,189
raw / 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v279 (generated FIRST)

Generator: `gen_corpus_v279.py holdout`. Reservations: profiles
P1029/P1030 only.

- generated **120**: RS 120 (P1029 60 / P1030 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v279
- independent verification `verify_v279_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v279.py`, `verify_v279_common.py`,
`verify_v279_holdout.py` and `verify_v279_rs.py` were written
after the plan commit f6db38093 and are committed with this
batch (same as v20–v278 practice); no v279 generation preceded
the plan commit.

## Batch 2 — RS (`rs_atmacrsub`)

Generator: `gen_corpus_v279.py rs_atmacrsub`. Profiles
P1023–P1028.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts
  allowed 228 / not_allowed 132
- independent verification `verify_v279_rs.py`: **360 checked,
  0 errors** (first run clean)
- holdout re-verified after the train part landed:
  **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** (RS records carry no yangson arbitration;
  base ranges are pyang facts from the v278 classes() table)
- prompt dedupes: **0** (holdout 0, RS 0)
- relabels: 0; padding: none
- IV / SR/TE / PM / PV: not generated in this tranche — RS
  only; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +335 / dev +25; holdout-v279 120
- corpus total after v279: **train 197,995** / dev 12,718 /
  holdouts 39,067
- coverage (strict, v3_coverage.py accounting): before v279
  75,189 raw / 39,775 normalized → after v279 additions
  **75,189 raw / 39,775 normalized** (flat — every RS
  rule-target leaf was already evidenced by v278; 97.6% of
  the 77,026 goal). This tranche's gain is RS depth over
  21 classes, reported as such.
- manifest: `corpus/manifest_v279_addendum.json`
- git freeze check: no v1–v278 corpus file modified by this
  build (all v279 work in new files)
- MILESTONE: with v279 the ATM-ACRsubinterface tree has full
  IV/SR/TE/RS depth on the v272 probe map (24 GO classes, RS
  over all 21 range classes; the 3 enumeration classes keep
  their v278 IV/SR/TE depth) — the twenty-eighth interface
  type completed and the fourth nested two-level subinterface
  type completed. Next frontier: cross-family compositions
  or a planned companion-state methodology extension for the
  Port-channel-subinterface / L2LISP-subinterface /
  MFR-subinterface ground. Blockers unchanged (B1,
  VRF_DEF_MUST, PCS_PARENT_MUST, NO_RENDERER); reserved
  pools stay holdout-only; training held, $0 spend.
