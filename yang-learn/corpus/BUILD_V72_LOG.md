# Corpus v72 build log — DEPTH tranche 70 (IV + SR/TE, monitor tree)

Plan: `yang-learn/CORPUS_V72_PLAN.md` (commit 891d2001, committed
BEFORE any v72 generation). IV + SR/TE for the monitor tree: the
fresh probe (plan §1) inventoried the never-probed `/native`
subtrees against the scoped library — most are defined by modules
absent from the library (the B1 situation) — and arbitrated the
three fully in-library subtrees: monitor 81 candidates, 78 GO /
3 NO-GO (the isis stacktrace member form); radius 21 GO / 1 NO-GO
and tacacs 11 GO / 0 NO-GO are inventoried in the plan for later
tranches. Of the 78 monitor GO classes, 71 are SR/TE-eligible and
7 are key-target (IV-only). Method: pyang facts only, yangson
verdicts only, fresh reserved holdout first with zero overlap,
independent verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training.

Baseline: train 105,406 / dev 4,727 / holdouts 10,987; coverage
75,079 raw / 39,743 normalized (97.4% of the 77,026 goal).

## Batch 1 — Holdout-v72 (2026-12-04)

Generator: `gen_corpus_v72.py holdout`. IV + SR/TE from the plan
§2 reservations only (name HOLD72MN, pid 7200, ip 10.98.0.1;
disjoint holdout value pools per class).

- total **298**: instance_validity 156, state_reconstruction 71,
  typed_edit 71
- yangson drops: **0** (IV 0, SR/TE 0)
- prompt-overlap dedupes: **0** — zero-overlap gate inside the
  generator (against all v1–v71 train/dev files, parts_v3–v71,
  holdout-v3–v71, held_out_v3, bench v1) passed before writing
- independent verification: `verify_v72_holdout.py` (fresh code:
  split field, reservation — HOLD72MN / 10.98.0.1 / 7200 tokens on
  every non-context-invariant class, the 72 context-invariant
  classes waived per plan §2, zero overlap vs all other files,
  yangson re-validation of every instance file, SR/TE apply-check):
  **298 checked, 0 errors** (first run clean)

Note: `gen_corpus_v72.py`, `verify_v72_holdout.py`,
`verify_v72_iv.py`, `verify_v72_srte.py` and
`verify_v72_common.py` were written after the plan commit 891d2001
and are committed with this batch (same as v20–v71 practice); no
v72 generation preceded the plan commit.

## Batch 2 — IV monitor (2026-12-04)

Generator: `gen_corpus_v72.py iv_monitor`. The 78 §1 GO classes,
each with matched train-context cases (range: both boundary bads
+ valids split across two contexts; enumeration: bad + all
members).

- generated **657** records; yangson drops **0**; prompt dedupes
  **105** — all accounted for by direct state comparison: 98 are
  the second-context bad cases of the 49 classes whose chain
  states are identical under EXP72A/EXP72B (the monitor tree is
  mostly list-free, so the two train contexts coincide); 6 are
  first-member valid cases of context-invariant enumeration
  classes duplicating holdout-v72 (holdout generated first and
  wins — the v71 pattern); 1 is the `header-type` class (range
  2..3, empty reserved holdout pool, holdout falls back to the
  first train valid, state context-invariant). No padding.
- final **552**: instance_validity 552 (invalid 194 / valid 358);
  splits train 522 / dev 30
- independent verification `verify_v72_iv.py` (fresh code: zero
  overlap vs prior files and holdout-v72, no holdout marker,
  yangson re-validation of every instance file): **552 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE monitor (2026-12-04)

Generator: `gen_corpus_v72.py srte_monitor`. Paired
state_reconstruction / typed_edit over the 71 §1 eligible
classes, op rotation set/add/unset by class index, 4 variants
each (284 scenarios).

- generated **568** records; yangson drops **0** (validate4 with
  the v4 transparent-path apply-check); prompt dedupes **16** —
  all accounted for by direct scenario comparison: 3 scenarios
  duplicate an earlier variant of the same class (small valid
  pools cycle the same value pair under the repeated EXP72A
  variant context) and 5 scenarios duplicate a holdout-v72
  scenario (context-invariant classes whose reserved holdout pool
  coincides with a train value), each costing its SR+TE pair
- final **552**: state_reconstruction 276, typed_edit 276;
  splits train 526 / dev 26
- independent verification `verify_v72_srte.py` (fresh code: zero
  overlap vs prior files and holdout-v72, no holdout marker,
  yangson re-validation of every before/after file, independent
  apply-check): **552 checked, 0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: holdout 0, IV 0, SR/TE 0
- prompt-collision dedupes: holdout 0, IV 105 (98 second-context
  bad cases of context-identical classes + 6 enumeration
  first-member valids duplicating holdout-v72 + 1 header-type
  fallback case — batch 2), SR/TE 16 (3 internal variant
  duplicates + 5 holdout-scenario duplicates, SR+TE pairs —
  batch 3)
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v73 (plan §5), PM breadth exhausted at v21, PV NO_RENDERER

## Finalize (2026-12-04)

`gen_corpus_v72.py finalize` assembled the IV part (552) and the
SR/TE part (552) into `train_v72_additions.jsonl` (**1,048**) and
`dev_v72_additions.jsonl` (**56**) and wrote
`manifest_v72_addendum.json`. By family: train = IV 522, SR 263,
TE 263; dev = IV 30, SR 13, TE 13.

Strict coverage (v3_coverage.py accounting, file set = v71 set +
v72 train/dev additions): **75,081 raw / 39,745 normalized**
(of 154,052 / 68,248 eligible; 75,081 raw = 97.4% of the
77,026-path 50% goal) — **+2/+2 vs v71**: two monitor leaves
first directly evidenced by v72 records; the rest of the tranche
is depth over leaves already PM-evidenced, as planned.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v72 (gated in-generator; independently verified by
verify_v72_holdout.py / verify_v72_iv.py / verify_v72_srte.py,
all 0 errors). Git freeze check: since the v71 coverage commit
0b2358b1, only the v72 plan, generator, verifiers and v72 files
were created — no v1–v71 corpus file, generator, or the scoped
library was touched (the untracked docs/CLARIFY_BENCHMARK_SCOPE.md,
outputs/ and yang-learn/tinker-* entries predate or are unrelated
to this build).

Corpus totals after v72: **train 105,406 + 1,048 = 106,454**;
dev (incl. base) 4,727 + 56 = 4,783; holdouts 10,987 + 298
(v72) = 11,285.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified; the same absence documented in v61 for
EIGRP, NHRP, Cisco-IOS-XE-ip and Cisco-IOS-XE-umbrella, and in
the v72 plan inventory for most other never-probed subtrees),
VRF_DEF_MUST, NO_RENDERER for PV on the new families.
MILESTONE: with v72 the monitor tree has IV/SR/TE depth over all
78 yangson-arbitrable classes probed in plan §1 — the first
subtree built from the post-v71 new-ground inventory. Next
frontiers: RS profiles over the v72 range classes (v73), then
radius (21 GO) + tacacs (11 GO) depth from the same inventory,
cross-family compositions, or new arbitrable ground. The 20,220
interface facts at the reserved lists stay holdout-only by
design, as do the 2,300 non-interface facts in the v5/v6
reserved hash slices. Token counts not computed (tokenizer file
absent on this VM, same as v4–v71).
