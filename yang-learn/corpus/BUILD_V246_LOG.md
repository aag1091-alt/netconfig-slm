# Corpus v246 build log — DEPTH tranche 243 (IV + SR/TE, Serial, all subtrees)

Plan: `yang-learn/CORPUS_V246_PLAN.md` (commit bd8e31cd7,
committed BEFORE any v246 generation). Built 2026-12-12 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v245 completed the ucse tree on the v242
probe map, and the inventory check for this tranche found
further single-level non-reserved interface list types with no
depth tranches yet. This tranche opens the nineteenth
interface type — **Serial**, the largest remaining non-reserved
single-level list type (898 wide facts; key a string `name`) —
following the v174 all-subtrees pattern with the v93/v242
string-name contexts: the whole Serial tree in one pass (28 GO
classes of the fresh v246 probe), RS deferred to v247. This
tranche launches NO training, spends $0, and publishes nothing
to Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v246.py` (adapted from gen_corpus_v242.py;
disclosed adaptations in CORPUS_V246_PLAN.md §3: scope
ucse/interface-native → Serial/all subtrees (DEFERRED_SUBTREES
emptied), NO_GO replaced with the 7 v246-probe Serial NO-GO
classes, assertions 68/37 → 28/20, part names
iv_ucse/srte_ucse → iv_serial/srte_serial, holdout IP
10.242.0.1 → 10.246.0.1, finalize base-file set extended
through v245, probe references v242 → v246, RS deferral
v243 → v247, tranche 239 → 243, coverage dir
v242cov → v246cov). The adapted generator was diffed against
gen_corpus_v242.py (normalizing the renamed tokens) before any
generation: the only differences are the intended
version/scope/count changes above (the four adapted verifiers
diffed identically clean). The class derivation was re-run
pre-generation on 2026-12-12 (probe_v246.py + probe_out.txt +
probe_v246_result.json in hidden_files/v246probe/): 35
candidates, 28 GO / 7 NO-GO, exactly 28 GO classes (26 range /
2 enumeration), 20 SR/TE-eligible under the generator rule,
matching the generator's classes() table exactly. All files
passed py_compile before any generation.

Baseline (counted on disk 2026-12-12, manifest accounting):
train 188,710 / dev 11,476 / holdouts 35,957; coverage 75,189 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v246 (generated FIRST)

Generator: `gen_corpus_v246.py holdout`. Reservations:
interface name 1/0/24 only, holdout IP 10.246.0.1.

- generated **96**: IV 56 / SR 20 / TE 20
- yangson drops **0** (IV 0, SR/TE 0); prompt-overlap drops **0**
- final **96**: split held_out_v246
- independent verification `verify_v246_holdout.py`: **96
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v246.py`, `verify_v246_common.py`,
`verify_v246_holdout.py`, `verify_v246_iv.py` and
`verify_v246_srte.py` were written after the plan commit
bd8e31cd7 and are committed with this batch (same as v20–v245
practice); no v246 generation preceded the plan commit.

## Batch 2 — IV (`iv_serial`)

Generator: `gen_corpus_v246.py iv_serial`. All 28 classes.

- generated **243**; yangson drops **0**; prompt dedupes **0**
- final **243**: splits train 216 / dev 27; verdicts
  invalid 108 / valid 135
- independent verification `verify_v246_iv.py`: **243 checked,
  0 errors** (first run clean); holdout re-verified after the
  IV train part landed: **96 checked, 0 errors**

## Batch 3 — SR/TE (`srte_serial`)

Generator: `gen_corpus_v246.py srte_serial`. The 20 eligible classes.

- generated **160**; yangson drops **0**; prompt dedupes **2**
- final **158**: SR 79 / TE 79; splits train 132 / dev 26
- independent verification `verify_v246_srte.py`: **158 checked,
  0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: **0** across all batches
- prompt dedupes: **2** (all in SR/TE; IV 0, holdout 0)
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v247; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +348 / dev +53; holdout-v246 96
- corpus total after v246: **train 189,058** / dev 11,529 /
  holdouts 36,053
- coverage (strict, v3_coverage.py): before v246 75,189 raw /
  39,775 normalized → after v246 additions **75,189 raw /
  39,775 normalized** (flat — every in-scope Serial leaf was
  already evidenced by the v5–v21 PM breadth and earlier depth;
  97.6% of the 77,026 goal). This tranche's gain is IV/SR/TE
  depth over 28 classes, reported as such.
- manifest: `corpus/manifest_v246_addendum.json`
- git freeze check: no v1–v245 corpus file modified by this
  build (all v246 work in new files)
- MILESTONE: with v246 the Serial tree has IV/SR/TE depth over
  the v246 probe map — Serial is the nineteenth interface type
  opened. Next frontier: RS profiles over the Serial classes
  (v247), then the other remaining non-reserved single-level
  interface list types (vmi, LISP, Multilink, Vif, overlay and
  smaller types), cross-family compositions, or a planned
  companion-state extension for the v235
  Port-channel-subinterface ground. Blockers unchanged (B1,
  VRF_DEF_MUST, NO_RENDERER, PCS_PARENT_MUST); reserved pools
  stay holdout-only; training held, $0 spend.
