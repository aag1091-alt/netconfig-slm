# Corpus v70 build log — DEPTH tranche 68 (RS, cts profiles)

Plan: `yang-learn/CORPUS_V70_PLAN.md` (commit b121cbc, committed
BEFORE any v70 generation). RS only for the cts tree: authored
profiles P207–P212 train, P213/P214 holdout. Method: pyang facts
only, fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training.

Baseline: train 104,642 / dev 4,672 / holdouts 10,783; coverage
75,075 raw / 39,739 normalized (97.4% of the 77,026 goal).

Supply note (plan §1): only 20 range classes exist in the v69 GO
set, so leaves are reused ACROSS profiles (different predicates,
thresholds and question values), never within one profile — the
v44 pattern. The 11 v69 enumeration classes are not RS targets.

## Batch 1 — Holdout-v70 (2026-12-04)

Generator: `gen_corpus_v70.py holdout`. RS profiles P213/P214
only (plan §2 reservations).

- total **120**: revised_schema 120
- prompt-overlap dedupes: **0** — zero-overlap gate inside the
  generator (against all v1–v69 train/dev files, parts_v3–v69,
  holdout-v3–v69, held_out_v3, bench v1) passed before writing
- independent verification: `verify_v70_holdout.py` (fresh code:
  split field, reservation — P213/P214 only, zero overlap vs all
  other files, every verdict re-evaluated by parsing the rule
  text and tested value(s) back out of the prompt):
  **120 checked, 0 errors** (first run clean)

Note: `gen_corpus_v70.py`, `verify_v70_holdout.py`,
`verify_v70_rs.py` and `verify_v70_common.py` were written after
the plan commit b121cbc and are committed with this batch (same
as v20–v69 practice); no v70 generation preceded the plan commit.

## Batch 2 — RS cts (2026-12-04)

Generator: `gen_corpus_v70.py rs_cts`. Authored profiles
P207–P212 (plan §2), 4 rules × 15 questions each.

- generated **360** records; prompt dedupes **0**
- final **360**: revised_schema 360 (allowed 228 / not_allowed
  132); splits train 335 / dev 25 (the plan's quota-24
  expectation, exactly)
- independent verification `verify_v70_rs.py` (fresh code: zero
  overlap vs prior files and holdout-v70, every verdict
  re-evaluated from the prompt text): **360 checked, 0 errors**
  (first run clean)

## Drops summary (whole build)

- yangson drops: n/a (RS records carry no yangson arbitration)
- prompt-collision dedupes: holdout 0, RS 0
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche — IV/SR/TE
  cts depth was v69; PM breadth exhausted at v21, PV NO_RENDERER

## Finalize (2026-12-04)

`gen_corpus_v70.py finalize` assembled the RS part (360) into
`train_v70_additions.jsonl` (**335**) and
`dev_v70_additions.jsonl` (**25**) and wrote
`manifest_v70_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v69 set +
v70 train/dev additions): **75,075 raw / 39,739 normalized**
(of 154,052 / 68,248 eligible; 75,075 raw = 97.4% of the
77,026-path 50% goal) — **flat vs v69**, as planned: every RS
rule-target leaf was already evidenced by v69.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v70 (gated in-generator; independently verified by
verify_v70_holdout.py / verify_v70_rs.py, all 0 errors). Git
freeze check: since the v69 coverage commit 9c6fe71, only the
v70 plan, generator, verifiers and v70 files were created — no
v1–v69 corpus file, generator, or the scoped library was touched
(the untracked docs/CLARIFY_BENCHMARK_SCOPE.md, outputs/ and
yang-learn/tinker-smoke/ entries predate or are unrelated to
this build).

Corpus totals after v70: **train 104,642 + 335 = 104,977**;
dev (incl. base) 4,672 + 25 = 4,697; holdouts 10,783 + 120
(v70) = 10,903.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified; the same absence documented in v61/v63/v65
for EIGRP, NHRP, Cisco-IOS-XE-ip and Cisco-IOS-XE-umbrella),
VRF_DEF_MUST, NO_RENDERER for PV on the new families.
MILESTONE: with v70 the cts tree has full IV/SR/TE/RS depth over
all 20 range classes and IV/SR/TE depth over all 31
yangson-arbitrable classes probed in v69 plan §1. Next
frontiers: the last subtree probed in v61 plan §1 (object-group
43 GO, almost all enumerations), cross-family compositions, or
new arbitrable ground. The 20,220 interface facts at the
reserved lists stay holdout-only by design, as do the 2,300
non-interface facts in the v5/v6 reserved hash slices. Token
counts not computed (tokenizer file absent on this VM, same as
v4–v69).
