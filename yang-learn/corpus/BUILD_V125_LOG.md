# Corpus v125 build log — DEPTH tranche 122 (RS, FiftyGigabitEthernet interface-native profiles)

Plan: `yang-learn/CORPUS_V125_PLAN.md` (commit f70aef20, committed
BEFORE any v125 generation). Built 2026-12-07 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. RS-only tranche over the v124
FiftyGigabitEthernet ground: hand-authored deployment profiles
P415–P420 train, P421/P422 holdout, each rule a declarative
predicate over one of the v124 range classes, 15 questions per
rule, verdicts computed by the in-generator predicate and
re-evaluated independently by fresh checker code. Method: pyang
facts only, fresh reserved holdout first with zero overlap,
independent verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training. Supply disclosure
(plan §0/§1): the v124 GO supply carries 86 range classes
(re-derived this run: exactly 113 classes, 86 range / 27
enumeration, all 24 chosen leaves present with ranges identical
to the v115 FortyGigabitEthernet values after list-type
normalization), so the 24 train rules use 24 distinct leaves
with no reuse anywhere in train; within-profile
leaf-disjointness holds in full. The 24 leaves, predicates,
thresholds and question values are carried from v115 (the
identical FortyGigabitEthernet set) with only the interface list
type changed.

Baseline: train 132,359 / dev 6,763 / holdouts 19,073; coverage
75,134 raw / 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — Holdout-v125 (2026-12-07)

Generator: `gen_corpus_v125.py holdout`. Profiles P421/P422 only
(plan §2), generated BEFORE any train part.

- generated **120**: RS 120 (2 profiles × 4 rules × 15)
- prompt-overlap dedupes **0** — zero-overlap gate inside the
  generator (against all v1–v124 train/dev files, parts, holdouts,
  bench v1) passed before writing
- final **120**: revised_schema 120
- independent verification: `verify_v125_holdout.py` (fresh code:
  split field, reservation profiles only, zero overlap vs all
  other files, verdict re-evaluation by parsing the rule text
  and tested value back out of the prompt via
  `verify_v125_common.evaluate_rs`): **120 checked, 0 errors**
  (first run clean)

Note: `gen_corpus_v125.py`, `verify_v125_holdout.py`,
`verify_v125_rs.py` and `verify_v125_common.py` were written after
the plan commit f70aef20 and are committed with this batch (same
as v20–v124 practice); no v125 generation preceded the plan
commit. Disclosed adaptations: the generator was adapted from
gen_corpus_v115.py (FortyGigabitEthernet → FiftyGigabitEthernet,
profiles P375–P382 → P415–P422, version ids v115 → v125 /
v114 → v124, part name rs_fgi → rs_50gi, tranche 112 → 122,
range-class count 85 → 86, NO-GO count 63 → 62, finalize
base-file set extended with the v115–v124 additions) and diffed
against gen_corpus_v115.py (normalizing the renamed tokens)
before any generation: the only differences are the intended
version/list-type/profile/count changes. All files passed
py_compile before any generation.

## Batch 2 — RS FiftyGigabitEthernet (2026-12-07)

Generator: `gen_corpus_v125.py rs_50gi`. Profiles P415–P420
(plan §2).

- generated **360** records (6 profiles × 4 rules × 15)
- prompt dedupes **0**
- final **360**: revised_schema 360; verdicts allowed 231 /
  not_allowed 129; splits train 335 / dev 25 (quota 24, exactly
  the planned split)
- independent verification `verify_v125_rs.py` (fresh code: zero
  overlap vs prior files and holdout-v125, no holdout profile,
  verdict re-evaluation from prompt text): **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: 120 checked, 0 errors

## Drops summary (whole build)

- yangson drops: n/a — RS records carry `validation: {tool: none}`
  (profile rules, not base schema; v23–v123 precedent)
- prompt-collision dedupes: holdout 0, RS 0
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV/SR/TE FiftyGigabitEthernet depth was v124; PM breadth
  exhausted at v21, PV NO_RENDERER

## Finalize (2026-12-07)

`gen_corpus_v125.py finalize` assembled the RS part (360) into
`train_v125_additions.jsonl` (**335**) and
`dev_v125_additions.jsonl` (**25**) and wrote
`manifest_v125_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v124 set
+ v125 train/dev additions): **75,134 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,134 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v124**, the usual depth
pattern: every RS rule-target leaf was already evidenced by
v124, so this tranche adds RS depth, not new paths.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v125 (gated in-generator; independently verified by
verify_v125_holdout.py / verify_v125_rs.py, all 0 errors). Git
freeze check: the v125 commits (plan f70aef20, batches 8b49d07b /
1e69e791 and this finalize) touch only v125 files — no v1–v124
corpus file, generator, or the scoped library was modified.

Corpus totals after v125: **train 132,359 + 335 = 132,694**;
dev 6,763 + 25 = 6,788; holdouts 19,073 + 120 = 19,193.

MILESTONE: with v125 the FiftyGigabitEthernet interface-native
subtrees have full IV/SR/TE/RS depth (RS over 24 of the 86
range leaves; the remaining 62 range leaves and the enumeration
classes keep IV/SR/TE depth only). Next frontiers: the deferred
protocol-under-FiftyGig subtrees (ospfv3 first, the v95/v106/v116
order), the remaining interface list types, cross-family
compositions tranche 2+, or the held B1 library extension.
Blockers unchanged (B1, VRF_DEF_MUST, NO_RENDERER); reserved
pools stay holdout-only; training held, $0 spend.
