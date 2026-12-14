# Corpus v271 build log — DEPTH tranche 268 (RS, CEM-ACR profiles)

Plan: `yang-learn/CORPUS_V271_PLAN.md` (commit 241a61afa,
committed BEFORE any v271 generation). Built 2026-12-13 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v270 completed the CEM-ACR IV/SR/TE depth
and deferred RS to this tranche. This tranche supplies RS over
the 21 range classes of the v270 supply (the 3 enumeration
classes are not RS targets here and keep their v270 depth),
following the standard v267 shape: 6 train profiles × 4 rules ×
15 questions over 21 distinct leaves (3 leaves reused across
profiles, each time with a different predicate; the v23
within-profile distinct-leaf guard held in full). This tranche
launches NO training, spends $0, and publishes nothing to
Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v271.py` (adapted from
gen_corpus_v267.py; disclosed adaptations in
CORPUS_V271_PLAN.md §3: scope Vif ip → CEM-ACR pvc, version
v267 → v271, supply v266 → v270, profile ids P975–P980/P981/P982
→ P991–P996 train / P997/P998 holdout, part name rs_vifip →
rs_cemacr, the 18 Vif ip source paths replaced with the 21
CEM-ACR range-class paths and all profile rules/question values
authored fresh for the CEM-ACR ranges, finalize base-file set
extended through v270, coverage dir v267cov → v271cov, tranche
264 → 268, RS precedent lists extended through v269, finalize
blocker text updated for the v270 probe round). The adapted
generator was diffed against gen_corpus_v267.py (normalizing
the renamed tokens) before any generation: the only differences
are the intended version/scope/profile changes above (the three
adapted verifiers diffed identically clean in kind). The class
derivation was re-run pre-generation on 2026-12-13
(derive_v271.py in hidden_files/v271probe/): exactly 24 classes
(21 range / 3 enumeration), 12 SR/TE-eligible, 0 PRE_EXCLUDED,
all 24 present in the wide facts with types identical to plan
§1, must/when-free, and present in the v270 records —
ALL_CLASSES_OK True. DISCLOSED CORRECTION (plan §1): the v270
plan/build-log "19 range / 5 enumeration" wording is wrong
against the v270 derivation itself; the true split is 21 range
/ 3 enumeration and this tranche uses the 21 range classes. All
files passed py_compile before any generation.

Baseline (counted on disk 2026-12-13, manifest accounting):
train 195,642 / dev 12,380 / holdouts 38,251; coverage 75,189
raw / 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v271 (generated FIRST)

Generator: `gen_corpus_v271.py holdout`. Reservations: profiles
P997/P998 only.

- generated **120**: RS 120 (P997 60 / P998 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v271
- independent verification `verify_v271_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v271.py`, `verify_v271_common.py`,
`verify_v271_holdout.py` and `verify_v271_rs.py` were written
after the plan commit 241a61afa and are committed with this batch
(same as v20–v270 practice); no v271 generation preceded the
plan commit.

## Batch 2 — RS (`rs_cemacr`)

Generator: `gen_corpus_v271.py rs_cemacr`. Profiles P991–P996.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts
  allowed 231 / not_allowed 129
- independent verification `verify_v271_rs.py`: **360 checked,
  0 errors** (first run clean)
- holdout re-verified after the train part landed:
  **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** (RS records carry no yangson arbitration;
  base ranges are pyang facts from the v270 classes() table)
- prompt dedupes: **0** (holdout 0, RS 0)
- relabels: 0; padding: none
- IV / SR/TE / PM / PV: not generated in this tranche — RS
  only; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +335 / dev +25; holdout-v271 120
- corpus total after v271: **train 195,977** / dev 12,405 /
  holdouts 38,371
- coverage (strict, v3_coverage.py accounting): before v271
  75,189 raw / 39,775 normalized → after v271 additions
  **75,189 raw / 39,775 normalized** (flat — every RS
  rule-target leaf was already evidenced by v270; 97.6% of
  the 77,026 goal). This tranche's gain is RS depth over
  21 classes, reported as such.
- manifest: `corpus/manifest_v271_addendum.json`
- git freeze check: no v1–v270 corpus file modified by this
  build (all v271 work in new files)
- MILESTONE: with v271 the CEM-ACR tree has full
  IV/SR/TE/RS depth on the v270 probe map (24 GO classes, RS
  over the 21 range classes) — the twenty-fourth interface
  type completed, and the last single-level interface list
  type with arbitrable ground on the current probe map. Next
  frontier: cross-family compositions or a planned
  companion-state methodology extension for the
  Port-channel-subinterface ground. Blockers unchanged
  (B1, VRF_DEF_MUST, PCS_PARENT_MUST, NO_RENDERER); reserved
  pools stay holdout-only; training held, $0 spend.
