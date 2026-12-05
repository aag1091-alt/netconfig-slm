# Corpus v70 build log — DEPTH tranche 68 (RS, cts profiles)

Plan: `yang-learn/CORPUS_V70_PLAN.md` (commit b121cbc, committed
BEFORE any v70 generation). RS only for the cts tree: authored
profiles P207–P212 train, P213/P214 holdout. Method: pyang facts
only, fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training.

Baseline: train 104,642 / dev 4,672 / holdouts 10,783; coverage
75,075 raw / 39,739 normalized (97.4% of the 77,026 goal).

Supply note (plan §1): only 20 range classes exist in the v69 GO
set, so leaves are reused ACROSS profiles (different predicates,
thresholds and question values), never within one profile — the
v44 pattern. The 11 v69 enumeration classes are not RS targets.

## Batch 1 — Holdout-v70 (2026-12-04)

Generator: `gen_corpus_v70.py holdout`. RS profiles P213/P214
only (plan §2 reservations).

- total **120**: revised_schema 120
- prompt-overlap dedupes: **0** — zero-overlap gate inside the
  generator (against all v1–v69 train/dev files, parts_v3–v69,
  holdout-v3–v69, held_out_v3, bench v1) passed before writing
- independent verification: `verify_v70_holdout.py` (fresh code:
  split field, reservation — P213/P214 only, zero overlap vs all
  other files, every verdict re-evaluated by parsing the rule
  text and tested value(s) back out of the prompt):
  **120 checked, 0 errors** (first run clean)

Note: `gen_corpus_v70.py`, `verify_v70_holdout.py`,
`verify_v70_rs.py` and `verify_v70_common.py` were written after
the plan commit b121cbc and are committed with this batch (same
as v20–v69 practice); no v70 generation preceded the plan commit.

## Batch 2 — RS cts (2026-12-04)

Generator: `gen_corpus_v70.py rs_cts`. Authored profiles
P207–P212 (plan §2), 4 rules × 15 questions each.

- generated **360** records; prompt dedupes **0**
- final **360**: revised_schema 360 (allowed 228 / not_allowed
  132); splits train 335 / dev 25 (the plan's quota-24
  expectation, exactly)
- independent verification `verify_v70_rs.py` (fresh code: zero
  overlap vs prior files and holdout-v70, every verdict
  re-evaluated from the prompt text): **360 checked, 0 errors**
  (first run clean)
