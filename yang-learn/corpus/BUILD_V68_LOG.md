# Corpus v68 build log — DEPTH tranche 66 (RS, segment-routing profiles)

Plan: `yang-learn/CORPUS_V68_PLAN.md` (commit 1381263, committed
BEFORE any v68 generation). RS only for the segment-routing
ground v67 supplied IV/SR/TE depth over (RS was deferred to v68
in the v67 plan §5). Method: pyang facts only, fresh reserved
holdout first with zero overlap, independent verification per
batch, direct-to-main commits, no Co-Authored-By trailer, $0
spend, no training.

Baseline: train 103,988 / dev 4,593 / holdouts 10,545; coverage
75,073 raw / 39,737 normalized (97.4% of the 77,026 goal).

## Batch 1 — Holdout-v68 (2026-12-04)

Generator: `gen_corpus_v68.py holdout`. RS profiles P205/P206
only (reservations — never in any train/dev record).

- total **120**: revised_schema 120 (P205 60 / P206 60)
- prompt-overlap dedupes: **0** — zero-overlap gate inside the
  generator (against all v1–v67 train/dev files, parts_v3–v67,
  holdout-v3–v67, held_out_v3, bench v1) passed before writing
- independent verification: `verify_v68_holdout.py` (fresh code:
  split field, reservation — P205/P206 only, zero overlap vs all
  other files, verdict re-evaluation from prompt text):
  **120 checked, 0 errors** (first run clean)

Note: `gen_corpus_v68.py`, `verify_v68_holdout.py`,
`verify_v68_rs.py` and `verify_v68_common.py` were written after
the plan commit 1381263 and are committed with this batch (same
as v20–v67 practice); no v68 generation preceded the plan
commit.

## Batch 2 — RS segment-routing (2026-12-04)

Generator: `gen_corpus_v68.py rs_segrout`. Profiles P199–P204,
4 rules × 15 questions each.

- generated **360** records; prompt dedupes **0**
- final **360**: revised_schema 360 (allowed 223 / not_allowed
  137); splits train 335 / dev 25
- independent verification `verify_v68_rs.py` (fresh code: zero
  overlap vs prior files and holdout-v68, verdict re-evaluation
  from prompt text): **360 checked, 0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: none (RS records carry no yangson arbitration)
- prompt-collision dedupes: holdout 0, RS 0
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche — IV/SR/TE
  depth over this ground was v67; PM breadth exhausted at v21,
  PV NO_RENDERER

## Finalize (2026-12-04)

`gen_corpus_v68.py finalize` assembled the RS part (360) into
`train_v68_additions.jsonl` (**335**) and
`dev_v68_additions.jsonl` (**25**) and wrote
`manifest_v68_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v67
set + v68 train/dev additions): **75,073 raw / 39,737
normalized** (of 154,052 / 68,248 eligible; 75,073 raw =
97.4% of the 77,026-path 50% goal) — **flat vs v67**, as
expected: every RS rule-target leaf was already evidenced
by v67.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v68 (gated in-generator; independently verified by
verify_v68_holdout.py / verify_v68_rs.py, all 0 errors). Git
freeze check: since the v67 coverage commit b0233d2, only the
v68 plan, generator, verifiers and v68 files were created — no
v1–v67 corpus file, generator, or the scoped library was
touched (the untracked docs/CLARIFY_BENCHMARK_SCOPE.md and
outputs/ entries predate this build and are unrelated).

Corpus totals after v68: **train 103,988 + 335 = 104,323**;
dev (incl. base) 4,593 + 25 = 4,618; holdouts 10,545 + 120
(v68) = 10,665.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified; the same absence documented in v61/v63/v65
for EIGRP, NHRP, Cisco-IOS-XE-ip and Cisco-IOS-XE-umbrella),
VRF_DEF_MUST, NO_RENDERER for PV on the new families.
MILESTONE: with v68 the segment-routing tree has full
IV/SR/TE/RS depth over all 76 yangson-arbitrable classes probed
in v67 §1 (RS over 34 of the 66 range classes; the remaining
range leaves and the 10 enumeration classes keep IV/SR/TE depth
only). Next frontiers: the other subtrees probed in v61 plan §1
(cts 32 GO, object-group 43 GO), cross-family compositions, or
new arbitrable ground. The 20,220 interface facts at the
reserved lists stay holdout-only by design, as do the 2,300
non-interface facts in the v5/v6 reserved hash slices. Token
counts not computed (tokenizer file absent on this VM, same as
v4–v67).
