# Corpus v105 build log — DEPTH tranche 102 (RS, TenGigabitEthernet interface-native profiles)

Plan: `yang-learn/CORPUS_V105_PLAN.md` (commit 43d7921a, committed
BEFORE any v105 generation). RS-only tranche over the v104
TenGigabitEthernet ground: hand-authored deployment profiles
P335–P340 train, P341/P342 holdout, each rule a declarative
predicate over one of the v104 range classes, 15 questions per
rule, verdicts computed by the in-generator predicate and
re-evaluated independently by fresh checker code. Method: pyang
facts only, fresh reserved holdout first with zero overlap,
independent verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training. Supply disclosure
(plan §0/§1): the v104 GO supply carries 86 range classes, so the
24 train rules use 24 distinct leaves with no reuse anywhere in
train; within-profile leaf-disjointness holds in full. The 24
leaves, predicates, thresholds and question values are carried
from v94 (the identical GigabitEthernet set) with only the
interface list type changed — the v104 probe showed the GO set
and ranges identical after list-type normalization.

Baseline: train 121,379 / dev 5,978 / holdouts 15,861; coverage
75,118 raw / 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — Holdout-v105 (2026-12-06)

Generator: `gen_corpus_v105.py holdout`. Profiles P341/P342 only
(plan §2), generated BEFORE any train part.

- generated **120**: RS 120 (2 profiles × 4 rules × 15)
- prompt-overlap dedupes **0** — zero-overlap gate inside the
  generator (against all v1–v104 train/dev files, parts, holdouts,
  bench v1) passed before writing
- final **120**: revised_schema 120
- independent verification: `verify_v105_holdout.py` (fresh code:
  split field, reservation profiles only, zero overlap vs all
  other files, verdict re-evaluation by parsing the rule text
  and tested value back out of the prompt via
  `verify_v105_common.evaluate_rs`): **120 checked, 0 errors**
  (first run clean)

Note: `gen_corpus_v105.py`, `verify_v105_holdout.py`,
`verify_v105_rs.py` and `verify_v105_common.py` were written after
the plan commit 43d7921a and are committed with this batch (same
as v20–v104 practice); no v105 generation preceded the plan
commit. No bring-up fixes were needed.

## Batch 2 — RS TenGigabitEthernet (2026-12-06)

Generator: `gen_corpus_v105.py rs_tgi`. Profiles P335–P340
(plan §2).

- generated **360** records (6 profiles × 4 rules × 15)
- prompt dedupes **0**
- final **360**: revised_schema 360; verdicts allowed 231 /
  not_allowed 129; splits train 335 / dev 25 (quota 24, exactly
  the planned split)
- independent verification `verify_v105_rs.py` (fresh code: zero
  overlap vs prior files and holdout-v105, no holdout profile,
  verdict re-evaluation from prompt text): **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: 120 checked, 0 errors

## Drops summary (whole build)

- yangson drops: n/a — RS records carry `validation: {tool: none}`
  (profile rules, not base schema; v23–v103 precedent)
- prompt-collision dedupes: holdout 0, RS 0
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV/SR/TE TenGigabitEthernet depth was v104; PM breadth exhausted
  at v21, PV NO_RENDERER

## Finalize (2026-12-06)

`gen_corpus_v105.py finalize` assembled the RS part (360) into
`train_v105_additions.jsonl` (**335**) and
`dev_v105_additions.jsonl` (**25**) and wrote
`manifest_v105_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v104 set
+ v105 train/dev additions): **75,118 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,118 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v104**, the usual depth
pattern: every RS rule-target leaf was already evidenced by
v104, so this tranche adds RS depth, not new paths.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v105 (gated in-generator; independently verified by
verify_v105_holdout.py / verify_v105_rs.py, all 0 errors). Git
freeze check: the v105 commits (plan 43d7921a, batches and this
finalize) touch only v105 files — no v1–v104 corpus file,
generator, or the scoped library was modified. (Interleaved
parallel work on the candidate-v98 Tinker run — its log files
and record commits — touches no corpus files and was left
untouched by this job, per plan §3.)

Corpus totals after v105: **train 121,379 + 335 = 121,714**;
dev 5,978 + 25 = 6,003; holdouts 15,861 + 120 = 15,981.

MILESTONE: with v105 the TenGigabitEthernet interface-native
subtrees have full IV/SR/TE/RS depth (RS over 24 of the 86
range leaves; the remaining 62 range leaves and the enumeration
classes keep IV/SR/TE depth only). Next frontiers: the deferred
protocol-under-TenGig subtrees (ospfv3 first, the v95 order),
the remaining interface list types, cross-family compositions
tranche 2+, or the held B1 library extension. Blockers
unchanged (B1, VRF_DEF_MUST, NO_RENDERER); reserved pools stay
holdout-only; training held, $0 spend.
