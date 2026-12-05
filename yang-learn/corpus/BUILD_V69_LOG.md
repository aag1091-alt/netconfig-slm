# Corpus v69 build log — DEPTH tranche 67 (IV + SR/TE, cts tree)

Plan: `yang-learn/CORPUS_V69_PLAN.md` (commit 7d05188, committed
BEFORE any v69 generation). IV + SR/TE only for `/native/cts/`
(Cisco-IOS-XE-cts); RS deferred to v70 (the v67→v68 pattern).
Method: pyang facts only, yangson verdicts only, fresh reserved
holdout first with zero overlap, independent verification per
batch, direct-to-main commits, no Co-Authored-By trailer, $0
spend, no training.

Baseline: train 104,323 / dev 4,618 / holdouts 10,665; coverage
75,073 raw / 39,737 normalized (97.4% of the 77,026 goal).

## Batch 1 — Holdout-v69 (2026-12-04)

Generator: `gen_corpus_v69.py holdout`. IV + SR/TE from the plan
§2 reservations only (name HOLD69CT, pid 6900, ip 10.99.0.1,
disjoint holdout value pools).

- total **118**: instance_validity 62, state_reconstruction 28,
  typed_edit 28
- yangson drops: IV 0, SR/TE 0
- prompt-overlap dedupes: **0** — zero-overlap gate inside the
  generator (against all v1–v68 train/dev files, parts_v3–v68,
  holdout-v3–v68, held_out_v3, bench v1) passed before writing
- independent verification: `verify_v69_holdout.py` (fresh code:
  split field, reservation — HOLD69CT / 10.99.0.1 / 6900 tokens
  on every non-context-invariant record, the 23 context-invariant
  classes waived per plan §2, zero overlap vs all other files,
  yangson re-validation of every instance file, SR/TE
  apply-check): **118 checked, 0 errors** (first run clean)

Note: `gen_corpus_v69.py`, `verify_v69_holdout.py`,
`verify_v69_iv.py`, `verify_v69_srte.py` and
`verify_v69_common.py` were written after the plan commit
7d05188 and are committed with this batch (same as v20–v68
practice); no v69 generation preceded the plan commit.

Generator naming fix (disclosed, batch 1 amended pre-push): the
first holdout generation carried template-carryover identifiers
from the v67 generator it was adapted from (train contexts
EXP67A/B/C, class slug prefix cts_67_, instance subdirectories
iv67/srte67). The constants were corrected to the v69 forms
(EXP69A/B/C, cts_69_, iv69/srte69), the holdout was regenerated
(identical 118 records, 0 drops, 0 overlap — only the SR/TE
instance-file paths changed), re-verified 0 errors, and batch 1
was amended before any push. No labels changed.

## Batch 2 — IV cts (2026-12-04)

Generator: `gen_corpus_v69.py iv_cts`. All 31 §1 classes,
matched train-context cases per class.

- generated **234** records; yangson drops **0**
- prompt dedupes **53** — all within-batch: the 23
  context-invariant classes produce identical states under both
  train contexts, so their second-context cases dedupe away
  (the v65/v67 pattern)
- final **181**: instance_validity 181 (invalid 57 / valid 124);
  splits train 153 / dev 28
- independent verification `verify_v69_iv.py` (fresh code: zero
  overlap vs prior files and holdout-v69, yangson re-validation
  of every instance file): **181 checked, 0 errors** (first run
  clean)

## Batch 3 — SR/TE cts (2026-12-04)

Generator: `gen_corpus_v69.py srte_cts`. Paired
state_reconstruction / typed_edit over the 28 eligible §1
classes, op rotation set/add/unset by class index, 4 variants
each.

- generated **224** records; yangson drops **0**
- prompt dedupes **32** (context-invariant classes repeat states
  across variant contexts, the batch-2 pattern)
- final **192**: state_reconstruction 96 / typed_edit 96;
  splits train 166 / dev 26
- independent verification `verify_v69_srte.py` (fresh code:
  zero overlap vs prior files, holdout-v69 and the IV part,
  yangson re-validation of every before/after file, independent
  apply-check): **192 checked, 0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: 0 across all batches
- prompt-collision dedupes: holdout 0, IV 53, SR/TE 32 (all
  within-batch context-invariant duplicates, batch 2/3 notes)
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v70 (plan §5); PM breadth exhausted at v21, PV NO_RENDERER

## Finalize (2026-12-04)

`gen_corpus_v69.py finalize` assembled the IV + SR/TE parts
(373) into `train_v69_additions.jsonl` (**319**) and
`dev_v69_additions.jsonl` (**54**) and wrote
`manifest_v69_addendum.json`. By family: train = IV 153,
SR 83, TE 83; dev = IV 28, SR 13, TE 13.

Strict coverage (v3_coverage.py accounting, file set = v68
set + v69 train/dev additions): **75,075 raw / 39,739
normalized** (of 154,052 / 68,248 eligible; 75,075 raw =
97.4% of the 77,026-path 50% goal) — **+2/+2 vs v68**: two cts
leaves first directly evidenced by IV/SR/TE records (depth
tranches usually stay flat; the measured gain is reported as
computed).

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v69 (gated in-generator; independently verified by
verify_v69_holdout.py / verify_v69_iv.py / verify_v69_srte.py,
all 0 errors). Git freeze check: since the v68 coverage commit
bdbe538, only the v69 plan, generator, verifiers and v69 files
were created — no v1–v68 corpus file, generator, or the scoped
library was touched (the untracked docs/CLARIFY_BENCHMARK_
SCOPE.md, outputs/ and yang-learn/tinker-smoke/ entries predate
or are unrelated to this build).

Corpus totals after v69: **train 104,323 + 319 = 104,642**;
dev (incl. base) 4,618 + 54 = 4,672; holdouts 10,665 + 118
(v69) = 10,783.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified; the same absence documented in v61/v63/v65
for EIGRP, NHRP, Cisco-IOS-XE-ip and Cisco-IOS-XE-umbrella),
VRF_DEF_MUST, NO_RENDERER for PV on the new families.
MILESTONE: with v69 the cts tree has IV/SR/TE depth over all
31 yangson-arbitrable classes probed in plan §1 (42 candidates,
0 pre-excluded, 11 NO-GO excluded at plan time). Next
frontiers: RS profiles over the v69 range classes (v70), then
the last subtree probed in v61 plan §1 (object-group 43 GO,
almost all enumerations), cross-family compositions, or new
arbitrable ground. The 20,220 interface facts at the reserved
lists stay holdout-only by design, as do the 2,300 non-interface
facts in the v5/v6 reserved hash slices. Token counts not
computed (tokenizer file absent on this VM, same as v4–v68).
