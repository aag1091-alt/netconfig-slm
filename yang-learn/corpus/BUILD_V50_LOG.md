# Corpus v50 build log — DEPTH tranche 48 (RS, policy new-ground profiles)

Plan: `yang-learn/CORPUS_V50_PLAN.md` (commit 6650b89, committed
BEFORE any v50 generation). RS profiles over the policy new
ground v49 added IV/SR/TE depth for, deferred from v49 per its
plan (the v47→v48 pattern). Profiles P135–P140 train, P141/P142
holdout. Method: pyang facts only, profile predicates computed
in-generator and re-evaluated independently per batch, fresh
reserved holdout first with zero overlap, direct-to-main
commits, no Co-Authored-By trailer, $0 spend, no training.

Baseline: train 86,782 / dev 3,900 / holdouts 5,421; coverage
74,994 raw / 39,658 normalized (97.3% of the 77,026 goal).

Pre-generation re-verification (plan §1): all 25 v49 §1 range
paths re-checked in the wide pyang supply — every path present,
type/range identical to the v49 §1 yangson-probed values,
must/when-free on every leaf.

## Batch 1 — Holdout-v50 (2026-12-03)

Generator: `gen_corpus_v50.py holdout`. RS from reserved
profiles only (plan §2): P141/P142, thresholds and question
values disjoint from the train profiles by construction.

- total **120**: revised_schema 120 (P141 60, P142 60)
- prompt-collision dedupes: 0 — zero-overlap gate inside the
  generator (against all v1–v49 train/dev files, parts_v3–
  parts_v49, holdout-v3–v49, held_out_v3, bench v1) passed
  before writing: 0 dropped
- independent verification: `verify_v50_holdout.py` (fresh
  code: split field, P141/P142-only reservation, zero overlap
  vs all other files, verdict re-evaluation by parsing the
  rule text and tested value(s) back out of each prompt):
  **120 checked, 0 errors** (first run clean)

Note: `gen_corpus_v50.py`, `verify_v50_holdout.py`,
`verify_v50_rs.py` and `verify_v50_common.py` were written
after the plan commit 6650b89 and are committed with this
batch (same as v20–v49); no v50 generation preceded the plan
commit. No generator fixes were needed during bring-up.

## Batch 2 — RS policy new ground (2026-12-03)

Generator: `gen_corpus_v50.py rs_policy_new`. Six authored
profiles (P135–P140, plan §2), 4 rules each over the 25 v49 §1
range classes (all 25 used across the 8 profiles), 15
questions per rule. The plan's distinct-leaf-per-profile guard
removed the v23 P32-style in-profile collision by construction
(each profile targets at least four distinct leaves; pair
rules count both leaves).

- generated **360** records; prompt dedupe vs all prior files
  + holdout-v50: **0 dropped**
- final **360**: revised_schema 360; verdicts allowed 230 /
  not_allowed 130; splits train 335 / dev 25 (group-ordered
  quota 24)
- independent verification `verify_v50_rs.py` (fresh code:
  zero overlap vs prior files and holdout-v50, holdout-profile
  exclusion, verdict re-evaluation by parsing the rule text
  and tested value(s) back out of each prompt): **360
  checked, 0 errors** (first run clean); holdout-v50
  re-verified in the same session: **120 checked, 0 errors**

## Drops summary (whole build)

- prompt-collision dedupes: 0 (holdout 0 overlap, RS 0)
- yangson drops: n/a — RS records carry no yangson arbitration
  (profile predicates over pyang facts, v23–v49 precedent);
  every verdict independently re-evaluated, 0 errors
- ambiguous-schema exclusions: none new; the v49 §1
  enumeration / pattern / length / union classes were excluded
  from RS targeting at plan time (plan §1), never generated
- relabels: 0; padding: none
- PM / PV / IV / SR / TE: not generated in this tranche —
  RS depth only per plan (PV NO_RENDERER)

