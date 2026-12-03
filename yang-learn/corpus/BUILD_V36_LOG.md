# Corpus v36 build log — DEPTH tranche 34 (RS, AAA second-subtree profiles)

Plan: `yang-learn/CORPUS_V36_PLAN.md` (committed before generation,
e2e9d69). RS profiles over the AAA second subtree v35 added
IV/SR/TE depth for (radius server / proxy / group server-private /
cache / attribute-list), deferred from v35 per its plan.
Profiles P79–P84 train, P85/P86 holdout. Method: pyang facts
only, profile predicates computed in-generator and re-evaluated
independently per batch, fresh reserved holdout first with zero
overlap, direct-to-main commits, no Co-Authored-By trailer,
$0 spend, no training.

Baseline: train 81,433 / dev 3,550 / holdouts 3,660; coverage
74,956 raw / 39,620 normalized (97.3% of the 77,026 goal).

## Batch 1 — Holdout-v36 (2026-12-03)

Generator: `gen_corpus_v36.py holdout`. RS from reserved
profiles only (plan §2): P85/P86, thresholds and question values
disjoint from the train profiles by construction.

- total **120**: revised_schema 120 (P85 60, P86 60)
- prompt-collision dedupes: 0 — zero-overlap gate inside the
  generator (against all v1–v35 train/dev files, parts_v3–
  parts_v35, holdout-v3–v35, held_out_v3, bench v1) passed
  before writing: 0 dropped
- independent verification: `verify_v36_holdout.py` (fresh code:
  split field, P85/P86-only reservation, zero overlap vs all
  other files, verdict re-evaluation by parsing the rule text
  and tested value(s) back out of each prompt):
  **120 checked, 0 errors** (first run clean)

Note: `gen_corpus_v36.py`, `verify_v36_holdout.py`,
`verify_v36_rs.py` and `verify_v36_common.py` were written
after the plan commit e2e9d69 and are committed with this batch
(same as v20–v35); no v36 generation preceded the plan commit.

## Batch 2 — RS AAA second subtree (2026-12-03)

Generator: `gen_corpus_v36.py rs_aaa2`. Six authored profiles
(P79–P84, plan §2), 4 rules each over the v35 range classes,
15 questions per rule. The plan's distinct-leaf-per-profile
guard removed the v23 P32-style in-profile collision by
construction (each profile targets at least four distinct
leaves; pair rules count both of their leaves).

- generated **360** records; prompt dedupe vs all prior files
  + holdout-v36: **0 dropped** — the plan's threshold/value
  design removed collisions by construction
- final **360**: revised_schema 360; verdicts allowed 216 /
  not_allowed 144; splits train 335 / dev 25 (group-ordered
  quota 24)
- independent verification `verify_v36_rs.py` (fresh code:
  zero overlap vs prior files and holdout-v36, holdout-profile
  exclusion, verdict re-evaluation by parsing the rule text
  and tested value(s) back out of each prompt):
  **360 checked, 0 errors** (first run clean); holdout-v36
  re-verified in the same session: **120 checked, 0 errors**

Generator fix disclosed: the first rs_aaa2 invocation failed
with a NameError (a leftover `_rs_profiles33` call and
`rs33`/`hrs33` scenario-group prefixes from the v33 template
the generator was adapted from) before any RS record was
written. The call and prefixes were corrected to the v36
forms, holdout-v36 was regenerated with `--force` (identical
prompts, only the scenario-group prefix changed to `hrs36`;
re-verified 120 / 0 errors) and batch 1 was amended before
pushing. No data labels changed.
