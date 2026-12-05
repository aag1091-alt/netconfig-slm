# Corpus v91 build log — DEPTH tranche 89 (RS, tail-tree profiles)

Plan: `yang-learn/CORPUS_V91_PLAN.md` (commit f279319f, committed
BEFORE any v91 generation). RS-only tranche over the v90 tail-tree
ground: hand-authored deployment profiles P287–P292 train,
P293/P294 holdout, each rule a declarative predicate over one (or
two) of the v90 range classes, 15 questions per rule, verdicts
computed by the in-generator predicate and re-evaluated
independently by fresh checker code. Method: pyang facts only,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training. Supply disclosure
(plan §0/§1): the v90 GO supply carries 40 range classes, so the
24 train rules use 25 distinct leaves with no reuse anywhere in
train; within-profile leaf-disjointness holds in full.

Baseline: train 113,676 / dev 5,469 / holdouts 13,633; coverage
75,111 raw / 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — Holdout-v91 (2026-12-05)

Generator: `gen_corpus_v91.py holdout`. Profiles P293/P294 only
(plan §2), generated BEFORE any train part.

- generated **120**: RS 120 (2 profiles × 4 rules × 15)
- prompt-overlap dedupes **0** — zero-overlap gate inside the
  generator (against all v1–v90 train/dev files, parts, holdouts,
  bench v1) passed before writing
- final **120**: revised_schema 120
- independent verification: `verify_v91_holdout.py` (fresh code:
  split field, reservation profiles only, zero overlap vs all
  other files, verdict re-evaluation by parsing the rule text
  and tested value(s) back out of the prompt via
  `verify_v91_common.evaluate_rs`): **120 checked, 0 errors**
  (first run clean)

Note: `gen_corpus_v91.py`, `verify_v91_holdout.py`,
`verify_v91_rs.py` and `verify_v91_common.py` were written after
the plan commit f279319f and are committed with this batch (same
as v20–v90 practice); no v91 generation preceded the plan commit.
No generator bring-up fixes were needed — the holdout invocation
ran clean on the first attempt.

## Batch 2 — RS tail trees (2026-12-05)

Generator: `gen_corpus_v91.py rs_tail`. Profiles P287–P292
(plan §2).

- generated **360** records (6 profiles × 4 rules × 15)
- prompt dedupes **0**
- final **360**: revised_schema 360; verdicts allowed 220 /
  not_allowed 140; splits train 335 / dev 25 (quota 24, exactly
  the planned split)
- independent verification `verify_v91_rs.py` (fresh code: zero
  overlap vs prior files and holdout-v91, no holdout profile,
  verdict re-evaluation from prompt text): **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: 120 checked, 0 errors

## Drops summary (whole build)

- yangson drops: n/a — RS records carry `validation: {tool: none}`
  (profile rules, not base schema; v23–v90 precedent)
- prompt-collision dedupes: holdout 0, RS 0
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche — IV/SR/TE
  tail-tree depth was v90; PM breadth exhausted at v21,
  PV NO_RENDERER

## Finalize (2026-12-05)

`gen_corpus_v91.py finalize` assembled the RS part (360) into
`train_v91_additions.jsonl` (**335**) and
`dev_v91_additions.jsonl` (**25**) and wrote
`manifest_v91_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v90 set +
v91 train/dev additions): **75,111 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,111 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v90**, the usual depth
pattern: every RS rule-target leaf was already evidenced by
v90, so this tranche adds RS depth, not new paths.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v91 (gated in-generator; independently verified by
verify_v91_holdout.py / verify_v91_rs.py, all 0 errors; holdout
re-verified after the train part landed: 120 checked, 0 errors).
Git freeze check: since the v90 coverage commit 42648020, only
the Phase 2 lab probe commit 867d4daa (unrelated, pre-existing),
the v91 plan, generator, verifiers and v91 files were created —
no v1–v90 corpus file, generator, or the scoped library was
touched (the untracked docs/CLARIFY_BENCHMARK_SCOPE.md, outputs/
and yang-learn/tinker-* entries predate or are unrelated to this
build).

Corpus totals after v91: **train 113,676 + 335 = 114,011**;
dev (incl. base) 5,469 + 25 = 5,494; holdouts 13,633 + 120
(v91) = 13,753.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified; the same absence documented in v61 for
EIGRP, NHRP, Cisco-IOS-XE-ip and Cisco-IOS-XE-umbrella, in the
v72 plan inventory for most other never-probed subtrees, in the
v76 plan §1 for Cisco-IOS-XE-mdns-gateway, in the v78 plan §1
for Cisco-IOS-XE-track, in the v80 plan §1 for the three direct
radius-server leaves, in the v84 plan §1 for the five snmp
pimstdmib period classes, in the v86 plan §1 for all 19
buffers candidates, in the v88 plan §1 for the four mac NO-GO
classes and the two system mmode NO-GO classes, and in the
v90 plan §1 for the 83 NO-GO classes across the remaining
smaller subtrees), VRF_DEF_MUST, NO_RENDERER for PV on the new
families. MILESTONE: with v91 the 36 tail trees have full
IV/SR/TE/RS depth over the v90 probe map (RS over 25 of the 40
range classes; the remaining 15 range classes and the
enumeration classes keep their v90 depth only). After v91 the
smaller-subtree arbitrable supply is exhausted on the current
probe map: what remains is cross-family compositions, the large
interface/ip/ipv6 trees, or a scoped-library extension (B1,
held). The 20,220 interface facts at the reserved lists stay
holdout-only by design, as do the 2,300 non-interface facts in
the v5/v6 reserved hash slices. Token counts not computed
(tokenizer file absent on this VM, same as v4–v90).
