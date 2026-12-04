# Corpus v62 build log — DEPTH tranche 60 (RS, parameter-map profiles)

Plan: `yang-learn/CORPUS_V62_PLAN.md` (commit 22b2a30, committed
BEFORE any v62 generation). RS-only: authored profiles P175–P180
train, P181/P182 holdout, over 34 of the v61 §1 range classes
(all re-verified in wide_facts 2026-12-04, ranges identical,
must/when-free, all "plain"). Method: pyang facts only, profile
predicates in-generator, fresh reserved holdout first with zero
overlap, independent verification per batch, direct-to-main
commits, no Co-Authored-By trailer, $0 spend, no training.

Baseline: train 100,106 / dev 4,348 / holdouts 9,275; coverage
75,060 raw / 39,724 normalized (97.4% of the 77,026 goal).

## Batch 1 — Holdout-v62 (2026-12-04)

Generator: `gen_corpus_v62.py holdout`. RS from reserved
profiles only (plan §2): P181/P182, whose leaves are disjoint
from the train profiles' leaves by construction.

- total **120**: revised_schema 120 (P181 60 / P182 60)
- prompt-overlap dedupes: **0** — zero-overlap gate inside the
  generator (against all v1–v61 train/dev files, parts_v3–v61,
  holdout-v3–v61, held_out_v3, bench v1) passed before writing
- independent verification: `verify_v62_holdout.py` (fresh code:
  split field, reservation — P181/P182 only, zero overlap vs all
  other files, verdict re-evaluation by parsing the rule text
  and tested value(s) back out of every prompt):
  **120 checked, 0 errors** (first run clean)

Note: `gen_corpus_v62.py`, `verify_v62_holdout.py`,
`verify_v62_rs.py` and `verify_v62_common.py` were written after
the plan commit 22b2a30 and are committed with this batch (same
as v20–v61 practice); no v62 generation preceded the plan commit.

## Batch 2 — RS parameter-map (2026-12-04)

Generator: `gen_corpus_v62.py rs_pmap`. Profiles
P175–P180 (plan §2), 4 rules × 15 questions each.

- generated **360** records; prompt dedupes **0**
- final **360**: revised_schema 360 (allowed 224 / not_allowed
  136); splits train 335 / dev 25 — exactly the plan's
  group-quota prediction
- independent verification `verify_v62_rs.py` (fresh code: zero
  overlap vs prior files and holdout-v62, holdout-profile
  exclusion, verdict re-evaluation by parsing the rule text and
  tested value(s) back out of every prompt): **360 checked,
  0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: n/a (RS — no yangson arbitration, plan method)
- prompt-collision dedupes: holdout 0, RS 0
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV/SR/TE depth over this ground was v61; RS was deferred to
  here per the v61 plan §5; PM breadth exhausted at v21, PV
  NO_RENDERER

## Finalize (2026-12-04)

`gen_corpus_v62.py finalize` assembled the RS part (360) into
`train_v62_additions.jsonl` (**335**) and
`dev_v62_additions.jsonl` (**25**) and wrote
`manifest_v62_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v61
set + v62 train/dev additions): **75,060 raw / 39,724
normalized** (of 154,052 / 68,248 eligible; 75,060 raw =
97.4% of the 77,026-path 50% goal) — **flat vs v61**, exactly
as planned: every RS rule-target leaf was already evidenced
by v61.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v62 (gated in-generator; independently verified by
verify_v62_holdout.py / verify_v62_rs.py, all 0 errors). Git
freeze check: since the v61 coverage commit 6ea0b8a, only the
v62 plan, generator, verifiers and v62 files were created — no
v1–v61 corpus file, generator, or the scoped library was
touched (the untracked docs/CLARIFY_BENCHMARK_SCOPE.md and
outputs/ entries predate this build and are unrelated).

Corpus totals after v62: **train 100,106 + 335 = 100,441**;
dev (incl. base) 4,348 + 25 = 4,373; holdouts 9,275 + 120
(v62) = 9,395.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified; the same absence documented in v61 for
EIGRP, NHRP, Cisco-IOS-XE-ip and Cisco-IOS-XE-umbrella),
VRF_DEF_MUST, NO_RENDERER for PV on the new families.
MILESTONE: with v62 the parameter-map tree has full
IV/SR/TE/RS depth over all 88 yangson-arbitrable classes
probed in v61 plan §1 (101 candidates, 13 NO-GO excluded at
plan time); RS covers 34 of the range classes (representative
noun-distinct subset, the standing RS pattern). Next
frontiers: the other subtrees probed in v61 plan §1 (l2vpn
120 GO, mpls 106 GO, segment-routing 76 GO, cts 32 GO,
object-group 43 GO), cross-family compositions, or new
arbitrable ground. The 20,220 interface facts at the reserved
lists stay holdout-only by design, as do the 2,300
non-interface facts in the v5/v6 reserved hash slices.
Token counts not computed (tokenizer file absent on this VM,
same as v4–v61).
