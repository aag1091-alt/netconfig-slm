# Corpus v44 build log — DEPTH tranche 42 (RS, IS-IS rest-of-tree profiles)

Plan: `yang-learn/CORPUS_V44_PLAN.md` (commit 2763ece, committed
BEFORE any v44 generation). RS profiles over the IS-IS
rest-of-tree ground v43 added IV/SR/TE depth for, deferred from
v43 per its plan (the v41→v42 pattern). Profiles P111–P116
train, P117/P118 holdout. Method: pyang facts only, profile
predicates computed in-generator and re-evaluated independently
per batch, fresh reserved holdout first with zero overlap,
direct-to-main commits, no Co-Authored-By trailer, $0 spend, no
training.

Baseline: train 84,565 / dev 3,746 / holdouts 4,700; coverage
74,976 raw / 39,640 normalized (97.3% of the 77,026 goal).

Pre-generation re-verification (plan §1): all 22 v43 §1 range
paths re-checked in the wide pyang supply — every path present
exactly once (two via the transparent→full path index), type/
range identical to the v43 §1 yangson-probed values,
must/when-free on every leaf. The generator resolves source
modules through that index (the v43 _src_for pattern).

## Batch 1 — Holdout-v44 (2026-12-03)

Generator: `gen_corpus_v44.py holdout`. RS from reserved
profiles only (plan §2): P117/P118, thresholds and question
values disjoint from the train profiles by construction.

- total **120**: revised_schema 120 (P117 60, P118 60)
- prompt-collision dedupes: 0 — zero-overlap gate inside the
  generator (against all v1–v43 train/dev files, parts_v3–
  parts_v43, holdout-v3–v43, held_out_v3, bench v1) passed
  before writing: 0 dropped
- independent verification: `verify_v44_holdout.py` (fresh
  code: split field, P117/P118-only reservation, zero overlap
  vs all other files, verdict re-evaluation by parsing the
  rule text and tested value(s) back out of each prompt):
  **120 checked, 0 errors** (first run clean)

Note: `gen_corpus_v44.py`, `verify_v44_holdout.py`,
`verify_v44_rs.py` and `verify_v44_common.py` were written
after the plan commit 2763ece and are committed with this
batch (same as v20–v43); no v44 generation preceded the plan
commit. No generator fixes were needed during bring-up.

## Batch 2 — RS IS-IS rest-of-tree (2026-12-03)

Generator: `gen_corpus_v44.py rs_isis_rest`. Six authored
profiles (P111–P116, plan §2), 4 rules each over the 22 v43 §1
range classes (all 22 used across the 8 profiles), 15
questions per rule. The plan's distinct-leaf-per-profile guard
removed the v23 P32-style in-profile collision by construction
(each profile targets at least four distinct leaves; pair
rules count both leaves).

- generated **360** records; prompt dedupe vs all prior files
  + holdout-v44: **0 dropped**
- final **360**: revised_schema 360; verdicts allowed 224 /
  not_allowed 136; splits train 335 / dev 25 (group-ordered
  quota 24)
- independent verification `verify_v44_rs.py` (fresh code:
  zero overlap vs prior files and holdout-v44, holdout-profile
  exclusion, verdict re-evaluation by parsing the rule text
  and tested value(s) back out of each prompt): **360
  checked, 0 errors** (first run clean); holdout-v44
  re-verified in the same session: **120 checked, 0 errors**
