# Corpus v61 build log — DEPTH tranche 59 (IV + SR/TE, parameter-map tree)

Plan: `yang-learn/CORPUS_V61_PLAN.md` (commit 2771db6, committed
BEFORE any v61 generation). IV + SR/TE only for
`/native/parameter-map` (Cisco-IOS-XE-policy parameter maps);
RS deferred to v62 (the v59→v60 pattern). Method: pyang facts
only, yangson verdicts only, fresh reserved holdout first with
zero overlap, independent verification per batch, plan committed
before generating, direct-to-main commits, no Co-Authored-By
trailer, $0 spend, no training.

Baseline: train 98,860 / dev 4,290 / holdouts 8,947; coverage
75,056 raw / 39,720 normalized (97.4% of the 77,026 goal).

Probe (plan §1, pre-generation, 2026-12-04): 1,894 yangson
instances over 513 candidates in six subtrees — parameter-map
101 candidates → 88 GO / 13 NO-GO; the other five subtrees
(l2vpn 120/136 GO, mpls 106/114, segment-routing 76/77, cts
32/42, object-group 43/43) were probed in the same session and
left unbuilt as named future frontiers.

## Batch 1 — Holdout-v61 (2026-12-04)

Generator: `gen_corpus_v61.py holdout`. IV + SR/TE from the
plan §2 reservations only (name HOLD61MAP, pid 6100, ip
10.98.0.1, disjoint holdout value pools).

- total **328**: instance_validity 176, state_reconstruction 76,
  typed_edit 76
- yangson drops: IV 0, SR/TE 0 — every probed-GO class arbitrated
  as intended in generation as in the probe
- prompt-overlap dedupes: **0** — zero-overlap gate inside the
  generator (against all v1–v60 train/dev files, parts_v3–v60,
  holdout-v3–v60, held_out_v3, bench v1) passed before writing
- independent verification: `verify_v61_holdout.py` (fresh code:
  split field, reservation — HOLD61MAP name on every
  list-bearing record, the 35 no-list-ancestor classes waived per
  plan §2, zero overlap vs all other files, yangson
  re-validation of every instance file, independent apply-check
  for SR/TE): **328 checked, 0 errors** (the first invocation was
  killed by a service restart before printing; the re-run was
  clean — data untouched)

Note: `gen_corpus_v61.py`, `verify_v61_holdout.py`,
`verify_v61_iv.py`, `verify_v61_srte.py` and
`verify_v61_common.py` were written after the plan commit
2771db6 and are committed with this batch (same as v20–v60
practice); no v61 generation preceded the plan commit.

## Batch 2 — IV parameter-map (2026-12-04)

Generator: `gen_corpus_v61.py iv_pmap_rest`. All 88 §1 classes,
matched train-context cases per class.

- generated **770** records; yangson drops **0**
- prompt dedupes **70** — all within-batch: the 35
  no-list-ancestor classes carry no context dummy, so their two
  boundary-bad cases are identical under both train contexts
  (35 classes × 2 bads = 70, dropped by the dedupe gate exactly
  as designed; no collision with holdout-v61 or any prior file —
  the independent verifier's zero-overlap check below covers the
  kept records)
- final **700**: instance_validity 700 (invalid 272 / valid 428);
  splits train 668 / dev 32
- independent verification `verify_v61_iv.py` (fresh code: zero
  overlap vs prior files and holdout-v61, no holdout marker,
  yangson re-validation of every instance file against the
  intended verdict + expected node): **700 checked, 0 errors**
  (first run clean)

## Batch 3 — SR/TE parameter-map (2026-12-04)

Generator: `gen_corpus_v61.py srte_pmap_rest`. Paired
state_reconstruction / typed_edit over the 76 eligible §1
classes, op rotation set/add/unset by class index, 4 variants
each.

- generated **608** records; yangson drops **0** (all before and
  after states accepted; apply-check passed in-generator)
- prompt dedupes **4** (cross-variant collisions — no-list
  classes share states across contexts, the v59 pattern)
- final **604**: state_reconstruction 302 / typed_edit 302;
  splits train 578 / dev 26
- independent verification `verify_v61_srte.py` (fresh code:
  zero overlap vs prior files, holdout-v61 and the IV part, no
  holdout marker, yangson re-validation of every before/after
  file, independent apply-check): **604 checked, 0 errors**
  (first run clean)

## Drops summary (whole build)

- yangson drops: 0 across all batches (holdout 0, IV 0, SR/TE 0)
- prompt-collision dedupes: holdout 0, IV 70 (within-batch
  no-list duplicates, batch 2 note), SR/TE 4
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v62 (plan §5); PM breadth exhausted at v21, PV NO_RENDERER

## Finalize (2026-12-04)

`gen_corpus_v61.py finalize` assembled the IV + SR/TE parts
(1,304) into `train_v61_additions.jsonl` (**1,246**) and
`dev_v61_additions.jsonl` (**58**) and wrote
`manifest_v61_addendum.json`. By family: train = IV 668,
SR 289, TE 289; dev = IV 32, SR 13, TE 13.

Strict coverage (v3_coverage.py accounting, file set = v60
set + v61 train/dev additions): **75,060 raw / 39,724
normalized** (of 154,052 / 68,248 eligible; 75,060 raw =
97.4% of the 77,026-path 50% goal) — **+4/+4 vs v60**: four
parameter-map leaves first directly evidenced by IV/SR/TE
records (depth tranches usually stay flat; the measured gain
is reported as computed).

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v61 (gated in-generator; independently verified by
verify_v61_holdout.py / verify_v61_iv.py / verify_v61_srte.py,
all 0 errors). Git freeze check: since the v60 coverage commit
bd1a1a7, only the v61 plan, generator, verifiers and v61 files
were created — no v1–v60 corpus file, generator, or the scoped
library was touched (the untracked docs/CLARIFY_BENCHMARK_
SCOPE.md and outputs/ entries predate this build and are
unrelated).

Corpus totals after v61: **train 98,860 + 1,246 = 100,106**
(crosses 100k train records); dev (incl. base) 4,290 + 58 =
4,348; holdouts 8,947 + 328 (v61) = 9,275.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified; the same absence documented in v55 for
EIGRP, NHRP and Cisco-IOS-XE-ip, and in the v61 probe for
Cisco-IOS-XE-umbrella), VRF_DEF_MUST, NO_RENDERER for PV on
the new families. MILESTONE: with v61 the parameter-map tree
has IV/SR/TE depth over all 88 yangson-arbitrable classes
probed in plan §1 (101 candidates, 13 NO-GO excluded at plan
time). Next frontiers: RS profiles over the v61 range classes
(v62), then the other subtrees probed in plan §1 (l2vpn 120
GO, mpls 106 GO, segment-routing 76 GO, cts 32 GO,
object-group 43 GO), cross-family compositions, or new
arbitrable ground. The 20,220 interface facts at the reserved
lists stay holdout-only by design, as do the 2,300
non-interface facts in the v5/v6 reserved hash slices.
Token counts not computed (tokenizer file absent on this VM,
same as v4–v60).
