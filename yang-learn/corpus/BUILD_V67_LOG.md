# Corpus v67 build log — DEPTH tranche 65 (IV + SR/TE, segment-routing tree)

Plan: `yang-learn/CORPUS_V67_PLAN.md` (commit 9168cdc, committed
BEFORE any v67 generation). IV + SR/TE only for
`/native/segment-routing/` (Cisco-IOS-XE-segment-routing); RS
deferred to v68 (the v65→v66 pattern). Method: pyang facts only,
yangson verdicts only, fresh reserved holdout first with zero
overlap, independent verification per batch, direct-to-main
commits, no Co-Authored-By trailer, $0 spend, no training.

Baseline: train 103,330 / dev 4,537 / holdouts 10,345; coverage
75,072 raw / 39,736 normalized (97.4% of the 77,026 goal).

## Batch 1 — Holdout-v67 (2026-12-04)

Generator: `gen_corpus_v67.py holdout`. IV + SR/TE from the plan
§2 reservations only (name HOLD67SR, pid 6700, ip 10.99.0.1,
disjoint holdout value pools).

- total **200**: instance_validity 152, state_reconstruction 24,
  typed_edit 24
- yangson drops: IV 0; SR/TE 2 (one pair — V67-HSR-009 /
  V67-HTE-010 — whose before-state yangson rejected; dropped,
  never relabeled, per the established discipline)
- prompt-overlap dedupes: **0** — zero-overlap gate inside the
  generator (against all v1–v66 train/dev files, parts_v3–v66,
  holdout-v3–v66, held_out_v3, bench v1) passed before writing
- independent verification: `verify_v67_holdout.py` (fresh code:
  split field, reservation — HOLD67SR / 10.99.0.1 / 6700 tokens
  on every non-context-invariant record, the 49 context-invariant
  classes waived per plan §2, zero overlap vs all other files,
  yangson re-validation of every instance file, SR/TE
  apply-check): **200 checked, 0 errors** (first run clean)

Note: `gen_corpus_v67.py`, `verify_v67_holdout.py`,
`verify_v67_iv.py`, `verify_v67_srte.py` and
`verify_v67_common.py` were written after the plan commit
9168cdc and are committed with this batch (same as v20–v66
practice); no v67 generation preceded the plan commit.

## Batch 2 — IV segment-routing (2026-12-04)

Generator: `gen_corpus_v67.py iv_segrout`. All 76 §1 classes,
matched train-context cases per class.

- generated **640** records; yangson drops **0**
- prompt dedupes **100** — all within-batch: the 49
  context-invariant classes produce identical states under both
  train contexts, so their second-context cases dedupe away
  (the v65 pattern, 150 dedupes there)
- final **540**: instance_validity 540 (invalid 189 / valid 351);
  splits train 510 / dev 30
- independent verification `verify_v67_iv.py` (fresh code: zero
  overlap vs prior files and holdout-v67, yangson re-validation
  of every instance file): **540 checked, 0 errors** (first run
  clean)

## Batch 3 — SR/TE segment-routing (2026-12-04)

Generator: `gen_corpus_v67.py srte_segrout`. Paired
state_reconstruction / typed_edit over the 25 eligible §1
classes, op rotation set/add/unset by class index, 4 variants
each.

- generated **200** records; yangson drops **8** (4 SR/TE pairs,
  all `before:invalid` — the before-state of one eligible class's
  variants yangson rejects; dropped, never relabeled — the same
  class lost its holdout pair in batch 1)
- prompt dedupes **18** (context-invariant classes repeat states
  across variant contexts, the batch-2 pattern)
- final **174**: state_reconstruction 87 / typed_edit 87;
  splits train 148 / dev 26
- independent verification `verify_v67_srte.py` (fresh code: zero
  overlap vs prior files, holdout-v67 and the IV part, yangson
  re-validation of every before/after file, independent
  apply-check): **174 checked, 0 errors** (first run clean)
