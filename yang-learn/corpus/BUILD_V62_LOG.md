# Corpus v62 build log — DEPTH tranche 60 (RS, parameter-map profiles)

Plan: `yang-learn/CORPUS_V62_PLAN.md` (commit 22b2a30, committed
BEFORE any v62 generation). RS-only: authored profiles P175–P180
train, P181/P182 holdout, over 34 of the v61 §1 range classes
(all re-verified in wide_facts 2026-12-04, ranges identical,
must/when-free, all "plain"). Method: pyang facts only, profile
predicates in-generator, fresh reserved holdout first with zero
overlap, independent verification per batch, direct-to-main
commits, no Co-Authored-By trailer, $0 spend, no training.

Baseline: train 100,106 / dev 4,348 / holdouts 9,275; coverage
75,060 raw / 39,724 normalized (97.4% of the 77,026 goal).

## Batch 1 — Holdout-v62 (2026-12-04)

Generator: `gen_corpus_v62.py holdout`. RS from reserved
profiles only (plan §2): P181/P182, whose leaves are disjoint
from the train profiles' leaves by construction.

- total **120**: revised_schema 120 (P181 60 / P182 60)
- prompt-overlap dedupes: **0** — zero-overlap gate inside the
  generator (against all v1–v61 train/dev files, parts_v3–v61,
  holdout-v3–v61, held_out_v3, bench v1) passed before writing
- independent verification: `verify_v62_holdout.py` (fresh code:
  split field, reservation — P181/P182 only, zero overlap vs all
  other files, verdict re-evaluation by parsing the rule text
  and tested value(s) back out of every prompt):
  **120 checked, 0 errors** (first run clean)

Note: `gen_corpus_v62.py`, `verify_v62_holdout.py`,
`verify_v62_rs.py` and `verify_v62_common.py` were written after
the plan commit 22b2a30 and are committed with this batch (same
as v20–v61 practice); no v62 generation preceded the plan commit.

## Batch 2 — RS parameter-map (2026-12-04)

Generator: `gen_corpus_v62.py rs_pmap`. Profiles
P175–P180 (plan §2), 4 rules × 15 questions each.

- generated **360** records; prompt dedupes **0**
- final **360**: revised_schema 360 (allowed 224 / not_allowed
  136); splits train 335 / dev 25 — exactly the plan's
  group-quota prediction
- independent verification `verify_v62_rs.py` (fresh code: zero
  overlap vs prior files and holdout-v62, holdout-profile
  exclusion, verdict re-evaluation by parsing the rule text and
  tested value(s) back out of every prompt): **360 checked,
  0 errors** (first run clean)
