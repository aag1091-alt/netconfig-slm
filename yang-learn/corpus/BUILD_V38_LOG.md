# Corpus v38 build log — DEPTH tranche 36 (RS, crypto rest-of-tree profiles)

Plan: `yang-learn/CORPUS_V38_PLAN.md` (committed before
generation, b07305e). RS profiles over the crypto rest-of-tree
v37 added IV/SR/TE depth for (ipsec, isakmp, dynamic-map, ssl,
pki, gdoi, map), deferred from v37 per its plan. Profiles
P87–P92 train, P93/P94 holdout. Method: pyang facts only,
profile predicates computed in-generator and re-evaluated
independently per batch, fresh reserved holdout first with zero
overlap, direct-to-main commits, no Co-Authored-By trailer,
$0 spend, no training.

Baseline: train 82,290 / dev 3,597 / holdouts 3,944; coverage
74,965 raw / 39,629 normalized (97.3% of the 77,026 goal).

## Batch 1 — Holdout-v38 (2026-12-03)

Generator: `gen_corpus_v38.py holdout`. RS from reserved
profiles only (plan §2): P93/P94, thresholds and question values
disjoint from the train profiles by construction.

- total **120**: revised_schema 120 (P93 60, P94 60)
- prompt-collision dedupes: 0 — zero-overlap gate inside the
  generator (against all v1–v37 train/dev files, parts_v3–
  parts_v37, holdout-v3–v37, held_out_v3, bench v1) passed
  before writing: 0 dropped
- independent verification: `verify_v38_holdout.py` (fresh code:
  split field, P93/P94-only reservation, zero overlap vs all
  other files, verdict re-evaluation by parsing the rule text
  and tested value(s) back out of each prompt):
  **120 checked, 0 errors** (first run clean)

Note: `gen_corpus_v38.py`, `verify_v38_holdout.py`,
`verify_v38_rs.py` and `verify_v38_common.py` were written
after the plan commit b07305e and are committed with this batch
(same as v20–v37); no v38 generation preceded the plan commit.

## Batch 2 — RS crypto rest-of-tree (2026-12-03)

Generator: `gen_corpus_v38.py rs_crypto_rest`. Six authored
profiles (P87–P92, plan §2), 4 rules each over the v37 range
classes, 15 questions per rule. The plan's
distinct-leaf-per-profile guard removed the v23 P32-style
in-profile collision by construction (each profile targets at
least four distinct leaves; pair rules count both leaves).

- generated **360** records; prompt dedupe vs all prior files
  + holdout-v38: **0 dropped**
- final **360**: revised_schema 360; verdicts allowed 223 /
  not_allowed 137; splits train 335 / dev 25 (group-ordered
  quota 24)
- independent verification `verify_v38_rs.py` (fresh code:
  zero overlap vs prior files and holdout-v38, holdout-profile
  exclusion, verdict re-evaluation by parsing the rule text
  and tested value(s) back out of each prompt):
  **360 checked, 0 errors** (first run clean); holdout-v38
  re-verified in the same session: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: n/a — RS records carry `validation:
  {tool: none}` (profile rules, not base schema; v23–v36
  precedent)
- prompt-collision dedupes: 0 (holdout 0 overlap, RS 0)
- ambiguous-schema exclusions: none new; the plan §1
  exclusions (duplicate-key classes, union-typed leaves, all
  must/when facts) were excluded at plan time, never generated
- relabels: 0; padding: none
- PM / PV / IV / SR / TE: not generated in this tranche —
  RS depth only per plan (PV NO_RENDERER)

## Finalize (2026-12-03)

`gen_corpus_v38.py finalize` assembled the RS part (360) into
`train_v38_additions.jsonl` (**335**) and
`dev_v38_additions.jsonl` (**25**) and wrote
`manifest_v38_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v37 set
+ v38 train/dev additions): **74,965 raw / 39,629 normalized —
flat**, exactly as the plan predicted (of 154,052 / 68,248
eligible; 74,965 raw = 97.3% of the 77,026-path 50% goal).
Every RS rule-target leaf was already evidenced by v37; the
tranche's gain is depth, not breadth.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v38 (gated in-generator; independently verified by
verify_v38_rs.py / verify_v38_holdout.py). Git freeze check:
since the v37 coverage commit ac5f101, only v38 files were
created — no v1–v37 corpus file, generator, or the scoped
library was touched (the untracked
docs/CLARIFY_BENCHMARK_SCOPE.md and outputs/ entries predate
this build and are unrelated).

Corpus totals after v38: **train 82,290 + 335 = 82,625**;
dev (incl. base) 3,597 + 25 = 3,622; holdouts 3,944 + 120
(v38) = 4,064.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified), VRF_DEF_MUST, NO_RENDERER for PV on the
new families. With v38 the crypto rest-of-tree has full
IV/SR/TE/RS depth. Remaining frontiers: the v37 §1 probed-GO
headroom classes (second-pass depth in the same tree), the
SNMP rest-of-tree named in v30 §1, cross-family compositions,
or new arbitrable ground; the 20,220 interface facts at the
reserved lists stay holdout-only by design, as do the 2,300
non-interface facts in the v5/v6 reserved hash slices.
Token counts not computed (tokenizer file absent on this VM,
same as v4–v37).
