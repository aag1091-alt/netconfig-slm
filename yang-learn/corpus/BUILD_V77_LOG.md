# Corpus v77 build log — DEPTH tranche 75 (RS, cef + device-tracking + vlan profiles)

Plan: `yang-learn/CORPUS_V77_PLAN.md` (commit 18c1e7ea, committed
BEFORE any v77 generation). RS only for the v76 cef /
device-tracking / vlan ground: authored profiles P231–P236 train,
P237/P238 holdout. Method: pyang facts only, fresh reserved holdout
first with zero overlap, independent verification per batch,
direct-to-main commits, no Co-Authored-By trailer, $0 spend, no
training.

Baseline: train 108,063 / dev 4,945 / holdouts 11,816; coverage
75,085 raw / 39,749 normalized (97.4% of the 77,026 goal).

## Batch 1 — Holdout-v77 (2026-12-05)

Generator: `gen_corpus_v77.py holdout`. RS profiles P237/P238 only
(plan §2 reservations; holdout profiles touch only leaves unused in
train).

- total **120**: revised_schema 120 (P237 60 / P238 60)
- prompt-overlap dedupes: **0** — zero-overlap gate inside the
  generator (against all v1–v76 train/dev files, parts_v3–v76,
  holdout-v3–v76, held_out_v3, bench v1) passed before writing
- independent verification: `verify_v77_holdout.py` (fresh code:
  split field, reservation — P237/P238 only, zero overlap vs all
  other files, every verdict re-evaluated from the prompt text):
  **120 checked, 0 errors** (first run clean)

Note: `gen_corpus_v77.py`, `verify_v77_holdout.py`,
`verify_v77_rs.py` and `verify_v77_common.py` were written after
the plan commit 18c1e7ea and are committed with this batch (same
as v20–v76 practice); no v77 generation preceded the plan commit.
One generator bring-up fix, disclosed: the first holdout
invocation failed before any record was written because the
section replacement had dropped the generic `_rs_records` helper
from the v75 template; the helper was restored verbatim, no
labels changed.
