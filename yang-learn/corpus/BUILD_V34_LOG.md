# Corpus v34 build log — DEPTH tranche 32 (IV + SR/TE, AAA headroom)

Plan: `yang-learn/CORPUS_V34_PLAN.md` (committed before generation,
beb2952). Second-pass depth: the five probed-GO AAA common-criteria
headroom classes left out of the v32 IV rotation (special-case,
lifetime minutes / month / seconds / year), re-probed fresh
2026-12-03 (11 instances, all arbitrated at the expected node).
Method: pyang facts only, yangson verdicts only, fresh reserved
holdout first with zero overlap, independent verification per
batch, direct-to-main commits, no Co-Authored-By trailer, $0
spend, no training.

Baseline: train 81,001 / dev 3,502 / holdouts 3,546; coverage
74,955 raw / 39,619 normalized (97.3% of the 77,026 goal).

## Batch 1 — Holdout-v34 (2026-12-03)

Generator: `gen_corpus_v34.py holdout`. IV + SR/TE from reserved
material only (plan §2): POL-HOLDOUT names + disjoint value pools
+ the holdout-only max-sessions 4242 companion on IV states.

- total **24**: instance_validity 10, state_reconstruction 7,
  typed_edit 7
- yangson drops: 0 (IV 0, SR/TE 0 — every intended label
  confirmed, every SR/TE pair apply-checked in-generator)
- zero-overlap gate inside the generator (against all v1–v33
  train/dev files, parts_v3–parts_v33, holdout-v3–v33, bench
  v1) passed before writing: 0 dropped
- independent verification: `verify_v34_holdout.py` (fresh code:
  split field, train-name exclusion, zero overlap vs all other
  files, yangson re-validation, independent apply-check):
  **24 checked, 0 errors** (first run clean)

Note: `gen_corpus_v34.py`, `verify_v34_holdout.py`,
`verify_v34_iv.py`, `verify_v34_srte.py` and
`verify_v34_common.py` were written after the plan commit
beb2952 and are committed with this batch (same as v20–v33);
no v34 generation preceded the plan commit.

## Batch 2 — IV AAA headroom (2026-12-03)

Generator: `gen_corpus_v34.py iv_aaa`. The five §1 classes, four
rounds each (POL-CORE and POL-EDGE contexts, with and without a
companion leaf — max-sessions 2000 / session-id common — so
repeated bad values stay distinct, the v32 round-B mechanism).

- generated **80** records: invalid 40 / valid 40 (16 per class)
- yangson drops: **0** — every intended verdict confirmed,
  every invalid rejected at the expected node
- prompt dedupe vs all prior files + holdout-v34: 0 dropped
- splits: train 64 / dev 16 (group-ordered quota 8 — whole
  groups to dev until the quota is met; two 8-record groups
  landed in dev, the v32 pattern)
- independent verification `verify_v34_iv.py` (fresh code: zero
  overlap vs prior files and holdout-v34, holdout-marker
  exclusion, yangson re-validation of every on-disk instance
  file): **80 checked, 0 errors** (first run clean)

## Batch 3 — SR/TE AAA headroom (2026-12-03)

Generator: `gen_corpus_v34.py srte_aaa`. Seven scenario templates
(set special-case, set lifetime minutes, set lifetime month, set
lifetime seconds, set lifetime year, add common-criteria entry
with special-case, remove common-criteria entry carrying
special-case) × 4 variants, each as a state_reconstruction +
typed_edit pair, apply-checked in-generator with the v32
transparent-path applier (`_apply34`).

- generated **56** records; yangson drops: **0** (every
  before/after state valid, every pair apply-checked)
- prompt dedupe: 0 dropped
- final **56**: state_reconstruction 28 / typed_edit 28;
  splits train 50 / dev 6 (group-ordered quota 6)
- independent verification `verify_v34_srte.py` (fresh code:
  zero overlap vs prior files, holdout-v34 and the IV part,
  holdout-marker exclusion, yangson re-validation of every
  on-disk before/after file, independent apply-check):
  **56 checked, 0 errors** (first run clean); holdout-v34
  re-verified in the same session: **24 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: 0 across all batches (holdout 0, IV 0, SR/TE 0
  — every intended label confirmed)
- prompt-collision dedupes: 0 (holdout 0 overlap, IV 0, SR/TE 0)
- ambiguous-schema exclusions: none new; the v32 NO-GO classes
  (unqualified members, union-typed group/cache leaves, all
  must/when facts) were excluded at plan time, never generated
- relabels: 0; padding: none
- PM / PV / RS: not generated in this tranche — second-pass
  IV/SR/TE depth only per plan (PV NO_RENDERER; RS over these
  leaves already exists in v33 for four of the five)

## Finalize (2026-12-03)

`gen_corpus_v34.py finalize` assembled the IV part (80) and the
SR/TE part (56) into `train_v34_additions.jsonl` (**114**) and
`dev_v34_additions.jsonl` (**22**) and wrote
`manifest_v34_addendum.json`. By family: train = IV 64, SR 25,
TE 25; dev = IV 16, SR 3, TE 3.

Strict coverage (v3_coverage.py accounting, file set = v33
set + v34 train/dev additions): **74,955 raw / 39,619
normalized — flat** (of 154,052 / 68,248 eligible; 74,955 raw
= 97.3% of the 77,026-path 50% goal). Exactly as the plan
expected: every headroom leaf was already evidenced by v32
IV/SR/TE records (day/hours siblings) and v33 RS records. The
tranche's gain is depth, not breadth.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v34 (gated in-generator; independently verified by
verify_v34_iv.py / verify_v34_srte.py / verify_v34_holdout.py).
Git freeze check: since the v33 coverage commit 4e73ca2, only
v34 files were created — no v1–v33 corpus file, generator, or
the scoped library was touched (the untracked
docs/CLARIFY_BENCHMARK_SCOPE.md and outputs/ entries predate
this build and are unrelated).

Corpus totals after v34: **train 81,001 + 114 = 81,115**;
dev (incl. base) 3,502 + 22 = 3,524; holdouts 3,546 + 24
(v34) = 3,570.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified), VRF_DEF_MUST, NO_RENDERER for PV on the
new families. With v34 every probed-GO AAA class has IV/SR/TE
depth, completing the second-pass AAA headroom. Remaining
frontiers need a fresh methodology call: second-pass depth in
earlier families, cross-family compositions, or new arbitrable
ground (new probes into un-probed subtrees — e.g. the rest of
the aaa tree, which v32 left un-probed); the 20,220 interface
facts at the reserved lists stay holdout-only by design, as do
the 2,300 non-interface facts in the v5/v6 reserved hash
slices. Token counts not computed (tokenizer file absent on
this VM, same as v4–v33).
