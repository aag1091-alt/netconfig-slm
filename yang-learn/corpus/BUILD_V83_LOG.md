# Corpus v83 build log — DEPTH tranche 81 (RS, clock profiles)

Plan: `yang-learn/CORPUS_V83_PLAN.md` (commit 0e002881, committed
BEFORE any v83 generation). RS-only tranche over the v82 clock
ground: hand-authored deployment profiles P255–P260 train,
P261/P262 holdout, each rule a declarative predicate over one (or
two) of the 8 v82 range classes, 15 questions per rule, verdicts
computed by the in-generator predicate and re-evaluated
independently by fresh checker code. Method: pyang facts only,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training. Supply disclosure
(plan §0/§1): only 8 range classes exist in the v82 GO supply, so
leaves are reused ACROSS profiles with different predicates,
thresholds and question values (v70/v75 pattern, extended);
within-profile leaf-disjointness holds in full. Timezone hours
RS values are drawn from 0..23, inside the −23..23 base range
(plan scope note).

Baseline: train 110,101 / dev 5,147 / holdouts 12,491; coverage
75,096 raw / 39,760 normalized (97.5% of the 77,026 goal).

## Batch 1 — Holdout-v83 (2026-12-05)

Generator: `gen_corpus_v83.py holdout`. Profiles P261/P262 only
(plan §2), generated BEFORE any train part.

- generated **120**: RS 120 (2 profiles × 4 rules × 15)
- prompt-overlap dedupes **0** — zero-overlap gate inside the
  generator (against all v1–v82 train/dev files, parts, holdouts,
  bench v1) passed before writing
- final **120**: revised_schema 120
- independent verification: `verify_v83_holdout.py` (fresh code:
  split field, reservation profiles only, zero overlap vs all
  other files, verdict re-evaluation by parsing the rule text
  and tested value(s) back out of the prompt via
  `verify_v83_common.evaluate_rs`): **120 checked, 0 errors**
  (first run clean)

Note: `gen_corpus_v83.py`, `verify_v83_holdout.py`,
`verify_v83_rs.py` and `verify_v83_common.py` were written after
the plan commit 0e002881 and are committed with this batch (same
as v20–v82 practice); no v83 generation preceded the plan commit.
No generator bring-up fixes were needed — the holdout invocation
ran clean on the first attempt.

## Batch 2 — RS clock (2026-12-05)

Generator: `gen_corpus_v83.py rs_clk`. Profiles P255–P260
(plan §2).

- generated **360** records (6 profiles × 4 rules × 15)
- prompt dedupes **0**
- final **360**: revised_schema 360; verdicts allowed 231 /
  not_allowed 129; splits train 335 / dev 25 (quota 24, exactly
  the planned v81-pattern split)
- independent verification `verify_v83_rs.py` (fresh code: zero
  overlap vs prior files and holdout-v83, no holdout profile,
  verdict re-evaluation from prompt text): **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: 120 checked, 0 errors

## Drops summary (whole build)

- yangson drops: n/a — RS records carry `validation: {tool: none}`
  (profile rules, not base schema; v23–v81 precedent)
- prompt-collision dedupes: holdout 0, RS 0
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche — IV/SR/TE
  clock depth was v82; PM breadth exhausted at v21, PV NO_RENDERER

## Finalize (2026-12-05)

`gen_corpus_v83.py finalize` assembled the RS part (360) into
`train_v83_additions.jsonl` (**335**) and
`dev_v83_additions.jsonl` (**25**) and wrote
`manifest_v83_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v82 set +
v83 train/dev additions): **75,096 raw / 39,760 normalized**
(of 154,052 / 68,248 eligible; 75,096 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v82**, the usual depth
pattern: every clock leaf was already evidenced by v82, so this
tranche adds RS depth, not new paths.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v83 (gated in-generator; independently verified by
verify_v83_holdout.py / verify_v83_rs.py, all 0 errors; holdout
re-verified after the train part landed: 120 checked, 0 errors).
Git freeze check: since the v82 coverage commit b5ef6df6, only
the v83 plan, generator, verifiers and v83 files were created —
no v1–v82 corpus file, generator, or the scoped library was
touched (the untracked docs/CLARIFY_BENCHMARK_SCOPE.md, outputs/
and yang-learn/tinker-* entries predate or are unrelated to this
build).

Corpus totals after v83: **train 110,101 + 335 = 110,436**;
dev (incl. base) 5,147 + 25 = 5,172; holdouts 12,491 + 120
(v83) = 12,611.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified; the same absence documented in v61 for
EIGRP, NHRP, Cisco-IOS-XE-ip and Cisco-IOS-XE-umbrella, in the
v72 plan inventory for most other never-probed subtrees, in the
v76 plan §1 for Cisco-IOS-XE-mdns-gateway, in the v78 plan §1
for Cisco-IOS-XE-track, and in the v80 plan §1 for the three
direct radius-server leaves), VRF_DEF_MUST, NO_RENDERER for PV
on the new families.
MILESTONE: with v83 the clock tree has full IV/SR/TE/RS depth
over all 8 range classes probed in v82 §1 (the 6 enumeration
classes keep IV depth only). Next frontiers: cross-family
compositions, or further new arbitrable ground (the remaining
v78 §1 inventory supply, ~187 further GO classes). The 20,220
interface facts at the reserved lists stay holdout-only by
design, as do the 2,300 non-interface facts in the v5/v6
reserved hash slices.
Token counts not computed (tokenizer file absent on this VM,
same as v4–v82).
