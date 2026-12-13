# Corpus v250 build log — DEPTH tranche 247 (IV + SR/TE, vmi ospfv3)

Plan: `yang-learn/CORPUS_V250_PLAN.md` (commit 3f2e91372,
committed BEFORE any v250 generation). Built 2026-12-12 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v248 completed the vmi interface-native
IV depth and v249 its RS; the 103 ospfv3-subtree GO classes of
the v248 probe were deferred to this tranche (SR/TE-eligible 67;
RS deferred to v251). This tranche launches NO training, spends
$0, and publishes nothing to Hugging Face — its records land in
later snapshots.

Generator: `gen_corpus_v250.py` (adapted from gen_corpus_v248.py;
disclosed adaptations in CORPUS_V250_PLAN.md §3: scope
interface-native → ospfv3 subtree only (SCOPE_SUBTREE, the v180
mechanism), version v248 → v250, assertions 6/0 → 103/67, part
names iv_vmi/srte_vmi → iv_vmiospf/srte_vmiospf, holdout IP
10.248.0.1 → 10.250.0.1, finalize base-file set extended through
v249, probe references stay v248, RS deferral v249 → v251,
tranche 245 → 247, coverage dir v248cov → v250cov). The adapted
generator was diffed against gen_corpus_v248.py (normalizing
the renamed tokens) before any generation: the only differences
are the intended version/scope/count changes above (the four
adapted verifiers diffed identically clean in kind). The class
derivation was run pre-generation on 2026-12-12
(derive_v250.py + derive_out.txt in hidden_files/v250probe/):
exactly 103 classes (99 range / 4 enumeration), 67 eligible,
0 PRE_EXCLUDED. All files passed py_compile before any
generation.

Baseline (counted on disk 2026-12-12, manifest accounting):
train 189,755 / dev 11,606 / holdouts 36,305; coverage 75,189
raw / 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v250 (generated FIRST)

Generator: `gen_corpus_v250.py holdout`. Reservations:
interface name 24 only, holdout IP 10.250.0.1.

- generated **340**: IV 206 / SR 67 / TE 67
- yangson drops **8** (SR/TE only: before:invalid 2,
  after:invalid 6 — 4 SR/TE pairs dropped, never relabeled)
- prompt-overlap drops **0**
- final **332**: IV 206 / SR 63 / TE 63, split held_out_v250
- independent verification `verify_v250_holdout.py`: **332
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v250.py`, `verify_v250_common.py`,
`verify_v250_holdout.py`, `verify_v250_iv.py` and
`verify_v250_srte.py` were written after the plan commit
3f2e91372 and are committed with this batch (same as
v20–v249 practice); no v250 generation preceded the plan
commit.

## Batch 2 — IV (`iv_vmiospf`)

Generator: `gen_corpus_v250.py iv_vmiospf`. All 103 classes.

- generated **903**; yangson drops **0**; prompt dedupes **0**
- final **903**: splits train 876 / dev 27; verdicts
  invalid 404 / valid 499
- independent verification `verify_v250_iv.py`: **903 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE (`srte_vmiospf`)

Generator: `gen_corpus_v250.py srte_vmiospf`. The 67 eligible
classes only, op rotation set/add/unset by class index,
4 variants per class.

- generated **536**; yangson drops **32** (before:invalid 8,
  after:invalid 24 — dropped, never relabeled); prompt
  dedupes **0**
- final **504**: SR 252 / TE 252; splits train 478 / dev 26
- independent verification `verify_v250_srte.py`: **504
  checked, 0 errors** (first run clean); holdout re-verified
  after both train parts landed: **332 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **40** (holdout SR/TE 8 — before 2 / after 6;
  IV 0; SR/TE 32 — before 8 / after 24); dropped records are
  never relabeled
- prompt dedupes: **0** (holdout 0, IV 0, SR/TE 0)
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred
  to v251; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +1,354 / dev +53; holdout-v250 332
- corpus total after v250: **train 191,109** / dev 11,659 /
  holdouts 36,637
- coverage (strict, v3_coverage.py): before v250 75,189 raw /
  39,775 normalized → after v250 additions **75,189 raw /
  39,775 normalized** (flat — every IV/SR/TE target leaf was
  already evidenced by PM breadth; 97.6% of the 77,026 goal).
  This tranche's gain is IV/SR/TE depth over 103 classes,
  reported as such.
- manifest: `corpus/manifest_v250_addendum.json`
- git freeze check: no v1–v249 corpus file modified by this
  build (all v250 work in new files)
- MILESTONE: with v250 the vmi ospfv3 subtree has IV/SR/TE
  depth over the v248 probe map (103 GO classes, 67
  SR/TE-eligible). Next frontier: RS profiles over the v250
  range classes (v251); then LISP, Multilink, Vif, overlay and
  smaller types. Blockers unchanged (B1, VRF_DEF_MUST,
  NO_RENDERER, PCS_PARENT_MUST); reserved pools stay
  holdout-only; training held, $0 spend.
