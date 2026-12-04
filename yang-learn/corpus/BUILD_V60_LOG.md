# Corpus v60 build log — DEPTH tranche 58 (RS, flow rest-of-tree profiles)

Plan: `yang-learn/CORPUS_V60_PLAN.md` (commit d321dea, committed
BEFORE any v60 generation). RS-only: authored profiles P167–P172
train, P173/P174 holdout, over 34 of the v59 §1 range classes
(all re-verified in wide_facts 2026-12-04, ranges identical,
must/when-free, all "plain"). Method: pyang facts only, profile
predicates in-generator, fresh reserved holdout first with zero
overlap, independent verification per batch, direct-to-main
commits, no Co-Authored-By trailer, $0 spend, no training.

Baseline: train 98,525 / dev 4,265 / holdouts 8,827; coverage
75,056 raw / 39,720 normalized (97.4% of the 77,026 goal).

## Batch 1 — Holdout-v60 (2026-12-04)

Generator: `gen_corpus_v60.py holdout`. RS from reserved
profiles only (plan §2): P173/P174, whose leaves are disjoint
from the train profiles' leaves by construction.

- total **120**: revised_schema 120 (P173 60 / P174 60)
- prompt-overlap dedupes: **0** — zero-overlap gate inside the
  generator (against all v1–v59 train/dev files, parts_v3–v59,
  holdout-v3–v59, held_out_v3, bench v1) passed before writing
- independent verification: `verify_v60_holdout.py` (fresh code:
  split field, reservation — P173/P174 only, zero overlap vs all
  other files, verdict re-evaluation by parsing the rule text
  and tested value(s) back out of every prompt):
  **120 checked, 0 errors** (first run clean)

Note: `gen_corpus_v60.py`, `verify_v60_holdout.py`,
`verify_v60_rs.py` and `verify_v60_common.py` were written after
the plan commit d321dea and are committed with this batch (same
as v20–v59 practice); no v60 generation preceded the plan commit.

## Batch 2 — RS flow rest-of-tree (2026-12-04)

Generator: `gen_corpus_v60.py rs_flow_rest`. Profiles
P167–P172 (plan §2), 4 rules × 15 questions each.

- generated **360** records; prompt dedupes **0**
- final **360**: revised_schema 360 (allowed 226 / not_allowed
  134); splits train 335 / dev 25 — exactly the plan's
  group-quota prediction
- independent verification `verify_v60_rs.py` (fresh code: zero
  overlap vs prior files and holdout-v60, holdout-profile
  exclusion, verdict re-evaluation by parsing the rule text and
  tested value(s) back out of every prompt): **360 checked,
  0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: n/a (RS — no yangson arbitration, plan method)
- prompt-collision dedupes: holdout 0, RS 0
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche — IV/SR/TE
  depth over this ground was v59; RS was deferred to here per
  the v59 plan §5; PM breadth exhausted at v21, PV NO_RENDERER

## Finalize (2026-12-04)

`gen_corpus_v60.py finalize` assembled the RS part (360) into
`train_v60_additions.jsonl` (**335**) and
`dev_v60_additions.jsonl` (**25**) and wrote
`manifest_v60_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v59
set + v60 train/dev additions): **75,056 raw / 39,720
normalized** (of 154,052 / 68,248 eligible; 75,056 raw =
97.4% of the 77,026-path 50% goal) — **flat vs v59**, exactly
as planned: every RS rule-target leaf was already evidenced
by v59.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v60 (gated in-generator; independently verified by
verify_v60_holdout.py / verify_v60_rs.py, all 0 errors). Git
freeze check: since the v59 coverage commit 1b50af3, only the
v60 plan, generator, verifiers and v60 files were created — no
v1–v59 corpus file, generator, or the scoped library was
touched (the untracked docs/CLARIFY_BENCHMARK_SCOPE.md and
outputs/ entries predate this build and are unrelated).

Corpus totals after v60: **train 98,525 + 335 = 98,860**;
dev (incl. base) 4,265 + 25 = 4,290; holdouts 8,827 + 120
(v60) = 8,947.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified; the same absence documented in v55 for
EIGRP, NHRP and Cisco-IOS-XE-ip), VRF_DEF_MUST, NO_RENDERER
for PV on the new families. MILESTONE: with v60 the flow
rest-of-tree has full IV/SR/TE/RS depth over all 158
yangson-arbitrable classes probed in v59 plan §1 (158
candidates, 0 NO-GO excluded at plan time); RS covers 34 of
the range classes (representative noun-distinct subset, the
standing RS pattern). Next frontiers: cross-family
compositions or new arbitrable ground. The 20,220 interface
facts at the reserved lists stay holdout-only by design, as
do the 2,300 non-interface facts in the v5/v6 reserved hash
slices.
Token counts not computed (tokenizer file absent on this VM,
same as v4–v59).
