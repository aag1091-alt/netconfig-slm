# Corpus v54 build log — DEPTH tranche 52 (RS, LISP unprobed-ground profiles)

Plan: `yang-learn/CORPUS_V54_PLAN.md` (commit 90eda1d, committed
BEFORE any v54 generation). RS-only: authored profiles P143–P148
train, P149/P150 holdout, over 32 of the v53 §1 range classes.
Method: pyang facts only, in-generator declarative predicates,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training.

Baseline: train 89,648 / dev 4,024 / holdouts 6,397; coverage
75,034 raw / 39,698 normalized (97.4% of the 77,026 goal).

Pre-generation re-verification (plan §1): all 32 chosen classes
re-checked in `gen_corpus_v4.wide_facts` (2026-12-03) — every
path present, type/range identical to the v53 §1 yangson-probed
values, must/when-free in every case.

## Batch 1 — Holdout-v54 (2026-12-03)

Generator: `gen_corpus_v54.py holdout`. RS profiles P149/P150
only, split `held_out_v54`.

- total **120**: revised_schema 120 (P149 60 / P150 60)
- prompt-overlap dedupes: 0 — zero-overlap gate inside the
  generator (against all v1–v53 train/dev files, parts_v3–v53,
  holdout-v3–v53, held_out_v3, bench v1) passed before writing
- independent verification: `verify_v54_holdout.py` (fresh code:
  split field, reservation — no other profile ids, zero overlap
  vs all other files, every verdict re-evaluated from prompt
  text by `verify_v54_common.evaluate_rs`): **120 checked,
  0 errors** (first run clean)

Note: `gen_corpus_v54.py`, `verify_v54_rs.py`,
`verify_v54_holdout.py` and `verify_v54_common.py` were written
after the plan commit 90eda1d and are committed with this batch
(same as v20–v53); no v54 generation preceded the plan commit.

## Batch 2 — RS LISP unprobed ground (2026-12-03)

Generator: `gen_corpus_v54.py rs_lisp_unprobed`. Profiles
P143–P148, 4 rules × 15 questions each.

- generated **360** records; prompt dedupes **0**
- final **360**: revised_schema 360 (allowed 220 / not_allowed
  140); splits train 335 / dev 25 (exactly the plan's quota-24
  expectation)
- independent verification `verify_v54_rs.py` (fresh code: zero
  overlap vs prior files and holdout-v54, holdout-profile
  exclusion, every verdict re-evaluated from prompt text):
  **360 checked, 0 errors** (first run clean)

## Drops summary (whole build)

- prompt-collision dedupes: 0 (holdout 0, RS 0) — the plan's
  distinct-leaf-per-profile guard removed the v23 P32-style
  in-profile collision by construction, and holdout thresholds /
  question values are disjoint from the train profiles' per leaf
- yangson drops: n/a — RS records carry `validation: {tool:
  none}` (profile rules, not base schema; every prior RS tranche)
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  RS-only per plan (PV NO_RENDERER)

## Finalize (2026-12-03)

`gen_corpus_v54.py finalize` assembled the RS part (360) into
`train_v54_additions.jsonl` (**335**) and
`dev_v54_additions.jsonl` (**25**) and wrote
`manifest_v54_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v53 set
+ v54 train/dev additions): **75,034 raw / 39,698 normalized**
(of 154,052 / 68,248 eligible; 75,034 raw = 97.4% of the
77,026-path 50% goal) — **flat vs v53, by design**: every RS
rule-target leaf was already evidenced by v53.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v54 (gated in-generator; independently verified by
verify_v54_holdout.py / verify_v54_rs.py). Git freeze check:
since the v53 coverage commit c1c0ecd, only the v54 plan and
v54 files were created — no v1–v53 corpus file, generator, or
the scoped library was touched (the untracked
docs/CLARIFY_BENCHMARK_SCOPE.md and outputs/ entries predate
this build and are unrelated).

Corpus totals after v54: **train 89,648 + 335 = 89,983**;
dev (incl. base) 4,024 + 25 = 4,049; holdouts 6,397 + 120
(v54) = 6,517.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified), VRF_DEF_MUST, NO_RENDERER for PV on the
new families. MILESTONE: with v54 the LISP unprobed ground has
full IV/SR/TE/RS depth and the LISP tree is mined out on the
current probe maps (v24/v25 + v45/v46 + v53/v54). Next
frontiers: cross-family compositions, or new arbitrable ground
(fresh probes into un-probed subtrees of other families). The
20,220 interface facts at the reserved lists stay holdout-only
by design, as do the 2,300 non-interface facts in the v5/v6
reserved hash slices.
Token counts not computed (tokenizer file absent on this VM,
same as v4–v53).
