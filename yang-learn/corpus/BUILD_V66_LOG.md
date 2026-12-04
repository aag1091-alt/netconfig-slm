# Corpus v66 build log — DEPTH tranche 64 (RS, mpls profiles)

Plan: `yang-learn/CORPUS_V66_PLAN.md` (commit 57d0b12, committed
BEFORE any v66 generation). RS-only: authored profiles P191–P196
train, P197/P198 holdout, over 34 of the v65 §1 range classes
(all re-verified in wide_facts 2026-12-04, ranges identical,
must/when-free, all "plain"). Method: pyang facts only, profile
predicates in-generator, fresh reserved holdout first with zero
overlap, independent verification per batch, direct-to-main
commits, no Co-Authored-By trailer, $0 spend, no training.

Baseline: train 102,995 / dev 4,512 / holdouts 10,225; coverage
75,072 raw / 39,736 normalized (97.4% of the 77,026 goal).

## Batch 1 — Holdout-v66 (2026-12-04)

Generator: `gen_corpus_v66.py holdout`. RS from reserved
profiles only (plan §2): P197/P198, whose leaves are disjoint
from the train profiles' leaves by construction.

- total **120**: revised_schema 120 (P197 60 / P198 60)
- prompt-overlap dedupes: **0** — zero-overlap gate inside the
  generator (against all v1–v65 train/dev files, parts_v3–v65,
  holdout-v3–v65, held_out_v3, bench v1) passed before writing
- independent verification: `verify_v66_holdout.py` (fresh code:
  split field, reservation — P197/P198 only, zero overlap vs all
  other files, verdict re-evaluation by parsing the rule text
  and tested value(s) back out of every prompt):
  **120 checked, 0 errors** (first run clean)

Note: `gen_corpus_v66.py`, `verify_v66_holdout.py`,
`verify_v66_rs.py` and `verify_v66_common.py` were written after
the plan commit 57d0b12 and are committed with this batch (same
as v20–v65 practice); no v66 generation preceded the plan commit.

## Batch 2 — RS mpls (2026-12-04)

Generator: `gen_corpus_v66.py rs_mpls`. Profiles
P191–P196 (plan §2), 4 rules × 15 questions each.

- generated **360** records; prompt dedupes **0**
- final **360**: revised_schema 360 (allowed 220 / not_allowed
  140); splits train 335 / dev 25 — exactly the plan's
  group-quota prediction
- independent verification `verify_v66_rs.py` (fresh code: zero
  overlap vs prior files and holdout-v66, holdout-profile
  exclusion, verdict re-evaluation by parsing the rule text and
  tested value(s) back out of every prompt): **360 checked,
  0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: n/a (RS — no yangson arbitration, plan method)
- prompt-collision dedupes: holdout 0, RS 0
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV/SR/TE depth over this ground was v65; RS was deferred to
  here per the v65 plan §5; PM breadth exhausted at v21, PV
  NO_RENDERER

## Finalize (2026-12-04)

`gen_corpus_v66.py finalize` assembled the RS part (360) into
`train_v66_additions.jsonl` (**335**) and
`dev_v66_additions.jsonl` (**25**) and wrote
`manifest_v66_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v65
set + v66 train/dev additions): **75,072 raw / 39,736
normalized** (of 154,052 / 68,248 eligible; 75,072 raw =
97.4% of the 77,026-path 50% goal) — **flat vs v65**, exactly
as planned: every RS rule-target leaf was already evidenced
by v65.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v66 (gated in-generator; independently verified by
verify_v66_holdout.py / verify_v66_rs.py, all 0 errors). Git
freeze check: since the v65 coverage commit 8c3b614, only the
v66 plan, generator, verifiers and v66 files were created — no
v1–v65 corpus file, generator, or the scoped library was
touched (the untracked docs/CLARIFY_BENCHMARK_SCOPE.md and
outputs/ entries predate this build and are unrelated).

Corpus totals after v66: **train 102,995 + 335 = 103,330**;
dev (incl. base) 4,512 + 25 = 4,537; holdouts 10,225 + 120
(v66) = 10,345.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified; the same absence documented in v61/v65
for EIGRP, NHRP, Cisco-IOS-XE-ip and Cisco-IOS-XE-umbrella),
VRF_DEF_MUST, NO_RENDERER for PV on the new families.
MILESTONE: with v66 the mpls tree has full IV/SR/TE/RS
depth over all 106 yangson-arbitrable classes probed in v65
plan §1 (116 candidates, 2 pre-excluded, 8 NO-GO excluded at
plan time); RS covers 34 of the range classes
(representative noun-distinct subset, the standing RS
pattern). Next frontiers: the other subtrees probed in v61
plan §1 (segment-routing 76 GO, cts 32 GO, object-group 43 GO),
cross-family compositions, or new arbitrable ground. The
20,220 interface facts at the reserved lists stay
holdout-only by design, as do the 2,300 non-interface facts
in the v5/v6 reserved hash slices. Token counts not computed
(tokenizer file absent on this VM, same as v4–v65).
