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

## Finalize (2026-12-04)

`gen_corpus_v75.py finalize` assembled the RS part (360) into
`train_v75_additions.jsonl` (**335**) and
`dev_v75_additions.jsonl` (**25**) and wrote
`manifest_v75_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v74 set +
v75 train/dev additions): **75,081 raw / 39,745 normalized**
(of 154,052 / 68,248 eligible; 75,081 raw = 97.4% of the
77,026-path 50% goal) — **flat vs v74**, as planned: every RS
rule-target leaf was already evidenced by v74.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v75 (gated in-generator; independently verified by
verify_v75_holdout.py / verify_v75_rs.py, all 0 errors). Git
freeze check: since the v74 coverage commit ec2ee475, only the
v75 plan, generator, verifiers and v75 files were created — no
v1–v74 corpus file, generator, or the scoped library was touched
(the untracked docs/CLARIFY_BENCHMARK_SCOPE.md, outputs/ and
yang-learn/tinker-* entries predate or are unrelated to this
build).

Corpus totals after v75: **train 107,117 + 335 = 107,452**;
dev (incl. base) 4,862 + 25 = 4,887; holdouts 11,505 + 120
(v75) = 11,625.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified; the same absence documented in v61 for
EIGRP, NHRP, Cisco-IOS-XE-ip and Cisco-IOS-XE-umbrella, and in
the v72 plan inventory for most other never-probed subtrees),
VRF_DEF_MUST, NO_RENDERER for PV on the new families.
MILESTONE: with v75 the radius and tacacs trees have full
IV/SR/TE/RS depth over all 32 yangson-arbitrable classes probed
in v74 plan §1 (RS over all 22 range classes; the 10 enumeration
classes keep IV/SR/TE depth only). Next frontiers: cross-family
compositions, or new arbitrable ground. The 20,220 interface
facts at the reserved lists stay holdout-only by design, as do
the 2,300 non-interface facts in the v5/v6 reserved hash slices.
Token counts not computed (tokenizer file absent on this VM,
same as v4–v74).
