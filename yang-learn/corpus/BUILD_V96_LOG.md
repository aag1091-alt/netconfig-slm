# Corpus v96 build log — DEPTH tranche 94 (RS, ospfv3-under-GigabitEthernet profiles)

Plan: `yang-learn/CORPUS_V96_PLAN.md` (commit 96c7d837, committed
BEFORE any v96 generation). RS-only tranche over the v95 ospfv3
ground: hand-authored deployment profiles P303–P308 train,
P309/P310 holdout, each rule a declarative predicate over one of
the v95 range classes, 15 questions per rule, verdicts computed
by the in-generator predicate and re-evaluated independently by
fresh checker code. Method: pyang facts only, fresh reserved
holdout first with zero overlap, independent verification per
batch, direct-to-main commits, no Co-Authored-By trailer, $0 spend,
no training. Supply disclosure (plan §0/§1): the v95 GO supply
carries 99 range classes, so the 24 train rules use 24 distinct
leaves with no reuse anywhere in train; within-profile
leaf-disjointness holds in full. All 24 chosen leaves were
re-verified in the wide pyang supply before generation: present,
ranges identical to the plan §1 list, must/when empty on every leaf.

Baseline: train 117,161 / dev 5,624 / holdouts 14,585; coverage
75,111 raw / 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — Holdout-v96 (2026-12-05)

Generator: `gen_corpus_v96.py holdout`. Profiles P309/P310 only
(plan §2), generated BEFORE any train part.

- generated **120**: RS 120 (2 profiles × 4 rules × 15)
- prompt-overlap dedupes **0** — zero-overlap gate inside the
  generator (against all v1–v95 train/dev files, parts, holdouts,
  bench v1) passed before writing
- final **120**: revised_schema 120
- independent verification: `verify_v96_holdout.py` (fresh code:
  split field, reservation profiles only, zero overlap vs all
  other files, verdict re-evaluation by parsing the rule text
  and tested value back out of the prompt via
  `verify_v96_common.evaluate_rs`): **120 checked, 0 errors**
  (first run clean)

Note: `gen_corpus_v96.py`, `verify_v96_holdout.py`,
`verify_v96_rs.py` and `verify_v96_common.py` were written after
the plan commit 96c7d837 and are committed with this batch (same
as v20–v95 practice); no v96 generation preceded the plan commit.
No bring-up fixes were needed: the generator and verifiers ran
clean on their first invocations.

## Batch 2 — RS ospfv3 (2026-12-05)

Generator: `gen_corpus_v96.py rs_gi`. Profiles P303–P308
(plan §2).

- generated **360** records (6 profiles × 4 rules × 15)
- prompt dedupes **0**
- final **360**: revised_schema 360; verdicts allowed 233 /
  not_allowed 127; splits train 335 / dev 25 (quota 24, exactly
  the planned split)
- independent verification `verify_v96_rs.py` (fresh code: zero
  overlap vs prior files and holdout-v96, no holdout profile,
  verdict re-evaluation from prompt text): **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: 120 checked, 0 errors

## Drops summary (whole build)

- yangson drops: n/a — RS records carry `validation: {tool: none}`
  (profile rules, not base schema; v23–v94 precedent)
- prompt-collision dedupes: holdout 0, RS 0
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV/SR/TE ospfv3-under-Gi depth was v95; PM breadth exhausted
  at v21, PV NO_RENDERER

## Finalize (2026-12-05)

`gen_corpus_v96.py finalize` assembled the RS part (360) into
`train_v96_additions.jsonl` (**335**) and
`dev_v96_additions.jsonl` (**25**) and wrote
`manifest_v96_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v95 set +
v96 train/dev additions; v92 added no files): **75,111 raw /
39,775 normalized** (of 154,052 / 68,248 eligible; 75,111 raw =
97.5% of the 77,026-path 50% goal) — **flat vs v95**, the usual
depth pattern: every RS rule-target leaf was already evidenced
by v95, so this tranche adds RS depth, not new paths.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v96 (gated in-generator; independently verified by
verify_v96_holdout.py / verify_v96_rs.py, all 0 errors). Git
freeze check: since the v95 coverage commit 124c6817, only the
v96 plan, generator, verifiers and v96 corpus files were created
— no v1–v95 corpus file, generator, or the scoped library was
touched (the untracked docs/CLARIFY_BENCHMARK_SCOPE.md, outputs/
and yang-learn/tinker-* entries predate or are unrelated to
this build).

Corpus totals after v96: **train 117,161 + 335 = 117,496**;
dev (incl. base) 5,624 + 25 = 5,649; holdouts 14,585 + 120
(v96) = 14,705.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified; the same absence documented for ip/ipv6
top-level trees in v92, the 64 NO-GO GigabitEthernet classes of
the v93 plan §1, and the four ospfv3 multi-area-id-cost classes'
leaf-omitted SR/TE states in v95), VRF_DEF_MUST, NO_RENDERER
for PV on the new families. MILESTONE: with v96 the
ospfv3-under-GigabitEthernet subtree has full IV/SR/TE/RS depth
over the v95 probe map (RS over 24 of the 99 range leaves; the
remaining 75 range leaves and the enumeration classes keep
IV/SR/TE depth only). Next frontiers: the remaining deferred
protocol-under-Gi subtrees (isis, then ip/ipv6 under-Gi), the
other interface list types, cross-family compositions, or the
held B1 library extension. The 20,220 interface facts at the
reserved lists stay holdout-only by design, as do the 2,300
non-interface facts in the v5/v6 reserved hash slices. Token
counts not computed (tokenizer file absent on this VM, same as
v4–v95).
