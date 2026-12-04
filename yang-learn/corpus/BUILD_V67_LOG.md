# Corpus v67 build log — DEPTH tranche 65 (IV + SR/TE, segment-routing tree)

Plan: `yang-learn/CORPUS_V67_PLAN.md` (commit 9168cdc, committed
BEFORE any v67 generation). IV + SR/TE only for
`/native/segment-routing/` (Cisco-IOS-XE-segment-routing); RS
deferred to v68 (the v65→v66 pattern). Method: pyang facts only,
yangson verdicts only, fresh reserved holdout first with zero
overlap, independent verification per batch, direct-to-main
commits, no Co-Authored-By trailer, $0 spend, no training.

Baseline: train 103,330 / dev 4,537 / holdouts 10,345; coverage
75,072 raw / 39,736 normalized (97.4% of the 77,026 goal).

## Batch 1 — Holdout-v67 (2026-12-04)

Generator: `gen_corpus_v67.py holdout`. IV + SR/TE from the plan
§2 reservations only (name HOLD67SR, pid 6700, ip 10.99.0.1,
disjoint holdout value pools).

- total **200**: instance_validity 152, state_reconstruction 24,
  typed_edit 24
- yangson drops: IV 0; SR/TE 2 (one pair — V67-HSR-009 /
  V67-HTE-010 — whose before-state yangson rejected; dropped,
  never relabeled, per the established discipline)
- prompt-overlap dedupes: **0** — zero-overlap gate inside the
  generator (against all v1–v66 train/dev files, parts_v3–v66,
  holdout-v3–v66, held_out_v3, bench v1) passed before writing
- independent verification: `verify_v67_holdout.py` (fresh code:
  split field, reservation — HOLD67SR / 10.99.0.1 / 6700 tokens
  on every non-context-invariant record, the 49 context-invariant
  classes waived per plan §2, zero overlap vs all other files,
  yangson re-validation of every instance file, SR/TE
  apply-check): **200 checked, 0 errors** (first run clean)

Note: `gen_corpus_v67.py`, `verify_v67_holdout.py`,
`verify_v67_iv.py`, `verify_v67_srte.py` and
`verify_v67_common.py` were written after the plan commit
9168cdc and are committed with this batch (same as v20–v66
practice); no v67 generation preceded the plan commit.

## Batch 2 — IV segment-routing (2026-12-04)

Generator: `gen_corpus_v67.py iv_segrout`. All 76 §1 classes,
matched train-context cases per class.

- generated **640** records; yangson drops **0**
- prompt dedupes **100** — all within-batch: the 49
  context-invariant classes produce identical states under both
  train contexts, so their second-context cases dedupe away
  (the v65 pattern, 150 dedupes there)
- final **540**: instance_validity 540 (invalid 189 / valid 351);
  splits train 510 / dev 30
- independent verification `verify_v67_iv.py` (fresh code: zero
  overlap vs prior files and holdout-v67, yangson re-validation
  of every instance file): **540 checked, 0 errors** (first run
  clean)

## Batch 3 — SR/TE segment-routing (2026-12-04)

Generator: `gen_corpus_v67.py srte_segrout`. Paired
state_reconstruction / typed_edit over the 25 eligible §1
classes, op rotation set/add/unset by class index, 4 variants
each.

- generated **200** records; yangson drops **8** (4 SR/TE pairs,
  all `before:invalid` — the before-state of one eligible class's
  variants yangson rejects; dropped, never relabeled — the same
  class lost its holdout pair in batch 1)
- prompt dedupes **18** (context-invariant classes repeat states
  across variant contexts, the batch-2 pattern)
- final **174**: state_reconstruction 87 / typed_edit 87;
  splits train 148 / dev 26
- independent verification `verify_v67_srte.py` (fresh code: zero
  overlap vs prior files, holdout-v67 and the IV part, yangson
  re-validation of every before/after file, independent
  apply-check): **174 checked, 0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: holdout SR/TE 2 (one pair), IV 0, SR/TE 8
  (four pairs) — all `before:invalid` on one eligible class,
  dropped never relabeled
- prompt-collision dedupes: holdout 0, IV 100 (within-batch
  context-invariant duplicates, batch 2 note), SR/TE 18
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v68 (plan §5); PM breadth exhausted at v21, PV NO_RENDERER

## Finalize (2026-12-04)

`gen_corpus_v67.py finalize` assembled the IV + SR/TE parts
(714) into `train_v67_additions.jsonl` (**658**) and
`dev_v67_additions.jsonl` (**56**) and wrote
`manifest_v67_addendum.json`. By family: train = IV 510,
SR 74, TE 74; dev = IV 30, SR 13, TE 13.

Strict coverage (v3_coverage.py accounting, file set = v66
set + v67 train/dev additions): **75,073 raw / 39,737
normalized** (of 154,052 / 68,248 eligible; 75,073 raw =
97.4% of the 77,026-path 50% goal) — **+1/+1 vs v66**: one
segment-routing leaf first directly evidenced by IV/SR/TE
records (depth tranches usually stay flat; the measured gain is
reported as computed).

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v67 (gated in-generator; independently verified by
verify_v67_holdout.py / verify_v67_iv.py / verify_v67_srte.py,
all 0 errors). Git freeze check: since the v66 coverage commit
f06b5d3, only the v67 plan, generator, verifiers and v67 files
were created — no v1–v66 corpus file, generator, or the scoped
library was touched (the untracked docs/CLARIFY_BENCHMARK_
SCOPE.md and outputs/ entries predate this build and are
unrelated).

Corpus totals after v67: **train 103,330 + 658 = 103,988**;
dev (incl. base) 4,537 + 56 = 4,593; holdouts 10,345 + 200
(v67) = 10,545.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified; the same absence documented in v61/v63/v65
for EIGRP, NHRP, Cisco-IOS-XE-ip and Cisco-IOS-XE-umbrella),
VRF_DEF_MUST, NO_RENDERER for PV on the new families.
MILESTONE: with v67 the segment-routing tree has IV/SR/TE depth
over all 76 yangson-arbitrable classes probed in plan §1 (77
candidates, 0 pre-excluded, 1 NO-GO excluded at plan time).
Next frontiers: RS profiles over the v67 range classes (v68),
then the other subtrees probed in v61 plan §1 (cts 32 GO,
object-group 43 GO), cross-family compositions, or new
arbitrable ground. The 20,220 interface facts at the reserved
lists stay holdout-only by design, as do the 2,300 non-interface
facts in the v5/v6 reserved hash slices. Token counts not
computed (tokenizer file absent on this VM, same as v4–v66).
