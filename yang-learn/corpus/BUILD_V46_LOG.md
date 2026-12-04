# Corpus v46 build log — DEPTH tranche 44 (RS, LISP rest-of-tree profiles)

Plan: `yang-learn/CORPUS_V46_PLAN.md` (commit 64cf4b3, committed
BEFORE any v46 generation). RS profiles over the LISP
rest-of-tree ground v45 added IV/SR/TE depth for, deferred from
v45 per its plan (the v43→v44 pattern). Profiles P119–P124
train, P125/P126 holdout. Method: pyang facts only, profile
predicates computed in-generator and re-evaluated independently
per batch, fresh reserved holdout first with zero overlap,
direct-to-main commits, no Co-Authored-By trailer, $0 spend, no
training.

Baseline: train 85,252 / dev 3,797 / holdouts 4,931; coverage
74,981 raw / 39,645 normalized (97.3% of the 77,026 goal).

Pre-generation re-verification (plan §1): all 25 v45 §1 range
paths re-checked in the wide pyang supply — every path present,
type/range identical to the v45 §1 yangson-probed values,
must/when-free on every leaf. The generator resolves source
modules through the transparent→full path index with a
src_modules_any fallback (the v45 _src_for pattern).

## Batch 1 — Holdout-v46 (2026-12-03)

Generator: `gen_corpus_v46.py holdout`. RS from reserved
profiles only (plan §2): P125/P126, thresholds and question
values disjoint from the train profiles by construction.

- total **120**: revised_schema 120 (P125 60, P126 60)
- prompt-collision dedupes: 0 — zero-overlap gate inside the
  generator (against all v1–v45 train/dev files, parts_v3–
  parts_v45, holdout-v3–v45, held_out_v3, bench v1) passed
  before writing: 0 dropped
- independent verification: `verify_v46_holdout.py` (fresh
  code: split field, P125/P126-only reservation, zero overlap
  vs all other files, verdict re-evaluation by parsing the
  rule text and tested value(s) back out of each prompt):
  **120 checked, 0 errors** (first run clean)

Note: `gen_corpus_v46.py`, `verify_v46_holdout.py`,
`verify_v46_rs.py` and `verify_v46_common.py` were written
after the plan commit 64cf4b3 and are committed with this
batch (same as v20–v45); no v46 generation preceded the plan
commit. No generator fixes were needed during bring-up.

## Batch 2 — RS LISP rest-of-tree (2026-12-03)

Generator: `gen_corpus_v46.py rs_lisp_rest`. Six authored
profiles (P119–P124, plan §2), 4 rules each over the 25 v45 §1
range classes (all 25 used across the 8 profiles), 15
questions per rule. The plan's distinct-leaf-per-profile guard
removed the v23 P32-style in-profile collision by construction
(each profile targets at least four distinct leaves; pair
rules count both leaves).

- generated **360** records; prompt dedupe vs all prior files
  + holdout-v46: **0 dropped**
- final **360**: revised_schema 360; verdicts allowed 220 /
  not_allowed 140; splits train 335 / dev 25 (group-ordered
  quota 24)
- independent verification `verify_v46_rs.py` (fresh code:
  zero overlap vs prior files and holdout-v46, holdout-profile
  exclusion, verdict re-evaluation by parsing the rule text
  and tested value(s) back out of each prompt): **360
  checked, 0 errors** (first run clean); holdout-v46
  re-verified in the same session: **120 checked, 0 errors**
