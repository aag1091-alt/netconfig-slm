# Corpus v115 build log — DEPTH tranche 112 (RS, FortyGigabitEthernet interface-native profiles)

Plan: `yang-learn/CORPUS_V115_PLAN.md` (commit 669bff6d, committed
BEFORE any v115 generation). Built 2026-12-06 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. RS-only tranche over the v114
FortyGigabitEthernet ground: hand-authored deployment profiles
P375–P380 train, P381/P382 holdout, each rule a declarative
predicate over one of the v114 range classes, 15 questions per
rule, verdicts computed by the in-generator predicate and
re-evaluated independently by fresh checker code. Method: pyang
facts only, fresh reserved holdout first with zero overlap,
independent verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training. Supply disclosure
(plan §0/§1): the v114 GO supply carries 85 range classes
(re-derived this run: exactly 112 classes, 85 range / 27
enumeration, all 24 chosen leaves present with ranges identical
to the v105 TenGigabitEthernet values after list-type
normalization), so the 24 train rules use 24 distinct leaves
with no reuse anywhere in train; within-profile
leaf-disjointness holds in full. The 24 leaves, predicates,
thresholds and question values are carried from v105 (the
identical TenGigabitEthernet set) with only the interface list
type changed.

Baseline: train 126,857 / dev 6,374 / holdouts 17,465; coverage
75,125 raw / 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — Holdout-v115 (2026-12-06)

Generator: `gen_corpus_v115.py holdout`. Profiles P381/P382 only
(plan §2), generated BEFORE any train part.

- generated **120**: RS 120 (2 profiles × 4 rules × 15)
- prompt-overlap dedupes **0** — zero-overlap gate inside the
  generator (against all v1–v114 train/dev files, parts, holdouts,
  bench v1) passed before writing
- final **120**: revised_schema 120
- independent verification: `verify_v115_holdout.py` (fresh code:
  split field, reservation profiles only, zero overlap vs all
  other files, verdict re-evaluation by parsing the rule text
  and tested value back out of the prompt via
  `verify_v115_common.evaluate_rs`): **120 checked, 0 errors**
  (first run clean)

Note: `gen_corpus_v115.py`, `verify_v115_holdout.py`,
`verify_v115_rs.py` and `verify_v115_common.py` were written after
the plan commit 669bff6d and are committed with this batch (same
as v20–v114 practice); no v115 generation preceded the plan
commit. Disclosed adaptation fixes, all caught BEFORE any record
was generated: three string literals in the finalize addendum
lost their opening quote during the v105→v115 text adaptation
(lines 478, 506, 522) — each was restored and the adapted
generator was diffed against gen_corpus_v105.py to confirm the
only differences are the intended version/list-type/profile
changes; the generator then compiled clean.

## Batch 2 — RS FortyGigabitEthernet (2026-12-06)

Generator: `gen_corpus_v115.py rs_fgi`. Profiles P375–P380
(plan §2).

- generated **360** records (6 profiles × 4 rules × 15)
- prompt dedupes **0**
- final **360**: revised_schema 360; verdicts allowed 231 /
  not_allowed 129; splits train 335 / dev 25 (quota 24, exactly
  the planned split)
- independent verification `verify_v115_rs.py` (fresh code: zero
  overlap vs prior files and holdout-v115, no holdout profile,
  verdict re-evaluation from prompt text): **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: 120 checked, 0 errors

## Drops summary (whole build)

- yangson drops: n/a — RS records carry `validation: {tool: none}`
  (profile rules, not base schema; v23–v113 precedent)
- prompt-collision dedupes: holdout 0, RS 0
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV/SR/TE FortyGigabitEthernet depth was v114; PM breadth
  exhausted at v21, PV NO_RENDERER

## Finalize (2026-12-06)

`gen_corpus_v115.py finalize` assembled the RS part (360) into
`train_v115_additions.jsonl` (**335**) and
`dev_v115_additions.jsonl` (**25**) and wrote
`manifest_v115_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v114 set
+ v115 train/dev additions): **75,125 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,125 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v114**, the usual depth
pattern: every RS rule-target leaf was already evidenced by
v114, so this tranche adds RS depth, not new paths.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v115 (gated in-generator; independently verified by
verify_v115_holdout.py / verify_v115_rs.py, all 0 errors). Git
freeze check: the v115 commits (plan 669bff6d, batches 5927fb3e /
e8394a57 and this finalize) touch only v115 files — no v1–v114
corpus file, generator, or the scoped library was modified.

Corpus totals after v115: **train 126,857 + 335 = 127,192**;
dev 6,374 + 25 = 6,399; holdouts 17,465 + 120 = 17,585.

MILESTONE: with v115 the FortyGigabitEthernet interface-native
subtrees have full IV/SR/TE/RS depth (RS over 24 of the 85
range leaves; the remaining 61 range leaves and the enumeration
classes keep IV/SR/TE depth only). Next frontiers: the deferred
protocol-under-FortyGig subtrees (ospfv3 first, the v106 order),
the remaining interface list types, cross-family compositions
tranche 2+, or the held B1 library extension. Blockers
unchanged (B1, VRF_DEF_MUST, NO_RENDERER); reserved pools stay
holdout-only; training held, $0 spend.
