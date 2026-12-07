# Corpus v116 build log — DEPTH tranche 113 (IV + SR/TE, /native/interface/FortyGigabitEthernet/ospfv3 only)

Plan: `yang-learn/CORPUS_V116_PLAN.md` (commit 2bfee4eb, committed
BEFORE any v116 generation). Built 2026-12-06 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v114/v115 completed the FortyGigabitEthernet
interface-native subtrees; this tranche takes the first protocol
subtree v114 deferred (ospfv3, the v106 order), mirroring v106's
ospfv3-under-TenGigabitEthernet tranche with the list type changed.
RS over these classes is deferred to v117.

Generator: `gen_corpus_v116.py` (adapted from gen_corpus_v106.py;
disclosed adaptations: TenGigabitEthernet → FortyGigabitEthernet
in all paths, scope ospfv3 subtree unchanged, assertions
103 classes / 67 SR/TE-eligible (derivation confirmed
pre-generation 2026-12-06: exactly 103 classes, 99 range /
4 enumeration, 0 PRE_EXCLUDED — identical to the v106
TenGigabitEthernet set), holdout IP 10.116.0.1 new for v116, part
names iv_fospf/srte_fospf, finalize base-file set extended with
the v106–v115 additions, v116 ids/groups/origins, probe references
v104 → v114 with the FortyGig probe numbers).

Baseline (counted on disk 2026-12-06, manifest accounting):
train 127,192 / dev 6,399 / holdouts 17,585; coverage 75,125 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v116 (generated FIRST)

Generator: `gen_corpus_v116.py holdout`. Reservations: interface
name 1/0/24 + holdout IP 10.116.0.1 only.

- generated **340**: IV 206 + SR 67 + TE 67
- yangson drops **8** (SR/TE only: 4 scenario pairs whose
  before/after states yangson rejected — the multi-area-id-cost
  leaf-omitted-state class of disagreement documented since v95;
  dropped, never relabeled); prompt-overlap drops **0**
- final **332**: IV 206 / SR 63 / TE 63, split held_out_v116
- independent verification `verify_v116_holdout.py`: **332
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v116.py`, `verify_v116_holdout.py`,
`verify_v116_iv.py`, `verify_v116_srte.py` and
`verify_v116_common.py` were written after the plan commit
2bfee4eb and are committed with this batch (same as v20–v115
practice); no v116 generation preceded the plan commit.

## Batch 2 — IV (`iv_fospf`)

Generator: `gen_corpus_v116.py iv_fospf`. All 103 classes.

- generated **903**; yangson drops **0**; prompt dedupes **0**
- final **903**: splits train 876 / dev 27; verdicts invalid
  404 / valid 499
- independent verification `verify_v116_iv.py`: **903 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE (`srte_fospf`)

Generator: `gen_corpus_v116.py srte_fospf`. The 67 eligible
classes only.

- generated **536**; yangson drops **32** (after 24 / before 8 —
  the multi-area-id-cost classes whose leaf-omitted SR/TE states
  yangson rejects, the v95-documented B1-adjacent behaviour;
  dropped, never relabeled); prompt dedupes **0**
- final **504**: SR 252 / TE 252; splits train 478 / dev 26
- independent verification `verify_v116_srte.py`: **504
  checked, 0 errors** (first run clean); holdout re-verified
  after the train parts landed: **332 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: 40 (holdout SR/TE 8, train SR/TE 32; IV 0)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v117 (the v114→v115 pattern); PM breadth exhausted at v21;
  PV NO_RENDERER
