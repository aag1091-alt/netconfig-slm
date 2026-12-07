# Corpus v126 build log — DEPTH tranche 123 (IV + SR/TE, /native/interface/FiftyGigabitEthernet/ospfv3 only)

Plan: `yang-learn/CORPUS_V126_PLAN.md` (commit 206adbec, committed
BEFORE any v126 generation). Built 2026-12-07 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v124/v125 completed the FiftyGigabitEthernet
interface-native subtrees; this tranche takes the first protocol
subtree v124 deferred (ospfv3, the v95/v106/v116 order), mirroring
v116's ospfv3-under-FortyGigabitEthernet tranche with the list
type changed. RS over these classes is deferred to v127.

Generator: `gen_corpus_v126.py` (adapted from gen_corpus_v116.py;
disclosed adaptations: FortyGigabitEthernet → FiftyGigabitEthernet
in all paths, scope ospfv3 subtree unchanged, assertions
103 classes / 67 SR/TE-eligible (derivation confirmed
pre-generation 2026-12-07: exactly 103 classes, 99 range /
4 enumeration, 0 PRE_EXCLUDED — identical to the v116
FortyGigabitEthernet set), holdout IP 10.126.0.1 new for v126,
part names iv_50ospf/srte_50ospf, NO_GO set replaced with the
v124 generator's 62-class FiftyGigabitEthernet set, finalize
base-file set extended with the v116–v125 additions, v126
ids/groups/origins, probe references v114 → v124 with the
FiftyGig probe numbers (367 candidates, 305 GO / 62 NO-GO /
1 PRE_EXCLUDED), deferred protocol-subtree count 191 → 192).

Baseline (counted on disk 2026-12-07, manifest accounting):
train 132,694 / dev 6,788 / holdouts 19,193; coverage 75,134 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v126 (generated FIRST)

Generator: `gen_corpus_v126.py holdout`. Reservations: interface
name 1/0/24 + holdout IP 10.126.0.1 only.

- generated **340**: IV 206 + SR 67 + TE 67
- yangson drops **8** (SR/TE only: 4 scenario pairs whose
  before/after states yangson rejected — the multi-area-id-cost
  leaf-omitted-state class of disagreement documented since v95;
  dropped, never relabeled); prompt-overlap drops **0**
- final **332**: IV 206 / SR 63 / TE 63, split held_out_v126
- independent verification `verify_v126_holdout.py`: **332
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v126.py`, `verify_v126_holdout.py`,
`verify_v126_iv.py`, `verify_v126_srte.py` and
`verify_v126_common.py` were written after the plan commit
206adbec and are committed with this batch (same as v20–v125
practice); no v126 generation preceded the plan commit.

## Batch 2 — IV (`iv_50ospf`)

Generator: `gen_corpus_v126.py iv_50ospf`. All 103 classes.

- generated **903**; yangson drops **0**; prompt dedupes **0**
- final **903**: splits train 876 / dev 27; verdicts invalid
  404 / valid 499
- independent verification `verify_v126_iv.py`: **903 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE (`srte_50ospf`)

Generator: `gen_corpus_v126.py srte_50ospf`. The 67 eligible
classes only.

- generated **536**; yangson drops **32** (after 24 / before 8 —
  the multi-area-id-cost classes whose leaf-omitted SR/TE states
  yangson rejects, the v95-documented B1-adjacent behaviour;
  dropped, never relabeled); prompt dedupes **0**
- final **504**: SR 252 / TE 252; splits train 478 / dev 26
- independent verification `verify_v126_srte.py`: **504
  checked, 0 errors** (first run clean); holdout re-verified
  after the train parts landed: **332 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: 40 (holdout SR/TE 8, train SR/TE 32; IV 0)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v127 (the v124→v125 pattern); PM breadth exhausted at v21;
  PV NO_RENDERER

## Finalize (2026-12-07)

`gen_corpus_v126.py finalize` assembled the IV + SR/TE parts
(1,407) into `train_v126_additions.jsonl` (**1,354**) and
`dev_v126_additions.jsonl` (**53**) and wrote
`manifest_v126_addendum.json`. By family: train = IV 876,
SR 239, TE 239; dev = IV 27, SR 13, TE 13.

Strict coverage (v3_coverage.py accounting, file set = v125 set
+ v126 train/dev additions): **75,134 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,134 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v125**, the usual depth
pattern: every ospfv3-under-FiftyGig leaf in scope was already
direct-evidenced by the v5–v21 interface PM breadth, so this
tranche adds IV/SR/TE depth, not new paths.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v126 (gated in-generator; independently verified by
verify_v126_holdout.py / verify_v126_iv.py /
verify_v126_srte.py, all 0 errors). Git freeze check: the v126
commits (plan 206adbec, batches 6df74661 / b0e63ce2 / 09b032b0
and this finalize) touch only v126 files — no v1–v125 corpus
file, generator, or the scoped library was modified.

Corpus totals after v126: **train 132,694 + 1,354 = 134,048**;
dev 6,788 + 53 = 6,841; holdouts 19,193 + 332 = 19,525.

MILESTONE: with v126 the ospfv3-under-FiftyGigabitEthernet subtree
has full IV/SR/TE depth (103 classes, mirroring v116's
ospfv3-under-FortyGigabitEthernet). Next frontiers: RS profiles
over these classes (v127), the remaining deferred
protocol-under-FiftyGig subtrees (isis, then ip/ipv6), the other
interface list types, cross-family compositions tranche 2+, or
the held B1 library extension. Blockers unchanged (B1,
VRF_DEF_MUST, NO_RENDERER); reserved pools stay holdout-only;
training held, $0 spend.
