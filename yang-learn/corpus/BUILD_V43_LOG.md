# Corpus v43 build log — DEPTH tranche 41 (IV + SR/TE, IS-IS rest-of-tree)

Plan: `yang-learn/CORPUS_V43_PLAN.md` (commit 965144a, committed
BEFORE any v43 generation). Baseline: corpus total **84,235
train**, dev (incl. base) 3,720, holdouts total 4,600. Coverage
after v42 (strict): **74,973 raw / 39,637 normalized** (97.3% of
the 77,026 goal). Method: pyang facts only, yangson verdicts
only, fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training.

Probes (plan §1, pre-generation, 2026-12-03): 56 yangson
instances over 28 candidate classes — 23 GO (22 range classes
incl. the set-sa-bit and distribute companion-bearing specials,
+ the area-password/encrypt enumeration), NO-GO list forms
(`metric/metrics`, `redistribute/eigrp`, `redistribute/ospf`,
`authentication/mode` — RawTypeError "expected array" for both
bad and good object forms) excluded at plan time, never
generated.

## Batch 1 — Holdout-v43 (2026-12-03)

Generator: `gen_corpus_v43.py holdout`. IV + SR/TE from
reserved material only (plan §2): NEW holdout NETs
49.0098.1000.0000.9801.00 / .9802.00 and per-class value pools
disjoint from the train pools.

- total **100**: instance_validity 68, state_reconstruction 16,
  typed_edit 16
- yangson drops: 0 (IV 0, SR/TE 0); prompt-overlap dedupes: 0 —
  zero-overlap gate inside the generator (against all v1–v42
  train/dev files, parts_v3–parts_v42, holdout-v3–v42,
  held_out_v3, bench v1) passed before writing
- independent verification: `verify_v43_holdout.py` (fresh code:
  split field, train-NET exclusion, zero overlap vs all other
  files, yangson re-validation of every instance / before /
  after file, independent apply-check): **100 checked,
  0 errors** (first run clean)

## Batch 2 — IV IS-IS rest-of-tree (2026-12-03)

Generator: `gen_corpus_v43.py iv_isis_rest`. The 22 §1 range
classes (two rounds: boundary bads/valids plain, then bads with
a NET companion + mid valids) + the area-password/encrypt
enumeration class.

- generated **180** records; yangson drops **0**; prompt
  dedupes **0**
- final **180**: instance_validity 180 (invalid 90 / valid 90);
  splits train 164 / dev 16
- independent verification `verify_v43_iv.py` (fresh code:
  zero overlap vs prior files and holdout-v43, holdout-NET
  exclusion, yangson re-validation with expected node):
  **180 checked, 0 errors** (first run clean)

## Batch 3 — SR/TE IS-IS rest-of-tree (2026-12-03)

Generator: `gen_corpus_v43.py srte_isis_rest`. Paired
state_reconstruction / typed_edit scenarios over the §1 range
classes: 12 set classes × 4 variants, 6 add classes × 4
variants, 4 unset classes × 4 variants (88 scenarios).

- generated **176** records; yangson drops **0**; prompt
  dedupes **0**
- final **176**: state_reconstruction 88 / typed_edit 88;
  splits train 166 / dev 10
- independent verification `verify_v43_srte.py` (fresh code:
  zero overlap vs prior files, holdout-v43 and the IV part,
  holdout-NET exclusion, yangson validity of every before/after
  file, independent apply-check): **176 checked, 0 errors**
  (first run clean)

## Drops summary (whole build)

- prompt-collision dedupes: 0 (holdout 0, IV 0, SR/TE 0)
- yangson drops: 0 across all batches
- ambiguous-schema exclusions: none new; the §1 list forms
  were excluded at plan time (probed NO-GO), never generated
- relabels: 0; padding: none
- PM / PV / RS: not generated in this tranche — IV/SR/TE depth
  only per plan (PV NO_RENDERER; RS deferred to v44)

## Finalize (2026-12-03)

`gen_corpus_v43.py finalize` assembled the IV part (180) and
the SR/TE part (176) into `train_v43_additions.jsonl` (**330**)
and `dev_v43_additions.jsonl` (**26**) and wrote
`manifest_v43_addendum.json`. By family: train = IV 164 +
SR 83 + TE 83; dev = IV 16 + SR 5 + TE 5.

Strict coverage (v3_coverage.py accounting, file set = v42
set + v43 train/dev additions): **74,976 raw / 39,640
normalized** (of 154,052 / 68,248 eligible; 74,976 raw =
97.3% of the 77,026-path 50% goal) — **+3 / +3** vs v42, the
v24/v28/v30 pattern: a handful of leaves first evidenced by
IV/SR/TE records; the tranche's gain is depth, not breadth.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v43 (gated in-generator; independently verified by
verify_v43_iv.py / verify_v43_srte.py). Git freeze check:
since the v42 coverage commit 832f1e3, only v43 files were
created — no v1–v42 corpus file, generator, or the scoped
library was touched (the untracked docs/CLARIFY_BENCHMARK_SCOPE.md
and outputs/ entries predate this build and are unrelated).

Corpus totals after v43: **train 84,235 + 330 = 84,565**;
dev (incl. base) 3,720 + 26 = 3,746; holdouts 4,600 + 100
(v43) = 4,700.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified), VRF_DEF_MUST, NO_RENDERER for PV on
the new families. With v43 the IS-IS rest-of-tree has
IV/SR/TE depth on the §1 probe map. Next frontiers: RS
profiles over the IS-IS rest-of-tree (v44), second passes for
LISP / policy, cross-family compositions, or new arbitrable
ground. The 20,220 interface facts at the reserved lists stay
holdout-only by design, as do the 2,300 non-interface facts in
the v5/v6 reserved hash slices. Token counts not computed
(tokenizer file absent on this VM, same as v4–v42).

Note: `gen_corpus_v43.py`, `verify_v43_holdout.py`,
`verify_v43_iv.py`, `verify_v43_srte.py` and
`verify_v43_common.py` were written after the plan commit
965144a and are committed with this batch (same as v20–v42); no
v43 generation preceded the plan commit. Two generator fixes
during bring-up, both before any record was written: the source
lookup now resolves transparent paths through the v41
transparent→full index (the set-sa-bit path is not a direct fact
key), and the holdout SET table shape was corrected.
