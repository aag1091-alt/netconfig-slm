# Corpus v73 build log — DEPTH tranche 71 (RS, monitor profiles)

Plan: `yang-learn/CORPUS_V73_PLAN.md` (commit e22d7ac8, committed
BEFORE any v73 generation). RS-only: authored profiles P215–P220
train, P221/P222 holdout over 34 of the 68 v72 range classes
(all re-verified in wide_facts 2026-12-04, ranges identical,
must/when-free; leaves leaf-disjoint across all profiles).
Method: pyang facts only, profile predicates in-generator,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training.

Baseline: train 106,454 / dev 4,783 / holdouts 11,285; coverage
75,081 raw / 39,745 normalized (97.4% of the 77,026 goal).

## Batch 1 — Holdout-v73 (2026-12-04)

Generator: `gen_corpus_v73.py holdout`. RS from the plan §2
holdout profiles only (P221/P222, reserved — never in any
train/dev record).

- total **120**: revised_schema 120
- prompt-overlap dedupes: **0** — zero-overlap gate inside the
  generator (against all v1–v72 train/dev files, parts_v3–v72,
  holdout-v3–v72, held_out_v3, bench v1) passed before writing
- independent verification: `verify_v73_holdout.py` (fresh code:
  split field, reservation — P221/P222 only, zero overlap vs all
  other files, every verdict re-evaluated by parsing the rule
  text and tested value(s) back out of the prompt):
  **120 checked, 0 errors** (first run clean)

Note: `gen_corpus_v73.py`, `verify_v73_holdout.py`,
`verify_v73_rs.py` and `verify_v73_common.py` were written after
the plan commit e22d7ac8 and are committed with this batch (same
as v20–v72 practice); no v73 generation preceded the plan
commit. A pre-generation check additionally verified all 480
profile question values lie inside their leaves' base schema
ranges and that the 34 chosen leaves are pairwise disjoint
across profiles.

## Batch 2 — RS monitor (2026-12-04)

Generator: `gen_corpus_v73.py rs_monitor`. Profiles P215–P220,
4 rules × 15 questions each.

- generated **360** records; prompt dedupes **0**
- final **360**: revised_schema 360 (allowed 223 / not_allowed
  137); splits train 335 / dev 25 (exactly the plan's
  group-ordered quota prediction)
- independent verification `verify_v73_rs.py` (fresh code: zero
  overlap vs prior files and holdout-v73, no holdout profile,
  every verdict re-evaluated from prompt text): **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  RS part landed: **120 checked, 0 errors**
