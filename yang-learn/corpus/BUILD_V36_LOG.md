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

## Drops summary (whole build)

- yangson drops: n/a — RS records carry `validation:
  {tool: none}` (profile rules, not base schema; v23–v33
  precedent)
- prompt-collision dedupes: 0 (holdout 0 overlap, RS 0)
- ambiguous-schema exclusions: none new; the plan §1
  exclusions (duplicate-key classes, proxy client-list
  repetitions, unqualified members, union-typed leaves, all
  must/when facts) were excluded at plan time, never
  generated
- relabels: 0; padding: none
- PM / PV / IV / SR / TE: not generated in this tranche —
  RS depth only per plan (PV NO_RENDERER)

## Finalize (2026-12-03)

`gen_corpus_v36.py finalize` assembled the RS part (360) into
`train_v36_additions.jsonl` (**335**) and
`dev_v36_additions.jsonl` (**25**) and wrote
`manifest_v36_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v35 set
+ v36 train/dev additions): **74,956 raw / 39,620 normalized —
flat**, exactly as the plan predicted (of 154,052 / 68,248
eligible; 74,956 raw = 97.3% of the 77,026-path 50% goal).
Every RS rule-target leaf was already evidenced by v35; the
tranche's gain is depth, not breadth.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v36 (gated in-generator; independently verified by
verify_v36_rs.py / verify_v36_holdout.py). Git freeze check:
since the v35 coverage commit de27e50, only v36 files were
created — no v1–v35 corpus file, generator, or the scoped
library was touched (the untracked
docs/CLARIFY_BENCHMARK_SCOPE.md and outputs/ entries predate
this build and are unrelated).

Corpus totals after v36: **train 81,433 + 335 = 81,768**;
dev (incl. base) 3,550 + 25 = 3,575; holdouts 3,660 + 120
(v36) = 3,780.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified), VRF_DEF_MUST, NO_RENDERER for PV on the
new families. With v36 the AAA second subtree has full
IV/SR/TE/RS depth and the AAA tree is mined out on the current
probe map. Remaining frontiers need a fresh methodology call:
second-pass depth in earlier families (e.g. the crypto
rest-of-tree named in v28 §1 and the SNMP rest-of-tree named
in v30 §1), cross-family compositions, or new arbitrable
ground in other families' un-probed subtrees; the 20,220
interface facts at the reserved lists stay holdout-only by
design, as do the 2,300 non-interface facts in the v5/v6
reserved hash slices. Token counts not computed (tokenizer
file absent on this VM, same as v4–v35).
