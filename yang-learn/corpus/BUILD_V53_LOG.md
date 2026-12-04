# Corpus v53 build log — DEPTH tranche 51 (IV + SR/TE, LISP unprobed ground)

Plan: `yang-learn/CORPUS_V53_PLAN.md` (commit db06a19, committed
BEFORE any v53 generation). IV + SR/TE depth over the 181
unprobed LISP candidates disclosed in CORPUS_V45_PLAN.md §1
(deeper list-nested and route-import subtrees under
`/native/router/lisp`). Method: pyang facts only, yangson
verdicts only, generic chain-driven builder (v49 pattern),
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training.

Baseline: train 87,571 / dev 3,967 / holdouts 5,881; coverage
75,013 raw / 39,677 normalized (97.4% of the 77,026 goal).

Pre-generation probe (plan §1): 700 yangson instances over the
181 candidates (both boundary bads or the enumeration bad +
two valids per class, chain-driven states) — ALL 181 GO,
0 NO-GO; every bad rejected at the target leaf node. SR/TE
eligibility (v49 §3 filter): 77 plain classes; 104 IV-only
(33 key-target + 71 choice/case in chain).

## Batch 1 — Holdout-v53 (2026-12-03)

Generator: `gen_corpus_v53.py holdout`. IV + SR/TE from
reserved material only (plan §2): NEW holdout context name
S-RES53, address 10.97.0.2, instance-id 5300, per-class
holdout value pools disjoint from the train pools.

- total **516**: instance_validity 362, state_reconstruction
  77, typed_edit 77
- yangson drops: 0 (IV 0, SR/TE 0); prompt-overlap dedupes:
  0 — zero-overlap gate inside the generator (against all
  v1–v52 train/dev files, parts_v3–parts_v52, holdout-v3–v52,
  held_out_v3, bench v1) passed before writing
- independent verification: `verify_v53_holdout.py` (fresh
  code: split field, train-marker exclusion, zero overlap vs
  all other files, yangson re-validation of every on-disk
  instance / before / after file, independent apply-check):
  **516 checked, 0 errors**. One verifier fix during bring-up:
  the common applier copied from v45 could not walk list
  ancestors (v45 SR/TE had none); it was re-implemented with
  keys-based list selection (the v26/v52 verifier precedent)
  in `verify_v53_common.py` — data untouched, first version
  reported 96 apply-check errors, all from that applier limit.

Note: `gen_corpus_v53.py`, `verify_v53_holdout.py`,
`verify_v53_iv.py`, `verify_v53_srte.py` and
`verify_v53_common.py` were written after the plan commit
db06a19 and are committed with this batch (same as v20–v52);
no v53 generation preceded the plan commit.

## Batch 2 — IV LISP unprobed ground (2026-12-03)

Generator: `gen_corpus_v53.py iv_lisp_unprobed`. All 181 §1
classes, two rounds over the train domains (round A: boundary
bads + first valids plain; round B: bads with a top-level
domain-id companion + remaining valids, the v45 pattern).

- generated **1,525** records; yangson drops **0**; prompt
  dedupes **1** (one prompt collided with an earlier file /
  internal duplicate — dropped, not relabeled)
- final **1,524**: instance_validity 1,524 (invalid 676 /
  valid 848); splits train 1,493 / dev 31
- independent verification `verify_v53_iv.py` (fresh code:
  zero overlap vs prior files and holdout-v53, holdout-marker
  exclusion, yangson re-validation with expected node):
  **1,524 checked, 0 errors** (first run clean)

## Batch 3 — SR/TE LISP unprobed ground (2026-12-03)

Generator: `gen_corpus_v53.py srte_lisp_unprobed`. Paired
state_reconstruction / typed_edit scenarios over the 77 §1
plain classes: op rotation set/add/unset by class index
(26/26/25) × 4 variants over the train value pools and
variant key-dummy contexts (308 scenarios).

- generated **616** records; yangson drops **0**; prompt
  dedupes **6** (repeated pool values across variants on
  narrow-pool classes — dropped, not relabeled)
- final **610**: state_reconstruction 305, typed_edit 305;
  splits train 584 / dev 26
- independent verification `verify_v53_srte.py` (fresh code:
  zero overlap vs prior files, holdout-v53 and the IV part,
  holdout-marker exclusion, yangson validity of every
  before/after file, independent apply-check): **610
  checked, 0 errors** (first run clean)

## Drops summary (whole build)

- prompt-collision dedupes: 7 (holdout 0, IV 1, SR/TE 6)
- yangson drops: 0 across all batches (holdout IV/SR/TE 0,
  IV 0, SR/TE 0) — every probed class arbitrated as intended
  at generation time as well; apply-checks passed on every
  SR/TE record
- NO-GO at plan time: none — all 181 probed candidates were
  GO (plan §1); the 104 key-target / choice-case classes stay
  IV-only by the v49 §3 filter, disclosed in the plan, never
  padded into SR/TE
- relabels: 0; padding: none
- PM / PV / RS: not generated in this tranche — IV/SR/TE
  depth only per plan (PV NO_RENDERER; RS deferred to v54)

## Finalize (2026-12-03)

`gen_corpus_v53.py finalize` assembled the IV part (1,524)
and the SR/TE part (610) into `train_v53_additions.jsonl`
(**2,077**) and `dev_v53_additions.jsonl` (**57**) and wrote
`manifest_v53_addendum.json`. By family: train = IV 1,493 +
SR 292 + TE 292; dev = IV 31 + SR 13 + TE 13.

Strict coverage (v3_coverage.py accounting, file set = v52
set + v53 train/dev additions): **75,034 raw / 39,698
normalized** (of 154,052 / 68,248 eligible; 75,034 raw =
97.4% of the 77,026-path 50% goal) — **+21 / +21** vs v52:
21 leaves first directly evidenced by the v53 IV/SR/TE
records (deep route-import / instance-list leaves the PM
breadth had evidenced only at coarser granularity); the rest
of the tranche's gain is depth, not breadth.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v53 (gated in-generator; independently verified by
verify_v53_iv.py / verify_v53_srte.py). Git freeze check:
since the v52 coverage commit 0a0c64b, only v53 files were
created — no v1–v52 corpus file, generator, or the scoped
library was touched (the untracked
docs/CLARIFY_BENCHMARK_SCOPE.md and outputs/ entries predate
this build and are unrelated).

Corpus totals after v53: **train 87,571 + 2,077 = 89,648**;
dev (incl. base) 3,967 + 57 = 4,024; holdouts 5,881 + 516
(v53) = 6,397.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified), VRF_DEF_MUST, NO_RENDERER for PV on the
new families. With v53 the LISP tree's probed arbitrable
ground is fully covered on IV/SR/TE (v24 + v45 + v53); the
remaining LISP facts are must/when/union/pattern classes
outside the IV filter. Next frontiers: RS profiles over the
v53 range classes (v54), cross-family compositions, or new
arbitrable ground. The 20,220 interface facts at the
reserved lists stay holdout-only by design, as do the 2,300
non-interface facts in the v5/v6 reserved hash slices.
Token counts not computed (tokenizer file absent on this VM,
same as v4–v52).
