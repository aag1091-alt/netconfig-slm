# Corpus v64 build log — DEPTH tranche 62 (RS, l2vpn profiles)

Plan: `yang-learn/CORPUS_V64_PLAN.md` (commit 90dad0b, committed
BEFORE any v64 generation). RS-only: authored profiles P183–P188
train, P189/P190 holdout, over 34 of the v63 §1 range classes
(all re-verified in wide_facts 2026-12-04, ranges identical,
must/when-free, all "plain"). Method: pyang facts only, profile
predicates in-generator, fresh reserved holdout first with zero
overlap, independent verification per batch, direct-to-main
commits, no Co-Authored-By trailer, $0 spend, no training.

Baseline: train 101,449 / dev 4,433 / holdouts 9,747; coverage
75,067 raw / 39,731 normalized (97.4% of the 77,026 goal).

## Batch 1 — Holdout-v64 (2026-12-04)

Generator: `gen_corpus_v64.py holdout`. RS from reserved
profiles only (plan §2): P189/P190, whose leaves are disjoint
from the train profiles' leaves by construction.

- total **120**: revised_schema 120 (P189 60 / P190 60)
- prompt-overlap dedupes: **0** — zero-overlap gate inside the
  generator (against all v1–v63 train/dev files, parts_v3–v63,
  holdout-v3–v63, held_out_v3, bench v1) passed before writing
- independent verification: `verify_v64_holdout.py` (fresh code:
  split field, reservation — P189/P190 only, zero overlap vs all
  other files, verdict re-evaluation by parsing the rule text
  and tested value(s) back out of every prompt):
  **120 checked, 0 errors** (first run clean)

Note: `gen_corpus_v64.py`, `verify_v64_holdout.py`,
`verify_v64_rs.py` and `verify_v64_common.py` were written after
the plan commit 90dad0b and are committed with this batch (same
as v20–v63 practice); no v64 generation preceded the plan commit.

## Batch 2 — RS l2vpn (2026-12-04)

Generator: `gen_corpus_v64.py rs_l2vpn`. Profiles
P183–P188 (plan §2), 4 rules × 15 questions each.

- generated **360** records; prompt dedupes **0**
- final **360**: revised_schema 360 (allowed 223 / not_allowed
  137); splits train 335 / dev 25 — exactly the plan's
  group-quota prediction
- independent verification `verify_v64_rs.py` (fresh code: zero
  overlap vs prior files and holdout-v64, holdout-profile
  exclusion, verdict re-evaluation by parsing the rule text and
  tested value(s) back out of every prompt): **360 checked,
  0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: n/a (RS — no yangson arbitration, plan method)
- prompt-collision dedupes: holdout 0, RS 0
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV/SR/TE depth over this ground was v63; RS was deferred to
  here per the v63 plan §5; PM breadth exhausted at v21, PV
  NO_RENDERER

## Finalize (2026-12-04)

`gen_corpus_v64.py finalize` assembled the RS part (360) into
`train_v64_additions.jsonl` (**335**) and
`dev_v64_additions.jsonl` (**25**) and wrote
`manifest_v64_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v63
set + v64 train/dev additions): **75,067 raw / 39,731
normalized** (of 154,052 / 68,248 eligible; 75,067 raw =
97.4% of the 77,026-path 50% goal) — **flat vs v63**, exactly
as planned: every RS rule-target leaf was already evidenced
by v63.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v64 (gated in-generator; independently verified by
verify_v64_holdout.py / verify_v64_rs.py, all 0 errors). Git
freeze check: since the v63 coverage commit 7cc0036, only the
v64 plan, generator, verifiers and v64 files were created — no
v1–v63 corpus file, generator, or the scoped library was
touched (the untracked docs/CLARIFY_BENCHMARK_SCOPE.md and
outputs/ entries predate this build and are unrelated).

Corpus totals after v64: **train 101,449 + 335 = 101,784**;
dev (incl. base) 4,433 + 25 = 4,458; holdouts 9,747 + 120
(v64) = 9,867.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified; the same absence documented in v61/v63
for EIGRP, NHRP, Cisco-IOS-XE-ip and Cisco-IOS-XE-umbrella),
VRF_DEF_MUST, NO_RENDERER for PV on the new families.
MILESTONE: with v64 the l2vpn tree has full IV/SR/TE/RS
depth over all 120 yangson-arbitrable classes probed in v63
plan §1 (136 candidates probed, 1 pre-excluded, 16 NO-GO
excluded at plan time); RS covers 34 of the range classes
(representative noun-distinct subset, the standing RS
pattern). Next frontiers: the other subtrees probed in v61
plan §1 (mpls 106 GO, segment-routing 76 GO, cts 32 GO,
object-group 43 GO), cross-family compositions, or new
arbitrable ground. The 20,220 interface facts at the reserved
lists stay holdout-only by design, as do the 2,300
non-interface facts in the v5/v6 reserved hash slices.
Token counts not computed (tokenizer file absent on this VM,
same as v4–v63).
