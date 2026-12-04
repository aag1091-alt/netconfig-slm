# Corpus v58 build log — DEPTH tranche 56 (RS, router OSPF rest-of-tree profiles)

Plan: `yang-learn/CORPUS_V58_PLAN.md` (commit 395d91e, committed
BEFORE any v58 generation). RS-only: authored profiles P159–P164
train, P165/P166 holdout, over 34 of the v57 §1 range classes
(all re-verified in wide_facts 2026-12-04, ranges identical,
must/when-free, all "plain"). Method: pyang facts only, profile
predicates in-generator, fresh reserved holdout first with zero
overlap, independent verification per batch, direct-to-main
commits, no Co-Authored-By trailer, $0 spend, no training.

Baseline: train 95,687 / dev 4,187 / holdouts 8,089; coverage
75,047 raw / 39,711 normalized (97.4% of the 77,026 goal).

## Batch 1 — Holdout-v58 (2026-12-04)

Generator: `gen_corpus_v58.py holdout`. RS from reserved
profiles only (plan §2): P165/P166, whose leaves are disjoint
from the train profiles' leaves by construction.

- total **120**: revised_schema 120 (P165 60 / P166 60)
- prompt-overlap dedupes: **0** — zero-overlap gate inside the
  generator (against all v1–v57 train/dev files, parts_v3–v57,
  holdout-v3–v57, held_out_v3, bench v1) passed before writing
- independent verification: `verify_v58_holdout.py` (fresh code:
  split field, reservation — P165/P166 only, zero overlap vs all
  other files, verdict re-evaluation by parsing the rule text
  and tested value(s) back out of every prompt):
  **120 checked, 0 errors** (first run clean)

Note: `gen_corpus_v58.py`, `verify_v58_holdout.py`,
`verify_v58_rs.py` and `verify_v58_common.py` were written after
the plan commit 395d91e and are committed with this batch (same
as v20–v57 practice); no v58 generation preceded the plan commit.
