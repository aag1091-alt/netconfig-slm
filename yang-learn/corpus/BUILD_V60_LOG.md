# Corpus v60 build log — DEPTH tranche 58 (RS, flow rest-of-tree profiles)

Plan: `yang-learn/CORPUS_V60_PLAN.md` (commit d321dea, committed
BEFORE any v60 generation). RS-only: authored profiles P167–P172
train, P173/P174 holdout, over 34 of the v59 §1 range classes
(all re-verified in wide_facts 2026-12-04, ranges identical,
must/when-free, all "plain"). Method: pyang facts only, profile
predicates in-generator, fresh reserved holdout first with zero
overlap, independent verification per batch, direct-to-main
commits, no Co-Authored-By trailer, $0 spend, no training.

Baseline: train 98,525 / dev 4,265 / holdouts 8,827; coverage
75,056 raw / 39,720 normalized (97.4% of the 77,026 goal).

## Batch 1 — Holdout-v60 (2026-12-04)

Generator: `gen_corpus_v60.py holdout`. RS from reserved
profiles only (plan §2): P173/P174, whose leaves are disjoint
from the train profiles' leaves by construction.

- total **120**: revised_schema 120 (P173 60 / P174 60)
- prompt-overlap dedupes: **0** — zero-overlap gate inside the
  generator (against all v1–v59 train/dev files, parts_v3–v59,
  holdout-v3–v59, held_out_v3, bench v1) passed before writing
- independent verification: `verify_v60_holdout.py` (fresh code:
  split field, reservation — P173/P174 only, zero overlap vs all
  other files, verdict re-evaluation by parsing the rule text
  and tested value(s) back out of every prompt):
  **120 checked, 0 errors** (first run clean)

Note: `gen_corpus_v60.py`, `verify_v60_holdout.py`,
`verify_v60_rs.py` and `verify_v60_common.py` were written after
the plan commit d321dea and are committed with this batch (same
as v20–v59 practice); no v60 generation preceded the plan commit.

## Batch 2 — RS flow rest-of-tree (2026-12-04)

Generator: `gen_corpus_v60.py rs_flow_rest`. Profiles
P167–P172 (plan §2), 4 rules × 15 questions each.

- generated **360** records; prompt dedupes **0**
- final **360**: revised_schema 360 (allowed 226 / not_allowed
  134); splits train 335 / dev 25 — exactly the plan's
  group-quota prediction
- independent verification `verify_v60_rs.py` (fresh code: zero
  overlap vs prior files and holdout-v60, holdout-profile
  exclusion, verdict re-evaluation by parsing the rule text and
  tested value(s) back out of every prompt): **360 checked,
  0 errors** (first run clean)
