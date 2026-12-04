# Corpus v48 build log — DEPTH tranche 46 (RS, policy rest-of-tree profiles)

Plan: `yang-learn/CORPUS_V48_PLAN.md` (commit ae7d262, committed
BEFORE any v48 generation). RS profiles over the policy
rest-of-tree ground v47 added IV/SR/TE depth for, deferred from
v47 per its plan (the v45→v46 pattern). Profiles P127–P132
train, P133/P134 holdout. Method: pyang facts only, profile
predicates computed in-generator and re-evaluated independently
per batch, fresh reserved holdout first with zero overlap,
direct-to-main commits, no Co-Authored-By trailer, $0 spend, no
training.

Baseline: train 86,009 / dev 3,849 / holdouts 5,165; coverage
74,982 raw / 39,646 normalized (97.3% of the 77,026 goal).

Pre-generation re-verification (plan §1): all 22 v47 §1 range
paths re-checked in the wide pyang supply — every path present,
type/range identical to the v47 §1 yangson-probed values,
must/when-free on every leaf.

## Batch 1 — Holdout-v48 (2026-12-03)

Generator: `gen_corpus_v48.py holdout`. RS from reserved
profiles only (plan §2): P133/P134, thresholds and question
values disjoint from the train profiles by construction.

- total **120**: revised_schema 120 (P133 60, P134 60)
- prompt-collision dedupes: 0 — zero-overlap gate inside the
  generator (against all v1–v47 train/dev files, parts_v3–
  parts_v47, holdout-v3–v47, held_out_v3, bench v1) passed
  before writing: 0 dropped
- independent verification: `verify_v48_holdout.py` (fresh
  code: split field, P133/P134-only reservation, zero overlap
  vs all other files, verdict re-evaluation by parsing the
  rule text and tested value(s) back out of each prompt):
  **120 checked, 0 errors** (first run clean)

Note: `gen_corpus_v48.py`, `verify_v48_holdout.py`,
`verify_v48_rs.py` and `verify_v48_common.py` were written
after the plan commit ae7d262 and are committed with this
batch (same as v20–v47); no v48 generation preceded the plan
commit. No generator fixes were needed during bring-up.

## Batch 2 — RS policy rest-of-tree (2026-12-03)

Generator: `gen_corpus_v48.py rs_policy_rest`. Six authored
profiles (P127–P132, plan §2), 4 rules each over the 22 v47 §1
range classes (all 22 used across the 8 profiles), 15
questions per rule. The plan's distinct-leaf-per-profile guard
removed the v23 P32-style in-profile collision by construction
(each profile targets at least four distinct leaves; pair
rules count both leaves).

- generated **360** records; prompt dedupe vs all prior files
  + holdout-v48: **0 dropped**
- final **360**: revised_schema 360; verdicts allowed 232 /
  not_allowed 128; splits train 335 / dev 25 (group-ordered
  quota 24)
- independent verification `verify_v48_rs.py` (fresh code:
  zero overlap vs prior files and holdout-v48, holdout-profile
  exclusion, verdict re-evaluation by parsing the rule text
  and tested value(s) back out of each prompt): **360
  checked, 0 errors** (first run clean); holdout-v48
  re-verified in the same session: **120 checked, 0 errors**

## Drops summary (whole build)

- prompt-collision dedupes: 0 (holdout 0 overlap, RS 0)
- yangson drops: n/a — RS records carry no yangson arbitration
  (profile predicates over pyang facts, v23–v46 precedent);
  every verdict independently re-evaluated, 0 errors
- ambiguous-schema exclusions: none new; the v47 §1
  enumeration / pattern / length / union classes were excluded
  from RS targeting at plan time (plan §1), never generated
- relabels: 0; padding: none
- PM / PV / IV / SR / TE: not generated in this tranche —
  RS depth only per plan (PV NO_RENDERER)
