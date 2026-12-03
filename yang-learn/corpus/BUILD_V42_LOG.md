# Corpus v42 build log — DEPTH tranche 40 (RS, SNMP rest-of-tree profiles)

Plan: `yang-learn/CORPUS_V42_PLAN.md` (committed before
generation, 7c1621e). RS profiles over the SNMP rest-of-tree
ground v41 added IV/SR/TE depth for, deferred from v41 per its
plan (the v30→v31 / v37→v38 / v39→v40 pattern). Profiles
P103–P108 train, P109/P110 holdout. Method: pyang facts only,
profile predicates computed in-generator and re-evaluated
independently per batch, fresh reserved holdout first with
zero overlap, direct-to-main commits, no Co-Authored-By
trailer, $0 spend, no training.

Baseline: train 83,900 / dev 3,695 / holdouts 4,480; coverage
74,973 raw / 39,637 normalized (97.3% of the 77,026 goal).

Pre-generation re-verification (plan §1): all 18 v41 §1 range
paths re-checked in the wide pyang supply — every path present
exactly once via the transparent→full path index, type/range
identical to the v41 §1 yangson-probed values, must/when-free
on every leaf. The generator resolves source modules through
that index (the v41 _src_for pattern; the transparent paths
elide choice/case segments, so the v40 direct-lookup form does
not apply here).

## Batch 1 — Holdout-v42 (2026-12-03)

Generator: `gen_corpus_v42.py holdout`. RS from reserved
profiles only (plan §2): P109/P110, thresholds and question
values disjoint from the train profiles by construction.

- total **120**: revised_schema 120 (P109 60, P110 60)
- prompt-collision dedupes: 0 — zero-overlap gate inside the
  generator (against all v1–v41 train/dev files, parts_v3–
  parts_v41, holdout-v3–v41, held_out_v3, bench v1) passed
  before writing: 0 dropped
- independent verification: `verify_v42_holdout.py` (fresh
  code: split field, P109/P110-only reservation, zero overlap
  vs all other files, verdict re-evaluation by parsing the
  rule text and tested value(s) back out of each prompt):
  **120 checked, 0 errors** (first run clean)

Note: `gen_corpus_v42.py`, `verify_v42_holdout.py`,
`verify_v42_rs.py` and `verify_v42_common.py` were written
after the plan commit 7c1621e and are committed with this
batch (same as v20–v41); no v42 generation preceded the plan
commit. No generator fixes were needed during bring-up.

## Batch 2 — RS SNMP rest-of-tree (2026-12-03)

Generator: `gen_corpus_v42.py rs_snmp_rest`. Six authored
profiles (P103–P108, plan §2), 4 rules each over the 18 v41 §1
range classes (all 18 used across the 8 profiles), 15
questions per rule. The plan's distinct-leaf-per-profile guard
removed the v23 P32-style in-profile collision by construction
(each profile targets at least four distinct leaves; pair
rules count both leaves).

- generated **360** records; prompt dedupe vs all prior files
  + holdout-v42: **0 dropped**
- final **360**: revised_schema 360; verdicts allowed 217 /
  not_allowed 143; splits train 335 / dev 25 (group-ordered
  quota 24)
- independent verification `verify_v42_rs.py` (fresh code:
  zero overlap vs prior files and holdout-v42, holdout-profile
  exclusion, verdict re-evaluation by parsing the rule text
  and tested value(s) back out of each prompt): **360
  checked, 0 errors** (first run clean); holdout-v42
  re-verified in the same session: **120 checked, 0 errors**

## Drops summary (whole build)

- prompt-collision dedupes: 0 (holdout 0 overlap, RS 0)
- yangson drops: n/a — RS records carry no yangson arbitration
  (profile predicates over pyang facts, v23–v40 precedent);
  every verdict independently re-evaluated, 0 errors
- ambiguous-schema exclusions: none new; the v41 enum/pattern/
  length specials and duplicate-key specials were excluded
  from RS targeting at plan time (plan §1), never generated
- relabels: 0; padding: none
- PM / PV / IV / SR / TE: not generated in this tranche —
  RS depth only per plan (PV NO_RENDERER)

## Finalize (2026-12-03)

`gen_corpus_v42.py finalize` assembled the RS part (360) into
`train_v42_additions.jsonl` (**335**) and
`dev_v42_additions.jsonl` (**25**) and wrote
`manifest_v42_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v41
set + v42 train/dev additions): **74,973 raw / 39,637
normalized** (of 154,052 / 68,248 eligible; 74,973 raw =
97.3% of the 77,026-path 50% goal) — **flat** vs v41, as the
plan predicted: every RS rule-target leaf was already
evidenced by v41; the tranche's gain is depth, not breadth.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v42 (gated in-generator; independently verified by
verify_v42_rs.py / verify_v42_holdout.py). Git freeze check:
since the v41 coverage commit 8af50e6, only v42 files were
created — no v1–v41 corpus file, generator, or the scoped
library was touched (the untracked docs/CLARIFY_BENCHMARK_SCOPE.md
and outputs/ entries predate this build and are unrelated).

Corpus totals after v42: **train 83,900 + 335 = 84,235**;
dev (incl. base) 3,695 + 25 = 3,720; holdouts 4,480 + 120
(v42) = 4,600.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified), VRF_DEF_MUST, NO_RENDERER for PV on
the new families. With v42 the SNMP rest-of-tree has full
IV/SR/TE/RS depth on the v41 probe map. Next frontiers:
cross-family compositions, second-pass depth in other
families, or new arbitrable ground. The 20,220 interface
facts at the reserved lists stay holdout-only by design, as
do the 2,300 non-interface facts in the v5/v6 reserved hash
slices. Token counts not computed (tokenizer file absent on
this VM, same as v4–v41).
