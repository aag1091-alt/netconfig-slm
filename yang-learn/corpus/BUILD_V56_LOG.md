# Corpus v56 build log — DEPTH tranche 54 (RS, OSPFv3 rest-of-tree profiles)

Plan: `yang-learn/CORPUS_V56_PLAN.md` (commit 7f147ee, committed
BEFORE any v56 generation). RS-only: authored profiles P151–P156
train, P157/P158 holdout, over 34 of the v55 §1 range classes
(all re-verified in wide_facts 2026-12-04, ranges identical,
must/when-free, all "plain"). Method: pyang facts only, profile
predicates in-generator, fresh reserved holdout first with zero
overlap, independent verification per batch, direct-to-main
commits, no Co-Authored-By trailer, $0 spend, no training.

Baseline: train 93,167 / dev 4,102 / holdouts 7,361; coverage
75,047 raw / 39,711 normalized (97.4% of the 77,026 goal).

## Batch 1 — Holdout-v56 (2026-12-04)

Generator: `gen_corpus_v56.py holdout`. RS from reserved
profiles only (plan §2): P157/P158, whose leaves are disjoint
from the train profiles' leaves by construction.

- total **120**: revised_schema 120 (P157 60 / P158 60)
- prompt-overlap dedupes: **0** — zero-overlap gate inside the
  generator (against all v1–v55 train/dev files, parts_v3–v55,
  holdout-v3–v55, held_out_v3, bench v1) passed before writing
- independent verification: `verify_v56_holdout.py` (fresh code:
  split field, reservation — P157/P158 only, zero overlap vs all
  other files, verdict re-evaluation by parsing the rule text
  and tested value(s) back out of every prompt):
  **120 checked, 0 errors** (first run clean)

Note: `gen_corpus_v56.py`, `verify_v56_holdout.py`,
`verify_v56_rs.py` and `verify_v56_common.py` were written after
the plan commit 7f147ee and are committed with this batch (same
as v20–v55); no v56 generation preceded the plan commit.

## Batch 2 — RS OSPFv3 rest-of-tree (2026-12-04)

Generator: `gen_corpus_v56.py rs_ospfv3_rest`. Profiles
P151–P156 (plan §2), 4 rules × 15 questions each.

- generated **360** records; prompt dedupes **0**
- final **360**: revised_schema 360 (allowed 225 / not_allowed
  135); splits train 335 / dev 25 — exactly the plan's
  group-quota prediction
- independent verification `verify_v56_rs.py` (fresh code: zero
  overlap vs prior files and holdout-v56, holdout-profile
  exclusion, verdict re-evaluation by parsing the rule text and
  tested value(s) back out of every prompt): **360 checked,
  0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: n/a (RS — no yangson arbitration, plan method)
- prompt-collision dedupes: holdout 0, RS 0
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche — IV/SR/TE
  depth over this ground was v55; RS was deferred to here per
  the v55 plan §5; PM breadth exhausted at v21, PV NO_RENDERER

## Finalize (2026-12-04)

`gen_corpus_v56.py finalize` assembled the RS part (360) into
`train_v56_additions.jsonl` (**335**) and
`dev_v56_additions.jsonl` (**25**) and wrote
`manifest_v56_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v55
set + v56 train/dev additions): **75,047 raw / 39,711
normalized** (of 154,052 / 68,248 eligible; 75,047 raw =
97.4% of the 77,026-path 50% goal) — **flat vs v55**, exactly
as planned: every RS rule-target leaf was already evidenced
by v55.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v56 (gated in-generator; independently verified by
verify_v56_holdout.py / verify_v56_rs.py, all 0 errors). Git
freeze check: since the v55 coverage commit e8d7d67, only the
v56 plan and v56 files were created — no v1–v55 corpus file,
generator, or the scoped library was touched (the untracked
docs/CLARIFY_BENCHMARK_SCOPE.md and outputs/ entries predate
this build and are unrelated).

Corpus totals after v56: **train 93,167 + 335 = 93,502**;
dev (incl. base) 4,102 + 25 = 4,127; holdouts 7,361 + 120
(v56) = 7,481.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified; the same absence documented in v55 for
EIGRP, NHRP and Cisco-IOS-XE-ip), VRF_DEF_MUST, NO_RENDERER
for PV on the new families. MILESTONE: with v56 the OSPFv3
rest-of-tree has full IV/SR/TE/RS depth over all 222
yangson-arbitrable classes probed in v55 plan §1 (589
candidates, 367 NO-GO excluded at plan time); RS covers 34 of
the 168 range classes (representative noun-distinct subset,
the standing RS pattern). Next frontiers: the router-ospf
rest-of-tree probe remainder (166 GO classes, v55 plan §1) or
cross-family compositions. The 20,220 interface facts at the
reserved lists stay holdout-only by design, as do the 2,300
non-interface facts in the v5/v6 reserved hash slices.
Token counts not computed (tokenizer file absent on this VM,
same as v4–v55).
