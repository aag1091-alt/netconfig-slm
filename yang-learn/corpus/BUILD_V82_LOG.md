# Corpus v82 build log — DEPTH tranche 80 (IV + SR/TE, clock tree)

Plan: `yang-learn/CORPUS_V82_PLAN.md` (commit c4f28526, committed
BEFORE any v82 generation). The clock tree deferred whole from
v80 (probed 14/14 GO in the v80 session but not added — the first
three v80 trees yielded 33 GO, above the ~30 threshold) is built
here after a FRESH probe in this run (14 candidates, 14 GO /
0 NO-GO — agrees with the v80 session exactly). Method: pyang
facts only, yangson verdicts only against the unmodified scoped
library, fresh reserved holdout first with zero overlap,
independent verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training.

Baseline: train 109,983 / dev 5,131 / holdouts 12,459; coverage
75,096 raw / 39,760 normalized (97.5% of the 77,026 goal).

Split quotas (plan §3): v80's quota 26 for ~483 records scaled to
v82's smaller yield — IV quota 8, SR/TE quota 2 (SR/TE groups are
2-record SR+TE pairs, so quota 2 puts exactly one pair-group to
dev); expected dev total ≈ 10, the smallest non-trivial dev the
v4 group-ordered granularity allows.

## Batch 1 — Holdout-v82 (2026-12-05)

Generator: `gen_corpus_v82.py holdout`. Reservations only (plan
§2: HOLD82CK, pid 8000, ip 10.98.0.1 + disjoint holdout value
pools), generated BEFORE any train part. All 14 clock classes are
context-invariant (no clock chain contains a list), so
disjointness rests on the disjoint value pools + the
zero-prompt-overlap gate (plan §2).

- generated **32**: IV 28 + SR/TE 4 (2 pairs)
- yangson drops **0**; prompt-overlap dedupes **0** — zero-overlap
  gate inside the generator (against all v1–v81 train/dev files,
  parts, holdouts, bench v1) passed before writing
- final **32**: instance_validity 28, state_reconstruction 2,
  typed_edit 2
- independent verification: `verify_v82_holdout.py` (fresh code:
  split field, reservation tokens — with all 14 classes
  enumerated as CTX_INVARIANT_PATHS, computed by direct state
  comparison under both contexts — zero overlap vs all other
  files, yangson re-validation of every instance file, SR/TE
  apply-check): **32 checked, 0 errors** (first run clean)

Note: `gen_corpus_v82.py`, `verify_v82_holdout.py`,
`verify_v82_iv.py`, `verify_v82_srte.py` and
`verify_v82_common.py` were written after the plan commit
c4f28526 and are committed with this batch (same as v20–v81
practice); no v82 generation preceded the plan commit. No
generator bring-up fixes were needed — the holdout invocation
ran clean on the first attempt.

## Batch 2 — IV clock (2026-12-05)

Generator: `gen_corpus_v82.py iv_clk`. The 14 §1 GO classes, each
with matched train-context cases (plan §3 batch 2).

- generated **146** records
- yangson drops **0** — as the plan anticipated, there is no
  leaf-list class in this tranche, so the v78 citation-shape drop
  pattern does not occur
- prompt dedupes **28** (all 14 classes are context-invariant —
  no clock chain contains a list — so the repeated bad values
  across the two train contexts produce identical prompts:
  22 context duplicates; plus the 6 enumeration first-member
  valid cases whose prompts are identical to the holdout-v82
  records generated first, removed train-side per the plan §2
  disclosure; duplicates removed by the gate, reported, never
  padded)
- final **118**: invalid 22 / valid 96; splits train 104 /
  dev 14 (quota 8; the dev total is set by the v4 group-ordered
  granularity — whole per-class groups)
- independent verification `verify_v82_iv.py` (fresh code: zero
  overlap vs prior files and holdout-v82, no holdout marker,
  yangson re-validation of every instance file): **118 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE clock (2026-12-05)

Generator: `gen_corpus_v82.py srte_clk`. Paired SR/TE over the
2 §1 eligible classes (timezone hours — set; timezone minutes —
add, by the op rotation), 4 variants each (plan §3 batch 3).

- generated **16** records (8 pairs)
- yangson/apply drops **0**
- prompt dedupes **0** (the two eligible classes' variants cycle
  distinct old/new value pairs, so no context-invariant duplicate
  arises in this small batch)
- final **16**: state_reconstruction 8 / typed_edit 8;
  splits train 14 / dev 2 (quota 2 — exactly one pair-group to
  dev, as planned)
- independent verification `verify_v82_srte.py` (fresh code:
  zero overlap vs prior files and holdout-v82, no holdout marker,
  yangson re-validation + independent apply-check): **16
  checked, 0 errors** (first run clean); holdout re-verified
  after the train parts landed: 32 checked, 0 errors
