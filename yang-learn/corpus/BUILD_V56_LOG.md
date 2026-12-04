# Corpus v56 build log — DEPTH tranche 54 (RS, OSPFv3 rest-of-tree profiles)

Plan: `yang-learn/CORPUS_V56_PLAN.md` (commit 7f147ee, committed
BEFORE any v56 generation). RS-only: authored profiles P151–P156
train, P157/P158 holdout, over 34 of the v55 §1 range classes
(all re-verified in wide_facts 2026-12-04, ranges identical,
must/when-free, all "plain"). Method: pyang facts only, profile
predicates in-generator, fresh reserved holdout first with zero
overlap, independent verification per batch, direct-to-main
commits, no Co-Authored-By trailer, $0 spend, no training.

Baseline: train 93,167 / dev 4,102 / holdouts 7,361; coverage
75,047 raw / 39,711 normalized (97.4% of the 77,026 goal).

## Batch 1 — Holdout-v56 (2026-12-04)

Generator: `gen_corpus_v56.py holdout`. RS from reserved
profiles only (plan §2): P157/P158, whose leaves are disjoint
from the train profiles' leaves by construction.

- total **120**: revised_schema 120 (P157 60 / P158 60)
- prompt-overlap dedupes: **0** — zero-overlap gate inside the
  generator (against all v1–v55 train/dev files, parts_v3–v55,
  holdout-v3–v55, held_out_v3, bench v1) passed before writing
- independent verification: `verify_v56_holdout.py` (fresh code:
  split field, reservation — P157/P158 only, zero overlap vs all
  other files, verdict re-evaluation by parsing the rule text
  and tested value(s) back out of every prompt):
  **120 checked, 0 errors** (first run clean)

Note: `gen_corpus_v56.py`, `verify_v56_holdout.py`,
`verify_v56_rs.py` and `verify_v56_common.py` were written after
the plan commit 7f147ee and are committed with this batch (same
as v20–v55); no v56 generation preceded the plan commit.

## Batch 2 — RS OSPFv3 rest-of-tree (2026-12-04)

Generator: `gen_corpus_v56.py rs_ospfv3_rest`. Profiles
P151–P156 (plan §2), 4 rules × 15 questions each.

- generated **360** records; prompt dedupes **0**
- final **360**: revised_schema 360 (allowed 225 / not_allowed
  135); splits train 335 / dev 25 — exactly the plan's
  group-quota prediction
- independent verification `verify_v56_rs.py` (fresh code: zero
  overlap vs prior files and holdout-v56, holdout-profile
  exclusion, verdict re-evaluation by parsing the rule text and
  tested value(s) back out of every prompt): **360 checked,
  0 errors** (first run clean)
