# Corpus v58 build log — DEPTH tranche 56 (RS, router OSPF rest-of-tree profiles)

Plan: `yang-learn/CORPUS_V58_PLAN.md` (commit 395d91e, committed
BEFORE any v58 generation). RS-only: authored profiles P159–P164
train, P165/P166 holdout, over 34 of the v57 §1 range classes
(all re-verified in wide_facts 2026-12-04, ranges identical,
must/when-free, all "plain"). Method: pyang facts only, profile
predicates in-generator, fresh reserved holdout first with zero
overlap, independent verification per batch, direct-to-main
commits, no Co-Authored-By trailer, $0 spend, no training.

Baseline: train 95,687 / dev 4,187 / holdouts 8,089; coverage
75,047 raw / 39,711 normalized (97.4% of the 77,026 goal).

## Batch 1 — Holdout-v58 (2026-12-04)

Generator: `gen_corpus_v58.py holdout`. RS from reserved
profiles only (plan §2): P165/P166, whose leaves are disjoint
from the train profiles' leaves by construction.

- total **120**: revised_schema 120 (P165 60 / P166 60)
- prompt-overlap dedupes: **0** — zero-overlap gate inside the
  generator (against all v1–v57 train/dev files, parts_v3–v57,
  holdout-v3–v57, held_out_v3, bench v1) passed before writing
- independent verification: `verify_v58_holdout.py` (fresh code:
  split field, reservation — P165/P166 only, zero overlap vs all
  other files, verdict re-evaluation by parsing the rule text
  and tested value(s) back out of every prompt):
  **120 checked, 0 errors** (first run clean)

Note: `gen_corpus_v58.py`, `verify_v58_holdout.py`,
`verify_v58_rs.py` and `verify_v58_common.py` were written after
the plan commit 395d91e and are committed with this batch (same
as v20–v57 practice); no v58 generation preceded the plan commit.

## Batch 2 — RS router-OSPF rest-of-tree (2026-12-04)

Generator: `gen_corpus_v58.py rs_router_ospf_rest`. Profiles
P159–P164 (plan §2), 4 rules × 15 questions each.

- generated **360** records; prompt dedupes **0**
- final **360**: revised_schema 360 (allowed 224 / not_allowed
  136); splits train 335 / dev 25 — exactly the plan's
  group-quota prediction
- independent verification `verify_v58_rs.py` (fresh code: zero
  overlap vs prior files and holdout-v58, holdout-profile
  exclusion, verdict re-evaluation by parsing the rule text and
  tested value(s) back out of every prompt): **360 checked,
  0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: n/a (RS — no yangson arbitration, plan method)
- prompt-collision dedupes: holdout 0, RS 0
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche — IV/SR/TE
  depth over this ground was v57; RS was deferred to here per
  the v57 plan §5; PM breadth exhausted at v21, PV NO_RENDERER

## Finalize (2026-12-04)

`gen_corpus_v58.py finalize` assembled the RS part (360) into
`train_v58_additions.jsonl` (**335**) and
`dev_v58_additions.jsonl` (**25**) and wrote
`manifest_v58_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v57
set + v58 train/dev additions): **75,047 raw / 39,711
normalized** (of 154,052 / 68,248 eligible; 75,047 raw =
97.4% of the 77,026-path 50% goal) — **flat vs v57**, exactly
as planned: every RS rule-target leaf was already evidenced
by v57.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v58 (gated in-generator; independently verified by
verify_v58_holdout.py / verify_v58_rs.py, all 0 errors). Git
freeze check: since the v57 coverage commit b606e53, only the
v58 plan, generator, verifiers and v58 files were created — no
v1–v57 corpus file, generator, or the scoped library was
touched (the untracked docs/CLARIFY_BENCHMARK_SCOPE.md and
outputs/ entries predate this build and are unrelated).

Corpus totals after v58: **train 95,687 + 335 = 96,022**;
dev (incl. base) 4,187 + 25 = 4,212; holdouts 8,089 + 120
(v58) = 8,209.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified; the same absence documented in v55 for
EIGRP, NHRP and Cisco-IOS-XE-ip), VRF_DEF_MUST, NO_RENDERER
for PV on the new families. MILESTONE: with v58 the
router-OSPF rest-of-tree has full IV/SR/TE/RS depth over all
165 yangson-arbitrable classes probed in v57 plan §1 (337
candidates, 172 NO-GO excluded at plan time); RS covers 34 of
the range classes (representative noun-distinct subset, the
standing RS pattern). Next frontiers: cross-family
compositions or new arbitrable ground. The 20,220 interface
facts at the reserved lists stay holdout-only by design, as
do the 2,300 non-interface facts in the v5/v6 reserved hash
slices.
Token counts not computed (tokenizer file absent on this VM,
same as v4–v57).
