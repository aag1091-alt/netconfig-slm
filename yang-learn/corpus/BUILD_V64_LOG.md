# Corpus v64 build log — DEPTH tranche 62 (RS, l2vpn profiles)

Plan: `yang-learn/CORPUS_V64_PLAN.md` (commit 90dad0b, committed
BEFORE any v64 generation). RS-only: authored profiles P183–P188
train, P189/P190 holdout, over 34 of the v63 §1 range classes
(all re-verified in wide_facts 2026-12-04, ranges identical,
must/when-free, all "plain"). Method: pyang facts only, profile
predicates in-generator, fresh reserved holdout first with zero
overlap, independent verification per batch, direct-to-main
commits, no Co-Authored-By trailer, $0 spend, no training.

Baseline: train 101,449 / dev 4,433 / holdouts 9,747; coverage
75,067 raw / 39,731 normalized (97.4% of the 77,026 goal).

## Batch 1 — Holdout-v64 (2026-12-04)

Generator: `gen_corpus_v64.py holdout`. RS from reserved
profiles only (plan §2): P189/P190, whose leaves are disjoint
from the train profiles' leaves by construction.

- total **120**: revised_schema 120 (P189 60 / P190 60)
- prompt-overlap dedupes: **0** — zero-overlap gate inside the
  generator (against all v1–v63 train/dev files, parts_v3–v63,
  holdout-v3–v63, held_out_v3, bench v1) passed before writing
- independent verification: `verify_v64_holdout.py` (fresh code:
  split field, reservation — P189/P190 only, zero overlap vs all
  other files, verdict re-evaluation by parsing the rule text
  and tested value(s) back out of every prompt):
  **120 checked, 0 errors** (first run clean)

Note: `gen_corpus_v64.py`, `verify_v64_holdout.py`,
`verify_v64_rs.py` and `verify_v64_common.py` were written after
the plan commit 90dad0b and are committed with this batch (same
as v20–v63 practice); no v64 generation preceded the plan commit.

## Batch 2 — RS l2vpn (2026-12-04)

Generator: `gen_corpus_v64.py rs_l2vpn`. Profiles
P183–P188 (plan §2), 4 rules × 15 questions each.

- generated **360** records; prompt dedupes **0**
- final **360**: revised_schema 360 (allowed 223 / not_allowed
  137); splits train 335 / dev 25 — exactly the plan's
  group-quota prediction
- independent verification `verify_v64_rs.py` (fresh code: zero
  overlap vs prior files and holdout-v64, holdout-profile
  exclusion, verdict re-evaluation by parsing the rule text and
  tested value(s) back out of every prompt): **360 checked,
  0 errors** (first run clean)
