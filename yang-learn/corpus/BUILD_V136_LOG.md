# Corpus v136 build log — DEPTH tranche 133 (IV + SR/TE, /native/interface/TwoHundredGigE/ospfv3 only)

Plan: `yang-learn/CORPUS_V136_PLAN.md` (commit 0defffc0, committed
BEFORE any v136 generation). Built 2026-12-07 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v134/v135 completed the TwoHundredGigE
interface-native subtrees; this tranche takes the first protocol
subtree v134 deferred (ospfv3, the v95/v106/v116 order), mirroring
v126's ospfv3-under-FiftyGigabitEthernet tranche with the list
type changed. RS over these classes is deferred to v137.

Generator: `gen_corpus_v136.py` (adapted from gen_corpus_v126.py;
disclosed adaptations: FiftyGigabitEthernet → TwoHundredGigE
in all paths, scope ospfv3 subtree unchanged, assertions
103 classes / 67 SR/TE-eligible (derivation confirmed
pre-generation 2026-12-07: exactly 103 classes, 99 range /
4 enumeration, 0 PRE_EXCLUDED — identical to the v126
FiftyGigabitEthernet set), holdout IP 10.136.0.1 new for v136,
part names iv_200ospf/srte_200ospf, NO_GO set replaced with the
v134 generator's 61-class TwoHundredGigE set, finalize
base-file set extended with the v126–v135 additions, v136
ids/groups/origins, probe references v124 → v134 with the
TwoHundredGig probe numbers (364 candidates, 303 GO / 61 NO-GO /
1 PRE_EXCLUDED), RS deferral corrected to v137).

Baseline (counted on disk 2026-12-07, manifest accounting):
train 138,171 / dev 7,185 / holdouts 20,797; coverage 75,134 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v136 (generated FIRST)

Generator: `gen_corpus_v136.py holdout`. Reservations: interface
name 1/0/24 + holdout IP 10.136.0.1 only.

- generated **340**: IV 206 + SR 67 + TE 67
- yangson drops **8** (SR/TE only: 4 scenario pairs whose
  before/after states yangson rejected — the multi-area-id-cost
  leaf-omitted-state class of disagreement documented since v95;
  dropped, never relabeled); prompt-overlap drops **0**
- final **332**: IV 206 / SR 63 / TE 63, split held_out_v136
- independent verification `verify_v136_holdout.py`: **332
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v136.py`, `verify_v136_holdout.py`,
`verify_v136_iv.py`, `verify_v136_srte.py` and
`verify_v136_common.py` were written after the plan commit
0defffc0 and are committed with this batch (same as v20–v135
practice); no v136 generation preceded the plan commit.

## Batch 2 — IV (`iv_200ospf`)

Generator: `gen_corpus_v136.py iv_200ospf`. All 103 classes.

- generated **903**; yangson drops **0**; prompt dedupes **0**
- final **903**: splits train 876 / dev 27; verdicts invalid
  404 / valid 499
- independent verification `verify_v136_iv.py`: **903 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE (`srte_200ospf`)

Generator: `gen_corpus_v136.py srte_200ospf`. The 67 eligible
classes only.

- generated **536**; yangson drops **32** (after 24 / before 8 —
  the multi-area-id-cost classes whose leaf-omitted SR/TE states
  yangson rejects, the v95-documented B1-adjacent behaviour;
  dropped, never relabeled); prompt dedupes **0**
- final **504**: SR 252 / TE 252; splits train 478 / dev 26
- independent verification `verify_v136_srte.py`: **504
  checked, 0 errors** (first run clean); holdout re-verified
  after the train parts landed: **332 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: 40 (holdout SR/TE 8, train SR/TE 32; IV 0)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v137 (the v134→v135 pattern); PM breadth exhausted at v21;
  PV NO_RENDERER

## Finalize (2026-12-07)

`gen_corpus_v136.py finalize` assembled the IV + SR/TE parts
(1,407) into `train_v136_additions.jsonl` (**1,354**) and
`dev_v136_additions.jsonl` (**53**) and wrote
`manifest_v136_addendum.json`. By family: train = IV 876,
SR 239, TE 239; dev = IV 27, SR 13, TE 13.

Strict coverage (v3_coverage.py accounting, file set = v135 set
+ v136 train/dev additions): **75,134 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,134 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v135**, the usual depth
pattern: every ospfv3-under-TwoHundredGigE leaf in scope was
already direct-evidenced by the v5–v21 interface PM breadth, so
this tranche adds IV/SR/TE depth, not new paths.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v136 (gated in-generator; independently verified by
verify_v136_holdout.py / verify_v136_iv.py /
verify_v136_srte.py, all 0 errors). Git freeze check: the v136
commits (plan 0defffc0, batches 697db4b5 / 6adc1303 / 66dc30c3
and this finalize) touch only v136 files — no v1–v135 corpus
file, generator, or the scoped library was modified.

Corpus totals after v136: **train 138,171 + 1,354 = 139,525**;
dev 7,185 + 53 = 7,238; holdouts 20,797 + 332 = 21,129.

MILESTONE: with v136 the ospfv3-under-TwoHundredGigE subtree
has full IV/SR/TE depth (103 classes, mirroring v126's
ospfv3-under-FiftyGigabitEthernet). Next frontiers: RS profiles
over these classes (v137), the remaining deferred
protocol-under-TwoHundredGigE subtrees (isis, then ip/ipv6), the
other interface list types, cross-family compositions tranche
2+, or the held B1 library extension. Blockers unchanged (B1,
VRF_DEF_MUST, NO_RENDERER); reserved pools stay holdout-only;
training held, $0 spend.
