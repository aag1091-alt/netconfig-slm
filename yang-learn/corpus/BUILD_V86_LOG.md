# Corpus v86 build log — DEPTH tranche 84 (IV + SR/TE, archive + exception + memory + process + scheduler + service trees)

Plan: `yang-learn/CORPUS_V86_PLAN.md` (commit cc7ee3ed, committed
BEFORE any v86 generation). Further new arbitrable ground from
the remaining v78 §1 inventory supply: fresh inventory probe of
seven system trees (55 candidates, 36 GO / 17 NO-GO + 2
PRE_EXCLUDED — all 19 buffers candidates fail, plan §1); chosen
trees archive + exception + memory + process + scheduler +
service (36 GO, 27 SR/TE-eligible). Method: pyang facts only,
yangson verdicts only against the unmodified scoped library,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training.

Baseline: train 111,338 / dev 5,257 / holdouts 12,897; coverage
75,098 raw / 39,762 normalized (97.5% of the 77,026 goal).

## Batch 1 — Holdout-v86 (2026-12-05)

Generator: `gen_corpus_v86.py holdout`. Reservations only (plan
§2: HOLD86SYS, pid 8600, ip 10.98.0.1 + disjoint holdout value
pools), generated BEFORE any train part.

- generated **126**: IV 72 + SR/TE 54 (27 pairs)
- yangson drops **0**
- final **126**: instance_validity 72, state_reconstruction 27,
  typed_edit 27; prompt-overlap dedupes **0** — zero-overlap gate
  inside the generator (against all v1–v85 train/dev files,
  parts, holdouts, bench v1) passed before writing
- independent verification: `verify_v86_holdout.py` (fresh code:
  split field, reservation tokens waived for the 36
  context-invariant classes — computed by direct state
  comparison under both contexts at bring-up, all 36 GO classes
  are context-invariant in these trees — zero overlap vs all
  other files, yangson re-validation of every instance file,
  SR/TE apply-check): **126 checked, 0 errors** (first run clean)

Note: `gen_corpus_v86.py`, `verify_v86_holdout.py`,
`verify_v86_iv.py`, `verify_v86_srte.py` and
`verify_v86_common.py` were written after the plan commit
cc7ee3ed and are committed with this batch (same as v20–v85
practice); no v86 generation preceded the plan commit. No
generator bring-up fixes were needed — the holdout invocation
ran clean on the first attempt.

## Batch 2 — IV archive+exception+memory+process+scheduler+service (2026-12-05)

Generator: `gen_corpus_v86.py iv_sys`. The 36 §1 GO classes,
each with matched train-context cases (plan §3 batch 2).

- generated **319** records
- yangson drops **0**
- prompt dedupes **72** — all 36 GO classes are context-invariant
  (direct state comparison at bring-up), so the two train
  contexts produce identical prompts for repeated values: the
  two boundary bads repeat across contexts for each of the 35
  range classes (70), the enumeration class's bad repeats (1),
  and its first-member valid case duplicates holdout-v86, which
  was generated first and wins (1; the plan §2 disclosed
  consequence). Duplicates removed by the gate, reported, never
  padded (the v78 pattern)
- final **247**: invalid 71 / valid 176; splits train 219 /
  dev 28
- independent verification `verify_v86_iv.py` (fresh code: zero
  overlap vs prior files and holdout-v86, no holdout marker,
  yangson re-validation of every instance file): **247 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE archive+exception+memory+process+scheduler+service (2026-12-05)

Generator: `gen_corpus_v86.py srte_sys`. Paired SR/TE over the
27 §1 eligible classes, op rotation set/add/unset by class
index, 4 variants each (plan §3 batch 3).

- generated **216** records (108 pairs)
- yangson/apply drops **0**
- prompt dedupes **6** (context-invariant variant/holdout
  collisions — all 36 classes are context-invariant, so variants
  differing only in train context can collide; removed by the
  gate, reported, never padded)
- final **210**: state_reconstruction 105 / typed_edit 105;
  splits train 184 / dev 26
- independent verification `verify_v86_srte.py` (fresh code:
  zero overlap vs prior files and holdout-v86, no holdout
  marker, yangson re-validation + independent apply-check):
  **210 checked, 0 errors** (first run clean); holdout
  re-verified after the train parts landed: 126 checked,
  0 errors
