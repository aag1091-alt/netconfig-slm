# Corpus v65 build log — DEPTH tranche 63 (IV + SR/TE, mpls tree)

Plan: `yang-learn/CORPUS_V65_PLAN.md` (commit 50daabe, committed
BEFORE any v65 generation). IV + SR/TE only for `/native/mpls/`
(Cisco-IOS-XE-mpls); RS deferred to v66 (the v63→v64 pattern).
Method: pyang facts only, yangson verdicts only, fresh reserved
holdout first with zero overlap, independent verification per
batch, direct-to-main commits, no Co-Authored-By trailer, $0
spend, no training.

Baseline: train 101,784 / dev 4,458 / holdouts 9,867; coverage
75,067 raw / 39,731 normalized (97.4% of the 77,026 goal).

## Batch 1 — Holdout-v65 (2026-12-04)

Generator: `gen_corpus_v65.py holdout`. IV + SR/TE from the plan
§2 reservations only (name HOLD65VPN, pid 6500, ip 10.99.0.1,
disjoint holdout value pools).

- total **358**: instance_validity 212, state_reconstruction 73,
  typed_edit 73
- yangson drops: IV 0; SR/TE 2 (one pair — V65-HSR-119 /
  V65-HTE-120 — whose after-state yangson rejected; dropped,
  never relabeled, per the established discipline)
- prompt-overlap dedupes: **0** — zero-overlap gate inside the
  generator (against all v1–v64 train/dev files, parts_v3–v64,
  holdout-v3–v64, held_out_v3, bench v1) passed before writing
- independent verification: `verify_v65_holdout.py` (fresh code:
  split field, reservation — HOLD65VPN / 10.99.0.1 / 6500 tokens
  on every non-context-invariant record, the 73 context-invariant
  classes waived per plan §2, zero overlap vs all other files,
  yangson re-validation of every instance file, SR/TE
  apply-check): **358 checked, 0 errors** (first run clean after
  the CTX_INVARIANT_PATHS set was computed for the mpls classes
  and written into the checker — the v63 checker's l2vpn path set
  did not carry over, no data changed)

Note: `gen_corpus_v65.py`, `verify_v65_holdout.py`,
`verify_v65_iv.py`, `verify_v65_srte.py` and
`verify_v65_common.py` were written after the plan commit
50daabe and are committed with this batch (same as v20–v64
practice); no v65 generation preceded the plan commit.

## Batch 2 — IV mpls (2026-12-04)

Generator: `gen_corpus_v65.py iv_mpls`. All 106 §1 classes,
matched train-context cases per class.

- generated **887** records; yangson drops **0**
- prompt dedupes **150** — all within-batch: the 73
  context-invariant classes produce identical states under both
  train contexts, so their second-context cases dedupe away
  (the v63 pattern, 124 dedupes there)
- final **737**: instance_validity 737 (invalid 257 / valid 480);
  splits train 709 / dev 28
- independent verification `verify_v65_iv.py` (fresh code: zero
  overlap vs prior files and holdout-v65, yangson re-validation
  of every instance file): **737 checked, 0 errors** (first run
  clean)

## Batch 3 — SR/TE mpls (2026-12-04)

Generator: `gen_corpus_v65.py srte_mpls`. Paired
state_reconstruction / typed_edit over the 74 eligible §1
classes, op rotation set/add/unset by class index, 4 variants
each.

- generated **592** records; yangson drops **8** (4 SR/TE pairs,
  all `after:invalid` — the after-state of one eligible class's
  variants yangson rejects; dropped, never relabeled — the same
  class lost its holdout pair in batch 1)
- prompt dedupes **56** (context-invariant classes repeat states
  across variant contexts, the batch-2 pattern)
- final **528**: state_reconstruction 264 / typed_edit 264;
  splits train 502 / dev 26
- independent verification `verify_v65_srte.py` (fresh code: zero
  overlap vs prior files, holdout-v65 and the IV part, yangson
  re-validation of every before/after file, independent
  apply-check): **528 checked, 0 errors** (first run clean)
