# Corpus v69 build log — DEPTH tranche 67 (IV + SR/TE, cts tree)

Plan: `yang-learn/CORPUS_V69_PLAN.md` (commit 7d05188, committed
BEFORE any v69 generation). IV + SR/TE only for `/native/cts/`
(Cisco-IOS-XE-cts); RS deferred to v70 (the v67→v68 pattern).
Method: pyang facts only, yangson verdicts only, fresh reserved
holdout first with zero overlap, independent verification per
batch, direct-to-main commits, no Co-Authored-By trailer, $0
spend, no training.

Baseline: train 104,323 / dev 4,618 / holdouts 10,665; coverage
75,073 raw / 39,737 normalized (97.4% of the 77,026 goal).

## Batch 1 — Holdout-v69 (2026-12-04)

Generator: `gen_corpus_v69.py holdout`. IV + SR/TE from the plan
§2 reservations only (name HOLD69CT, pid 6900, ip 10.99.0.1,
disjoint holdout value pools).

- total **118**: instance_validity 62, state_reconstruction 28,
  typed_edit 28
- yangson drops: IV 0, SR/TE 0
- prompt-overlap dedupes: **0** — zero-overlap gate inside the
  generator (against all v1–v68 train/dev files, parts_v3–v68,
  holdout-v3–v68, held_out_v3, bench v1) passed before writing
- independent verification: `verify_v69_holdout.py` (fresh code:
  split field, reservation — HOLD69CT / 10.99.0.1 / 6900 tokens
  on every non-context-invariant record, the 23 context-invariant
  classes waived per plan §2, zero overlap vs all other files,
  yangson re-validation of every instance file, SR/TE
  apply-check): **118 checked, 0 errors** (first run clean)

Note: `gen_corpus_v69.py`, `verify_v69_holdout.py`,
`verify_v69_iv.py`, `verify_v69_srte.py` and
`verify_v69_common.py` were written after the plan commit
7d05188 and are committed with this batch (same as v20–v68
practice); no v69 generation preceded the plan commit.

Generator naming fix (disclosed, batch 1 amended pre-push): the
first holdout generation carried template-carryover identifiers
from the v67 generator it was adapted from (train contexts
EXP67A/B/C, class slug prefix cts_67_, instance subdirectories
iv67/srte67). The constants were corrected to the v69 forms
(EXP69A/B/C, cts_69_, iv69/srte69), the holdout was regenerated
(identical 118 records, 0 drops, 0 overlap — only the SR/TE
instance-file paths changed), re-verified 0 errors, and batch 1
was amended before any push. No labels changed.

## Batch 2 — IV cts (2026-12-04)

Generator: `gen_corpus_v69.py iv_cts`. All 31 §1 classes,
matched train-context cases per class.

- generated **234** records; yangson drops **0**
- prompt dedupes **53** — all within-batch: the 23
  context-invariant classes produce identical states under both
  train contexts, so their second-context cases dedupe away
  (the v65/v67 pattern)
- final **181**: instance_validity 181 (invalid 57 / valid 124);
  splits train 153 / dev 28
- independent verification `verify_v69_iv.py` (fresh code: zero
  overlap vs prior files and holdout-v69, yangson re-validation
  of every instance file): **181 checked, 0 errors** (first run
  clean)

## Batch 3 — SR/TE cts (2026-12-04)

Generator: `gen_corpus_v69.py srte_cts`. Paired
state_reconstruction / typed_edit over the 28 eligible §1
classes, op rotation set/add/unset by class index, 4 variants
each.

- generated **224** records; yangson drops **0**
- prompt dedupes **32** (context-invariant classes repeat states
  across variant contexts, the batch-2 pattern)
- final **192**: state_reconstruction 96 / typed_edit 96;
  splits train 166 / dev 26
- independent verification `verify_v69_srte.py` (fresh code:
  zero overlap vs prior files, holdout-v69 and the IV part,
  yangson re-validation of every before/after file, independent
  apply-check): **192 checked, 0 errors** (first run clean)
