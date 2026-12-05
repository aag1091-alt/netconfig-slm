# Corpus v87 build log — DEPTH tranche 85 (RS, archive + exception + memory + process + scheduler + service profiles)

Plan: `yang-learn/CORPUS_V87_PLAN.md` (commit 66845258, committed
BEFORE any v87 generation). RS-only tranche over the v86
archive/exception/memory/process/scheduler/service ground:
hand-authored deployment profiles P271–P276 train, P277/P278
holdout, each rule a declarative predicate over one (or two) of
the v86 range classes, 15 questions per rule, verdicts computed
by the in-generator predicate and re-evaluated independently by
fresh checker code. Method: pyang facts only, fresh reserved
holdout first with zero overlap, independent verification per
batch, direct-to-main commits, no Co-Authored-By trailer, $0
spend, no training. Supply disclosure (plan §0/§1): the v86 GO
supply carries 35 range classes, so the 24 train rules use 25
distinct leaves with no reuse anywhere in train;
within-profile leaf-disjointness holds in full.

Baseline: train 111,741 / dev 5,311 / holdouts 13,023; coverage
75,100 raw / 39,764 normalized (97.5% of the 77,026 goal).

## Batch 1 — Holdout-v87 (2026-12-05)

Generator: `gen_corpus_v87.py holdout`. Profiles P277/P278 only
(plan §2), generated BEFORE any train part.

- generated **120**: RS 120 (2 profiles × 4 rules × 15)
- prompt-overlap dedupes **0** — zero-overlap gate inside the
  generator (against all v1–v86 train/dev files, parts, holdouts,
  bench v1) passed before writing
- final **120**: revised_schema 120
- independent verification: `verify_v87_holdout.py` (fresh code:
  split field, reservation profiles only, zero overlap vs all
  other files, verdict re-evaluation by parsing the rule text
  and tested value(s) back out of the prompt via
  `verify_v87_common.evaluate_rs`): **120 checked, 0 errors**
  (first run clean)

Note: `gen_corpus_v87.py`, `verify_v87_holdout.py`,
`verify_v87_rs.py` and `verify_v87_common.py` were written after
the plan commit 66845258 and are committed with this batch (same
as v20–v86 practice); no v87 generation preceded the plan commit.
No generator bring-up fixes were needed — the holdout invocation
ran clean on the first attempt.

## Batch 2 — RS archive+exception+memory+process+scheduler+service (2026-12-05)

Generator: `gen_corpus_v87.py rs_sys`. Profiles P271–P276
(plan §2).

- generated **360** records (6 profiles × 4 rules × 15)
- prompt dedupes **0**
- final **360**: revised_schema 360; verdicts allowed 226 /
  not_allowed 134; splits train 335 / dev 25 (quota 24, exactly
  the planned split)
- independent verification `verify_v87_rs.py` (fresh code: zero
  overlap vs prior files and holdout-v87, no holdout profile,
  verdict re-evaluation from prompt text): **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: 120 checked, 0 errors

## Drops summary (whole build)

- yangson drops: n/a — RS records carry `validation: {tool: none}`
  (profile rules, not base schema; v23–v85 precedent)
- prompt-collision dedupes: holdout 0, RS 0
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche — IV/SR/TE
  archive+exception+memory+process+scheduler+service depth was
  v86; PM breadth exhausted at v21, PV NO_RENDERER

## Finalize (2026-12-05)

`gen_corpus_v87.py finalize` assembled the RS part (360) into
`train_v87_additions.jsonl` (**335**) and
`dev_v87_additions.jsonl` (**25**) and wrote
`manifest_v87_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v86 set +
v87 train/dev additions): **75,100 raw / 39,764 normalized**
(of 154,052 / 68,248 eligible; 75,100 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v86**, the usual depth
pattern: every RS rule-target leaf was already evidenced by
v86, so this tranche adds RS depth, not new paths.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v87 (gated in-generator; independently verified by
verify_v87_holdout.py / verify_v87_rs.py, all 0 errors; holdout
re-verified after the train part landed: 120 checked, 0 errors).
Git freeze check: since the v86 coverage commit 7dc7f27a, only
the v87 plan, generator, verifiers and v87 files were created —
no v1–v86 corpus file, generator, or the scoped library was
touched (the untracked docs/CLARIFY_BENCHMARK_SCOPE.md, outputs/
and yang-learn/tinker-* entries predate or are unrelated to this
build).

Corpus totals after v87: **train 111,741 + 335 = 112,076**;
dev (incl. base) 5,311 + 25 = 5,336; holdouts 13,023 + 120
(v87) = 13,143.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified; the same absence documented in v61 for
EIGRP, NHRP, Cisco-IOS-XE-ip and Cisco-IOS-XE-umbrella, in the
v72 plan inventory for most other never-probed subtrees, in the
v76 plan §1 for Cisco-IOS-XE-mdns-gateway, in the v78 plan §1
for Cisco-IOS-XE-track, in the v80 plan §1 for the three direct
radius-server leaves, in the v84 plan §1 for the five snmp
pimstdmib period classes, and in the v86 plan §1 for all 19
buffers candidates), VRF_DEF_MUST, NO_RENDERER for PV on the
new families.
MILESTONE: with v87 the archive, exception, memory, process,
scheduler and service trees have full IV/SR/TE/RS depth over
the v86 probe map (RS over 25 of the 35 range classes; the
remaining 10 range classes and the 1 enumeration class keep
their v86 depth only). Next frontiers: cross-family
compositions, or further new arbitrable ground (the rest of
the v78 §1 inventory supply). The 20,220 interface facts at
the reserved lists stay holdout-only by design, as do the
2,300 non-interface facts in the v5/v6 reserved hash slices.
Token counts not computed (tokenizer file absent on this VM,
same as v4–v86).
