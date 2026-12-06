# Corpus v94 build log — DEPTH tranche 92 (RS, GigabitEthernet interface-native profiles)

Plan: `yang-learn/CORPUS_V94_PLAN.md` (commit f53ebd98, committed
BEFORE any v94 generation). RS-only tranche over the v93
GigabitEthernet ground: hand-authored deployment profiles P295–P300
train, P301/P302 holdout, each rule a declarative predicate over one
of the v93 range classes, 15 questions per rule, verdicts computed
by the in-generator predicate and re-evaluated independently by
fresh checker code. Method: pyang facts only, fresh reserved
holdout first with zero overlap, independent verification per
batch, direct-to-main commits, no Co-Authored-By trailer, $0 spend,
no training. Supply disclosure (plan §0/§1): the v93 GO supply
carries 86 range classes, so the 24 train rules use 24 distinct
leaves with no reuse anywhere in train; within-profile
leaf-disjointness holds in full.

Baseline: train 115,472 / dev 5,546 / holdouts 14,133; coverage
75,111 raw / 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — Holdout-v94 (2026-12-05)

Generator: `gen_corpus_v94.py holdout`. Profiles P301/P302 only
(plan §2), generated BEFORE any train part.

- generated **120**: RS 120 (2 profiles × 4 rules × 15)
- prompt-overlap dedupes **0** — zero-overlap gate inside the
  generator (against all v1–v93 train/dev files, parts, holdouts,
  bench v1) passed before writing
- final **120**: revised_schema 120
- independent verification: `verify_v94_holdout.py` (fresh code:
  split field, reservation profiles only, zero overlap vs all
  other files, verdict re-evaluation by parsing the rule text
  and tested value back out of the prompt via
  `verify_v94_common.evaluate_rs`): **120 checked, 0 errors**
  (first run clean)

Note: `gen_corpus_v94.py`, `verify_v94_holdout.py`,
`verify_v94_rs.py` and `verify_v94_common.py` were written after
the plan commit f53ebd98 and are committed with this batch (same
as v20–v93 practice); no v94 generation preceded the plan commit.
One bring-up fix, disclosed: the first holdout invocation carried
the v91 template's scenario-group prefixes (rs91/hrs91) in the
`scenario_group` field only — the generator constants were
corrected to rs94/hrs94 and the holdout regenerated before this
commit; prompts, values and verdicts were unchanged (re-verified
0 errors after regeneration).

## Batch 2 — RS GigabitEthernet (2026-12-05)

Generator: `gen_corpus_v94.py rs_gi`. Profiles P295–P300
(plan §2).

- generated **360** records (6 profiles × 4 rules × 15)
- prompt dedupes **0**
- final **360**: revised_schema 360; verdicts allowed 231 /
  not_allowed 129; splits train 335 / dev 25 (quota 24, exactly
  the planned split)
- independent verification `verify_v94_rs.py` (fresh code: zero
  overlap vs prior files and holdout-v94, no holdout profile,
  verdict re-evaluation from prompt text): **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: 120 checked, 0 errors

## Drops summary (whole build)

- yangson drops: n/a — RS records carry `validation: {tool: none}`
  (profile rules, not base schema; v23–v91 precedent)
- prompt-collision dedupes: holdout 0, RS 0
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV/SR/TE GigabitEthernet depth was v93; PM breadth exhausted
  at v21, PV NO_RENDERER

## Finalize (2026-12-05)

`gen_corpus_v94.py finalize` assembled the RS part (360) into
`train_v94_additions.jsonl` (**335**) and
`dev_v94_additions.jsonl` (**25**) and wrote
`manifest_v94_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v91 set +
v93 train/dev additions + v94 train/dev additions; v92 added no
files): **75,111 raw / 39,775 normalized** (of 154,052 / 68,248
eligible; 75,111 raw = 97.5% of the 77,026-path 50% goal) —
**flat vs v93**, the usual depth pattern: every RS rule-target
leaf was already evidenced by v93, so this tranche adds RS depth,
not new paths. One finalize bring-up fix, disclosed: the first
finalize invocation used a base file set spanning v4–v93 that
included the nonexistent v92 additions files (v92 was a
probe-stopped tranche with no files) and the coverage subprocess
failed before writing anything; the file set was corrected to
the v93 precedent (v4–v91 range plus the v93 additions
explicitly), no data changed, and finalize then ran clean.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v94 (gated in-generator; independently verified by
verify_v94_holdout.py / verify_v94_rs.py, all 0 errors). Git
freeze check: since the v93 coverage commit b87f1b4a, only the
v94 plan, generator, verifiers and v94 corpus files were created
— no v1–v93 corpus file, generator, or the scoped library was
touched (the untracked docs/CLARIFY_BENCHMARK_SCOPE.md, outputs/
and yang-learn/tinker-* entries predate or are unrelated to
this build).

Corpus totals after v94: **train 115,472 + 335 = 115,807**;
dev (incl. base) 5,546 + 25 = 5,571; holdouts 14,133 + 120
(v94) = 14,253.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified; the same absence documented for ip/ipv6
top-level trees in v92, and for the 64 NO-GO GigabitEthernet
classes of the v93 plan §1), VRF_DEF_MUST, NO_RENDERER for PV
on the new families. MILESTONE: with v94 the GigabitEthernet
interface-native subtrees have full IV/SR/TE/RS depth over the
v93 probe map (RS over 24 of the 86 range leaves; the remaining
62 range leaves and the enumeration classes keep IV/SR/TE depth
only). Next frontiers: the deferred protocol-under-Gi subtrees
(ospfv3 first), the other interface list types, cross-family
compositions, or the held B1 library extension. The 20,220
interface facts at the reserved lists stay holdout-only by
design, as do the 2,300 non-interface facts in the v5/v6
reserved hash slices. Token counts not computed (tokenizer
file absent on this VM, same as v4–v93).
