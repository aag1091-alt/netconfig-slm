# Corpus v80 build log — DEPTH tranche 78 (IV + SR/TE, radius-server + ldap + access-session trees)

Plan: `yang-learn/CORPUS_V80_PLAN.md` (commit f0b82b31, committed
BEFORE any v80 generation). Further new arbitrable ground from
the v78 §1 inventory: fresh inventory probe of the next three
trees in the standing priority order (36 candidates, 33 GO /
3 NO-GO; clock probed 14/14 GO in the same session but NOT added —
the first three trees yield 33 GO, above the ~30 threshold — and
deferred whole to a later tranche). Method: pyang facts only,
yangson verdicts only against the unmodified scoped library,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training.

Baseline: train 109,218 / dev 5,053 / holdouts 12,209; coverage
75,092 raw / 39,756 normalized (97.5% of the 77,026 goal).

## Batch 1 — Holdout-v80 (2026-12-05)

Generator: `gen_corpus_v80.py holdout`. Reservations only (plan
§2: HOLD80RS, pid 8000, ip 10.98.0.1 + disjoint holdout value
pools), generated BEFORE any train part.

- generated **130**: IV 66 + SR/TE 64 (32 pairs)
- yangson drops **0**; prompt-overlap dedupes **0** — zero-overlap
  gate inside the generator (against all v1–v79 train/dev files,
  parts, holdouts, bench v1) passed before writing
- final **130**: instance_validity 66, state_reconstruction 32,
  typed_edit 32
- independent verification: `verify_v80_holdout.py` (fresh code:
  split field, reservation tokens — with the 16 context-invariant
  classes enumerated as CTX_INVARIANT_PATHS, computed by direct
  state comparison under both contexts — zero overlap vs all
  other files, yangson re-validation of every instance file,
  SR/TE apply-check): **130 checked, 0 errors** (first run clean)

Note: `gen_corpus_v80.py`, `verify_v80_holdout.py`,
`verify_v80_iv.py`, `verify_v80_srte.py` and
`verify_v80_common.py` were written after the plan commit
f0b82b31 and are committed with this batch (same as v20–v79
practice); no v80 generation preceded the plan commit. No
generator bring-up fixes were needed — the holdout invocation
ran clean on the first attempt.

## Batch 2 — IV radius-server+ldap+access-session (2026-12-05)

Generator: `gen_corpus_v80.py iv_rla`. The 33 §1 GO classes, each
with matched train-context cases (plan §3 batch 2).

- generated **285** records
- yangson drops **0** — as the plan anticipated, there is no
  leaf-list class in this tranche, so the v78 citation-shape drop
  pattern does not occur
- prompt dedupes **40** (the context-invariant classes — the 16
  CTX_INVARIANT_PATHS classes of batch 1 — produce identical
  prompts across the two train contexts for repeated values;
  duplicates removed by the gate, reported, never padded)
- final **245**: invalid 79 / valid 166; splits train 218 /
  dev 27
- independent verification `verify_v80_iv.py` (fresh code: zero
  overlap vs prior files and holdout-v80, no holdout marker,
  yangson re-validation of every instance file): **245 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE radius-server+ldap+access-session (2026-12-05)

Generator: `gen_corpus_v80.py srte_rla`. Paired SR/TE over the
32 §1 eligible classes, op rotation set/add/unset by class
index, 4 variants each (plan §3 batch 3).

- generated **256** records (128 pairs)
- yangson/apply drops **0**
- prompt dedupes **18** (context-invariant eligible classes —
  including the two-member enumerations rules-value / time-value,
  whose set variants cycle the same old/new pairs across
  contexts — produce duplicate prompts; removed by the gate,
  reported, never padded)
- final **238**: state_reconstruction 119 / typed_edit 119;
  splits train 212 / dev 26
- independent verification `verify_v80_srte.py` (fresh code:
  zero overlap vs prior files and holdout-v80, no holdout marker,
  yangson re-validation + independent apply-check): **238
  checked, 0 errors** (first run clean); holdout re-verified
  after the train parts landed: 130 checked, 0 errors
