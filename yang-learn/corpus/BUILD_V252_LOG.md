# Corpus v252 build log — DEPTH tranche 249 (IV + SR/TE, LISP interface-native)

Plan: `yang-learn/CORPUS_V252_PLAN.md` (commit 2ee2f9c99,
committed BEFORE any v252 generation). Built 2026-12-12 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v251 completed the vmi tree on the v248
probe map and named the next frontier: the other remaining
non-reserved single-level interface list types. The inventory
check found LISP the largest of those (846 wide facts). This
tranche scopes the 11 interface-native GO classes of the v252
fresh probe (56 GO / 22 NO-GO of 78 candidates); the 42 isis
and 3 ipv6 GO classes are deferred to their own later tranches
and RS is deferred to v253. This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots.

Generator: `gen_corpus_v252.py` (adapted from gen_corpus_v248.py;
disclosed adaptations in CORPUS_V252_PLAN.md §3: scope vmi
interface-native → LISP interface-native, version v248 → v252,
NO_GO replaced with the 22 v252-probe classes, assertions
6/0 → 11/4, part names iv_vmi/srte_vmi → iv_lisp/srte_lisp,
holdout IP 10.248.0.1 → 10.252.0.1, finalize base-file set
extended through v251, coverage dir v248cov → v252cov,
tranche 245 → 249, RS deferral v249 → v253, key-type texts
updated to LISP's uint16 0..65520 name, denominator_normalized
set to 68250, the v250/v251 manifest value). The adapted
generator was diffed against gen_corpus_v248.py (normalizing
the renamed tokens) before any generation: the only differences
are the intended version/scope/count changes above (the four
adapted verifiers diffed identically clean in kind). The class
derivation was re-run pre-generation on 2026-12-12
(derive_out.txt in hidden_files/v252probe/): exactly 11 classes
(9 range / 2 enumeration), 4 eligible, ranges identical to
plan §1. All files passed py_compile before any generation.

Baseline (counted on disk 2026-12-12, manifest accounting):
train 191,444 / dev 11,684 / holdouts 36,757; coverage 75,189
raw / 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v252 (generated FIRST)

Generator: `gen_corpus_v252.py holdout`. Reservations:
interface name 24 only, holdout IP 10.252.0.1.

- generated **30**: IV 22 / SR 4 / TE 4
- yangson drops **0** (IV 0, SR/TE 0)
- prompt-overlap drops **0**
- final **30**: IV 22 / SR 4 / TE 4, split held_out_v252
- independent verification `verify_v252_holdout.py`: **30
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v252.py`, `verify_v252_common.py`,
`verify_v252_holdout.py`, `verify_v252_iv.py` and
`verify_v252_srte.py` were written after the plan commit
2ee2f9c99 and are committed with this batch (same as
v20–v251 practice); no v252 generation preceded the plan
commit.

## Batch 2 — IV (`iv_lisp`)

Generator: `gen_corpus_v252.py iv_lisp`. All 11 classes.

- generated **90**; yangson drops **0**; prompt dedupes **0**
- final **90**: splits train 63 / dev 27; verdicts
  invalid 40 / valid 50
- independent verification `verify_v252_iv.py`: **90 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE (`srte_lisp`)

Generator: `gen_corpus_v252.py srte_lisp`. The 4 eligible
classes only, op rotation set/add/unset by class index,
4 variants per class.

- generated **32**; yangson drops **0**; prompt dedupes **2**
- final **30**: SR 15 / TE 15; splits train 4 / dev 26
- independent verification `verify_v252_srte.py`: **30
  checked, 0 errors** (first run clean); holdout re-verified
  after both train parts landed: **30 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** across all batches (holdout 0, IV 0,
  SR/TE 0); dropped records are never relabeled
- prompt dedupes: **2** (holdout 0, IV 0, SR/TE 2)
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred
  to v253; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +67 / dev +53; holdout-v252 30
- corpus total after v252: **train 191,511** / dev 11,737 /
  holdouts 36,787
- coverage (strict, v3_coverage.py): before v252 75,189 raw /
  39,775 normalized → after v252 additions **75,189 raw /
  39,775 normalized** (flat — every IV/SR/TE target leaf was
  already evidenced by PM breadth; 97.6% of the 77,026 goal).
  This tranche's gain is IV/SR/TE depth over 11 classes,
  reported as such.
- manifest: `corpus/manifest_v252_addendum.json`
- git freeze check: no v1–v251 corpus file modified by this
  build (all v252 work in new files)
- MILESTONE: with v252 the LISP interface-native ground has
  IV/SR/TE depth over the v252 probe map (11 GO classes, 4
  SR/TE-eligible). Next frontier: RS profiles over the v252
  range classes (v253); then the deferred LISP isis subtree
  (42 GO classes) and ipv6 subtree (3 GO classes), then
  Multilink, Vif, overlay and smaller types. Blockers
  unchanged (B1, VRF_DEF_MUST, NO_RENDERER, PCS_PARENT_MUST);
  reserved pools stay holdout-only; training held, $0 spend.
