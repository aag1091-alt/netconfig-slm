# Corpus v254 build log — DEPTH tranche 251 (IV + SR/TE, LISP isis subtree)

Plan: `yang-learn/CORPUS_V254_PLAN.md` (commit dcc8392ab,
committed BEFORE any v254 generation). Built 2026-12-12 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v252 completed the LISP interface-native
IV/SR/TE depth and v253 its RS profiles; the 42 isis-subtree GO
classes of the v252 probe were deferred to this tranche (the
v93 pattern) and the 3 ipv6-subtree GO classes stay deferred.
This tranche supplies IV/SR/TE over all 42 isis classes and
defers RS to v255. This tranche launches NO training, spends
$0, and publishes nothing to Hugging Face — its records land in
later snapshots.

Generator: `gen_corpus_v254.py` (adapted from
gen_corpus_v252.py; disclosed adaptations in
CORPUS_V254_PLAN.md §3: scope interface-native → isis subtree
only (SCOPE_SUBTREE = "isis", the v250 mechanism), version
v252 → v254, class-count assertions 11/4 → 42/24, part names
iv_lisp/srte_lisp → iv_lispisis/srte_lispisis, holdout IP
10.252.0.1 → 10.254.0.1, finalize base-file set extended
through v253, coverage dir v252cov → v254cov, tranche
249 → 251, RS deferral v253 → v255, probe references stay
v252 (the whole-tree probe, reused as the arbitration basis)).
The adapted generator was diffed against gen_corpus_v252.py
(normalizing the renamed tokens) before any generation: the
only differences are the intended version/scope/count changes
above (the four adapted verifiers diffed identically clean in
kind). The class derivation was re-run pre-generation on
2026-12-12 (derive_v254.py + derive_out.txt in
hidden_files/v254probe/): exactly 42 classes (24 range /
18 enumeration), 24 eligible, 0 PRE_EXCLUDED — matching the
v252 probe. All files passed py_compile before any generation.

Baseline (counted on disk 2026-12-12, manifest accounting):
train 191,846 / dev 11,762 / holdouts 36,907; coverage 75,189
raw / 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v254 (generated FIRST)

Generator: `gen_corpus_v254.py holdout`. Reservations:
interface name 24 only, holdout IP 10.254.0.1.

- generated **132**: IV 84 / SR 24 / TE 24
- yangson drops **0** (IV 0, SR/TE 0)
- prompt-overlap drops **0**
- final **132**: IV 84 / SR 24 / TE 24, split held_out_v254
- independent verification `verify_v254_holdout.py`: **132
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v254.py`, `verify_v254_common.py`,
`verify_v254_holdout.py`, `verify_v254_iv.py` and
`verify_v254_srte.py` were written after the plan commit
dcc8392ab and are committed with this batch (same as
v20–v253 practice); no v254 generation preceded the plan
commit.

## Batch 2 — IV (`iv_lispisis`)

Generator: `gen_corpus_v254.py iv_lispisis`. All 42 classes.

- generated **289**; yangson drops **0**; prompt dedupes **0**
- final **289**: splits train 258 / dev 31; verdicts
  invalid 132 / valid 157
- independent verification `verify_v254_iv.py`: **289 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE (`srte_lispisis`)

Generator: `gen_corpus_v254.py srte_lispisis`. The 24 eligible
classes only, op rotation set/add/unset by class index,
4 variants per class.

- generated **192**; yangson drops **0**; prompt dedupes **2**
- final **190**: SR 95 / TE 95; splits train 164 / dev 26
- independent verification `verify_v254_srte.py`: **190
  checked, 0 errors** (first run clean); holdout re-verified
  after both train parts landed: **132 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** across all batches (holdout 0, IV 0,
  SR/TE 0); dropped records are never relabeled
- prompt dedupes: **2** (holdout 0, IV 0, SR/TE 2)
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred
  to v255; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +422 / dev +57; holdout-v254 132
- corpus total after v254: **train 192,268** / dev 11,819 /
  holdouts 37,039
- coverage (strict, v3_coverage.py): before v254 75,189 raw /
  39,775 normalized → after v254 additions **75,189 raw /
  39,775 normalized** (flat — every IV/SR/TE target leaf was
  already evidenced by PM breadth; 97.6% of the 77,026 goal).
  This tranche's gain is IV/SR/TE depth over 42 classes,
  reported as such.
- manifest: `corpus/manifest_v254_addendum.json`
- git freeze check: no v1–v253 corpus file modified by this
  build (all v254 work in new files)
- MILESTONE: with v254 the LISP isis ground has IV/SR/TE
  depth over the v252 probe map (42 GO classes, 24
  SR/TE-eligible). Next frontier: RS profiles over the v254
  range classes (v255); then the deferred LISP ipv6 subtree
  (3 GO classes), then Multilink, Vif, overlay and smaller
  types. Blockers unchanged (B1, VRF_DEF_MUST, NO_RENDERER,
  PCS_PARENT_MUST); reserved pools stay holdout-only;
  training held, $0 spend.
