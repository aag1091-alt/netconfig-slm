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

## Drops summary (whole build)

- prompt-collision dedupes: 0 (holdout 0 overlap, RS 0)
- yangson drops: n/a — RS records carry no yangson arbitration
  (profile predicates over pyang facts, v23–v42 precedent);
  every verdict independently re-evaluated, 0 errors
- ambiguous-schema exclusions: none new; the v43 enumeration
  class was excluded from RS targeting at plan time (plan §1),
  never generated
- relabels: 0; padding: none
- PM / PV / IV / SR / TE: not generated in this tranche —
  RS depth only per plan (PV NO_RENDERER)

## Finalize (2026-12-03)

`gen_corpus_v44.py finalize` assembled the RS part (360) into
`train_v44_additions.jsonl` (**335**) and
`dev_v44_additions.jsonl` (**25**) and wrote
`manifest_v44_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v43
set + v44 train/dev additions): **74,976 raw / 39,640
normalized** (of 154,052 / 68,248 eligible; 74,976 raw =
97.3% of the 77,026-path 50% goal) — **flat** vs v43, as the
plan predicted: every RS rule-target leaf was already
evidenced by v43; the tranche's gain is depth, not breadth.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v44 (gated in-generator; independently verified by
verify_v44_rs.py / verify_v44_holdout.py). Git freeze check:
since the v43 coverage commit f0bc32b, only v44 files were
created — no v1–v43 corpus file, generator, or the scoped
library was touched (the untracked docs/CLARIFY_BENCHMARK_SCOPE.md
and outputs/ entries predate this build and are unrelated).

Corpus totals after v44: **train 84,565 + 335 = 84,900**;
dev (incl. base) 3,746 + 25 = 3,771; holdouts 4,700 + 120
(v44) = 4,820.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified), VRF_DEF_MUST, NO_RENDERER for PV on
the new families. With v44 the IS-IS rest-of-tree has full
IV/SR/TE/RS depth on the v43 probe map. Next frontiers:
second passes for the remaining first-pass families (LISP
rest-of-tree, policy rest-of-tree), cross-family compositions,
or new arbitrable ground. The 20,220 interface facts at the
reserved lists stay holdout-only by design, as do the 2,300
non-interface facts in the v5/v6 reserved hash slices. Token
counts not computed (tokenizer file absent on this VM, same
as v4–v43).

Note: `gen_corpus_v44.py`, `verify_v44_holdout.py`,
`verify_v44_rs.py` and `verify_v44_common.py` were written
after the plan commit 2763ece and are committed with batch 1
(same as v20–v43); no v44 generation preceded the plan
commit. No generator fixes were needed during bring-up.
