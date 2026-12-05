# Corpus v75 build log — DEPTH tranche 73 (RS, radius + tacacs profiles)

Plan: `yang-learn/CORPUS_V75_PLAN.md` (commit 95c93273, committed
BEFORE any v75 generation). RS-only: authored profiles P223–P228
train, P229/P230 holdout over all 22 v74 range classes (all
re-verified in wide_facts 2026-12-04, ranges identical,
must/when-free; the 10 v74 enumeration classes are NOT RS targets
— numeric predicates only). Supply disclosure (plan §1): 22
distinct range leaves for 32 rule slots — within-profile
leaf-disjointness holds in full (the v23 guard); cross-profile
reuses carry a different predicate, threshold set and question
values in every case (the v44 pattern); no padding. Method:
pyang facts only, profile predicates in-generator, fresh reserved
holdout first with zero overlap, independent verification per
batch, direct-to-main commits, no Co-Authored-By trailer, $0
spend, no training.

Baseline: train 107,117 / dev 4,862 / holdouts 11,505; coverage
75,081 raw / 39,745 normalized (97.4% of the 77,026 goal).

## Batch 1 — Holdout-v75 (2026-12-04)

Generator: `gen_corpus_v75.py holdout`. RS from the plan §2
holdout profiles only (P229/P230, reserved — never in any
train/dev record).

- total **120**: revised_schema 120
- prompt-overlap dedupes: **0** — zero-overlap gate inside the
  generator (against all v1–v74 train/dev files, parts_v3–v74,
  holdout-v3–v74, held_out_v3, bench v1) passed before writing
- independent verification: `verify_v75_holdout.py` (fresh code:
  split field, reservation — P229/P230 only, zero overlap vs all
  other files, every verdict re-evaluated by parsing the rule
  text and tested value(s) back out of the prompt):
  **120 checked, 0 errors** (first run clean)

Note: `gen_corpus_v75.py`, `verify_v75_holdout.py`,
`verify_v75_rs.py` and `verify_v75_common.py` were written after
the plan commit 95c93273 and are committed with this batch (same
as v20–v74 practice); no v75 generation preceded the plan
commit. A pre-generation check additionally verified all 480
profile question values lie inside their leaves' base schema
ranges, that every profile's rules are leaf-disjoint within the
profile, and that the 22 chosen leaves are exactly the v74 range
supply (all covered at least once in train).

## Batch 2 — RS radius+tacacs (2026-12-04)

Generator: `gen_corpus_v75.py rs_radtac`. Profiles P223–P228,
4 rules × 15 questions each.

- generated **360** records; prompt dedupes **0**
- final **360**: revised_schema 360 (allowed 223 / not_allowed
  137); splits train 335 / dev 25 (exactly the plan's
  group-ordered quota prediction)
- independent verification `verify_v75_rs.py` (fresh code: zero
  overlap vs prior files and holdout-v75, no holdout profile,
  every verdict re-evaluated from prompt text): **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  RS part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: n/a (RS records carry no yangson arbitration)
- prompt-collision dedupes: holdout 0, RS 0
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV/SR/TE radius+tacacs depth was v74; PM breadth exhausted at
  v21, PV NO_RENDERER
