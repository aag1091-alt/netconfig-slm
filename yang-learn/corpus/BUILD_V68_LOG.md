# Corpus v68 build log — DEPTH tranche 66 (RS, segment-routing profiles)

Plan: `yang-learn/CORPUS_V68_PLAN.md` (commit 1381263, committed
BEFORE any v68 generation). RS only for the segment-routing
ground v67 supplied IV/SR/TE depth over (RS was deferred to v68
in the v67 plan §5). Method: pyang facts only, fresh reserved
holdout first with zero overlap, independent verification per
batch, direct-to-main commits, no Co-Authored-By trailer, $0
spend, no training.

Baseline: train 103,988 / dev 4,593 / holdouts 10,545; coverage
75,073 raw / 39,737 normalized (97.4% of the 77,026 goal).

## Batch 1 — Holdout-v68 (2026-12-04)

Generator: `gen_corpus_v68.py holdout`. RS profiles P205/P206
only (reservations — never in any train/dev record).

- total **120**: revised_schema 120 (P205 60 / P206 60)
- prompt-overlap dedupes: **0** — zero-overlap gate inside the
  generator (against all v1–v67 train/dev files, parts_v3–v67,
  holdout-v3–v67, held_out_v3, bench v1) passed before writing
- independent verification: `verify_v68_holdout.py` (fresh code:
  split field, reservation — P205/P206 only, zero overlap vs all
  other files, verdict re-evaluation from prompt text):
  **120 checked, 0 errors** (first run clean)

Note: `gen_corpus_v68.py`, `verify_v68_holdout.py`,
`verify_v68_rs.py` and `verify_v68_common.py` were written after
the plan commit 1381263 and are committed with this batch (same
as v20–v67 practice); no v68 generation preceded the plan
commit.

## Batch 2 — RS segment-routing (2026-12-04)

Generator: `gen_corpus_v68.py rs_segrout`. Profiles P199–P204,
4 rules × 15 questions each.

- generated **360** records; prompt dedupes **0**
- final **360**: revised_schema 360 (allowed 223 / not_allowed
  137); splits train 335 / dev 25
- independent verification `verify_v68_rs.py` (fresh code: zero
  overlap vs prior files and holdout-v68, verdict re-evaluation
  from prompt text): **360 checked, 0 errors** (first run clean)
