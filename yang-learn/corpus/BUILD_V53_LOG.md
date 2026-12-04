# Corpus v53 build log — DEPTH tranche 51 (IV + SR/TE, LISP unprobed ground)

Plan: `yang-learn/CORPUS_V53_PLAN.md` (commit db06a19, committed
BEFORE any v53 generation). IV + SR/TE depth over the 181
unprobed LISP candidates disclosed in CORPUS_V45_PLAN.md §1
(deeper list-nested and route-import subtrees under
`/native/router/lisp`). Method: pyang facts only, yangson
verdicts only, generic chain-driven builder (v49 pattern),
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training.

Baseline: train 87,571 / dev 3,967 / holdouts 5,881; coverage
75,013 raw / 39,677 normalized (97.4% of the 77,026 goal).

Pre-generation probe (plan §1): 700 yangson instances over the
181 candidates (both boundary bads or the enumeration bad +
two valids per class, chain-driven states) — ALL 181 GO,
0 NO-GO; every bad rejected at the target leaf node. SR/TE
eligibility (v49 §3 filter): 77 plain classes; 104 IV-only
(33 key-target + 71 choice/case in chain).

## Batch 1 — Holdout-v53 (2026-12-03)

Generator: `gen_corpus_v53.py holdout`. IV + SR/TE from
reserved material only (plan §2): NEW holdout context name
S-RES53, address 10.97.0.2, instance-id 5300, per-class
holdout value pools disjoint from the train pools.

- total **516**: instance_validity 362, state_reconstruction
  77, typed_edit 77
- yangson drops: 0 (IV 0, SR/TE 0); prompt-overlap dedupes:
  0 — zero-overlap gate inside the generator (against all
  v1–v52 train/dev files, parts_v3–parts_v52, holdout-v3–v52,
  held_out_v3, bench v1) passed before writing
- independent verification: `verify_v53_holdout.py` (fresh
  code: split field, train-marker exclusion, zero overlap vs
  all other files, yangson re-validation of every on-disk
  instance / before / after file, independent apply-check):
  **516 checked, 0 errors**. One verifier fix during bring-up:
  the common applier copied from v45 could not walk list
  ancestors (v45 SR/TE had none); it was re-implemented with
  keys-based list selection (the v26/v52 verifier precedent)
  in `verify_v53_common.py` — data untouched, first version
  reported 96 apply-check errors, all from that applier limit.

Note: `gen_corpus_v53.py`, `verify_v53_holdout.py`,
`verify_v53_iv.py`, `verify_v53_srte.py` and
`verify_v53_common.py` were written after the plan commit
db06a19 and are committed with this batch (same as v20–v52);
no v53 generation preceded the plan commit.
