# Corpus v63 build log — DEPTH tranche 61 (IV + SR/TE, l2vpn tree)

Plan: `yang-learn/CORPUS_V63_PLAN.md` (commit f7cc438, committed
BEFORE any v63 generation). IV + SR/TE only for
`/native/l2vpn` (Cisco-IOS-XE-l2vpn: EVPN / VFI / xconnect /
pseudowire / SD-WAN); RS deferred to v64 (the v61→v62 pattern).
Method: pyang facts only, yangson verdicts only, fresh reserved
holdout first with zero overlap, independent verification per
batch, plan committed before generating, direct-to-main
commits, no Co-Authored-By trailer, $0 spend, no training.

Baseline: train 100,441 / dev 4,373 / holdouts 9,395; coverage
75,060 raw / 39,724 normalized (97.4% of the 77,026 goal).

Probe (plan §1, pre-generation, 2026-12-04): 137 candidates
under the §1 filter; 1 pre-excluded (multi-interval range,
identifier-type); 136 probed with 477 yangson instances —
120 GO / 16 NO-GO (all 16 kept 0 probe cases: the 12-class
SD-WAN subtree + 4 EVPN VPWS service-instance-id classes).
Counts reproduce the v61 plan §1 l2vpn probe exactly.

## Batch 1 — Holdout-v63 (2026-12-04)

Generator: `gen_corpus_v63.py holdout`. IV + SR/TE from the
plan §2 reservations only (name HOLD63VPN, pid 6300, ip
10.99.0.1, disjoint holdout value pools).

- total **352**: instance_validity 240, state_reconstruction 56,
  typed_edit 56
- yangson drops: IV 0, SR/TE 0 — every probed-GO class arbitrated
  as intended in generation as in the probe
- prompt-overlap dedupes: **0** — zero-overlap gate inside the
  generator (against all v1–v62 train/dev files, parts_v3–v62,
  holdout-v3–v62, held_out_v3, bench v1) passed before writing
- independent verification: `verify_v63_holdout.py` (fresh code:
  split field, reservation — a holdout token (HOLD63VPN name /
  10.99.0.1 ip / 6300 pid) on every context-variant record, the
  62 context-invariant classes waived per plan §2, zero overlap
  vs all other files, yangson re-validation of every instance
  file, independent apply-check for SR/TE): **352 checked,
  0 errors** (first run clean)

Note: `gen_corpus_v63.py`, `verify_v63_holdout.py`,
`verify_v63_iv.py`, `verify_v63_srte.py` and
`verify_v63_common.py` were written after the plan commit
f7cc438 and are committed with this batch (same as v20–v62
practice); no v63 generation preceded the plan commit.

## Batch 2 — IV l2vpn (2026-12-04)

Generator: `gen_corpus_v63.py iv_l2vpn`. All 120 §1 classes,
matched train-context cases per class.

- generated **804** records; yangson drops **0**
- prompt dedupes **124** — all within-batch: the 62
  context-invariant classes (plan §2) carry no distinguishing
  context dummy, so their two boundary-bad cases are identical
  under both train contexts (62 classes × 2 bads = 124, dropped
  by the dedupe gate exactly as designed; no collision with
  holdout-v63 or any prior file — the independent verifier's
  zero-overlap check below covers the kept records)
- final **680**: instance_validity 680 (invalid 276 / valid 404);
  splits train 646 / dev 34
- independent verification `verify_v63_iv.py` (fresh code: zero
  overlap vs prior files and holdout-v63, no holdout marker,
  yangson re-validation of every instance file against the
  intended verdict + expected node): **680 checked, 0 errors**
  (first run clean)

## Batch 3 — SR/TE l2vpn (2026-12-04)

Generator: `gen_corpus_v63.py srte_l2vpn`. Paired
state_reconstruction / typed_edit over the 56 eligible §1
classes, op rotation set/add/unset by class index, 4 variants
each.

- generated **448** records; yangson drops **0** (all before and
  after states accepted; apply-check passed in-generator)
- prompt dedupes **60** (cross-variant collisions —
  context-invariant classes share states across contexts, the
  v61 pattern)
- final **388**: state_reconstruction 194 / typed_edit 194;
  splits train 362 / dev 26
- independent verification `verify_v63_srte.py` (fresh code:
  zero overlap vs prior files, holdout-v63 and the IV part, no
  holdout marker, yangson re-validation of every before/after
  file, independent apply-check): **388 checked, 0 errors**
  (first run clean)

## Drops summary (whole build)

- yangson drops: 0 across all batches (holdout 0, IV 0, SR/TE 0)
- prompt-collision dedupes: holdout 0, IV 124 (within-batch
  context-invariant duplicates, batch 2 note), SR/TE 60
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v64 (plan §5); PM breadth exhausted at v21, PV NO_RENDERER

## Finalize (2026-12-04)

`gen_corpus_v63.py finalize` assembled the IV + SR/TE parts
(1,068) into `train_v63_additions.jsonl` (**1,008**) and
`dev_v63_additions.jsonl` (**60**) and wrote
`manifest_v63_addendum.json`. By family: train = IV 646,
SR 181, TE 181; dev = IV 34, SR 13, TE 13.

Strict coverage (v3_coverage.py accounting, file set = v62
set + v63 train/dev additions): **75,067 raw / 39,731
normalized** (of 154,052 / 68,248 eligible; 75,067 raw =
97.4% of the 77,026-path 50% goal) — **+7/+7 vs v62**: seven
l2vpn leaves first directly evidenced by IV/SR/TE records
(depth tranches usually stay flat; the measured gain is
reported as computed).

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v63 (gated in-generator; independently verified by
verify_v63_holdout.py / verify_v63_iv.py / verify_v63_srte.py,
all 0 errors). Git freeze check: since the v62 coverage commit
3bc732c, only the v63 plan, generator, verifiers and v63 files
were created — no v1–v62 corpus file, generator, or the scoped
library was touched (the untracked docs/CLARIFY_BENCHMARK_
SCOPE.md and outputs/ entries predate this build and are
unrelated).

Corpus totals after v63: **train 100,441 + 1,008 = 101,449**;
dev (incl. base) 4,373 + 60 = 4,433; holdouts 9,395 + 352
(v63) = 9,747.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified; the same absence documented in v55/v61
for EIGRP, NHRP, Cisco-IOS-XE-ip and Cisco-IOS-XE-umbrella),
VRF_DEF_MUST, NO_RENDERER for PV on the new families.
MILESTONE: with v63 the l2vpn tree has IV/SR/TE depth over
all 120 yangson-arbitrable classes probed in plan §1 (137
candidates, 1 pre-excluded, 16 NO-GO excluded at plan time).
Next frontiers: RS profiles over the v63 range classes
(v64), then the other subtrees probed in v61 plan §1 (mpls
106 GO, segment-routing 76 GO, cts 32 GO, object-group 43
GO), cross-family compositions, or new arbitrable ground.
The 20,220 interface facts at the reserved lists stay
holdout-only by design, as do the 2,300 non-interface facts
in the v5/v6 reserved hash slices. Token counts not computed
(tokenizer file absent on this VM, same as v4–v62).
