# Corpus v198 build log — DEPTH tranche 195 (IV + SR/TE, Tunnel/ospfv3)

Plan: `yang-learn/CORPUS_V198_PLAN.md` (commit f0687c0bd, committed
BEFORE any v198 generation). Built 2026-12-10 under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v196 took the 40 interface-native Tunnel GO classes
(IV/SR/TE) and v197 their RS profiles; this tranche takes the
FIRST of the protocol subtrees v196 deferred — **ospfv3 under
Tunnel** (103 GO classes in the v196 probe supply), mirroring
v188's ospfv3-under-Port-channel tranche with the list type
changed. RS profiles over these classes are deferred to v199.
This tranche launches NO training, spends $0, and publishes
nothing to Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v198.py` (adapted from gen_corpus_v188.py;
disclosed adaptations in CORPUS_V198_PLAN.md §3: scope
Port-channel → Tunnel (list key uint32 1..512 → uint32
0..2147483647 in the reservation text), version v188 → v198
throughout, probe references v186 → v196, part names
iv_portchannelospf/srte_portchannelospf →
iv_tunnelospf/srte_tunnelospf, holdout IP 10.188.0.1 →
10.198.0.1, finalize base-file set extended with the v188–v197
additions, RS deferral v189 → v199, tranche 185 → 195, coverage
dir v188cov → v198cov). The class derivation was run
pre-generation as a confirmation count on 2026-12-10
(derive_v198.py + derive_out.txt in hidden_files/v198probe/):
exactly 103 classes (99 range / 4 enumeration), 67
SR/TE-eligible, 0 PRE_EXCLUDED — matching the v196 probe and the
v106/v156/v166/v180/v188 ospfv3 sets' counts.

Baseline (counted on disk 2026-12-10, manifest accounting):
train 168,847 / dev 9,616 / holdouts 29,893; coverage 75,168 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

REPAIR NOTE (2026-12-10): the hourly run that launched this
tranche reported its holdout step stalled — no output, never
finished, no v198 files. Repair inspection found NO
running/hung v198 process and the holdout output COMPLETE on
disk (332 records, IDs sequential HIV-001..206 / HSR..HTE-134,
written 12:36 PT). No code defect was found in the generator's
holdout path: the batches are yangson-bound (each batch runs
~2–5 minutes at high CPU and prints only at the end, so a
buffered-stdout run shows no output for minutes at a time —
indistinguishable from a hang to a watching harness). The
holdout file was independently verified (below) and the
tranche completed from there. Environment note: the verifiers
must run under the repo `.venv` python — `/usr/bin/python3`
has no yangson module, so `validate_instances.py` exits 1 with
ModuleNotFoundError and the common checker surfaces it as a
CalledProcessError.

## Batch 1 — holdout-v198 (generated FIRST)

Generator: `gen_corpus_v198.py holdout`. Reservations: Tunnel
name 24 only, holdout IP 10.198.0.1.

- generated **340**: IV 206 + SR 67 + TE 67
- yangson drops **8** (SR/TE only: 4 scenario pairs whose
  before/after states yangson rejected; the multi-area-id-cost
  leaf-omitted-state class of disagreement documented since
  v95, identical to the v156/v166/v180/v188 ospfv3 holdout
  drops; dropped, never relabeled); prompt-overlap drops **0**
- final **332**: IV 206 / SR 63 / TE 63, split held_out_v198
- independent verification `verify_v198_holdout.py`: **332
  checked, 0 errors** (run under the repo `.venv` python; see
  the repair note above)

Note: `gen_corpus_v198.py`, `verify_v198_holdout.py`,
`verify_v198_iv.py`, `verify_v198_srte.py` and
`verify_v198_common.py` were written after the plan commit
f0687c0bd and are committed with this batch (same as v20–v197
practice); no v198 generation preceded the plan commit.

## Batch 2 — IV (`iv_tunnelospf`)

Generator: `gen_corpus_v198.py iv_tunnelospf`. All 103 classes.

- generated **903**; yangson drops **0**; prompt dedupes **0**
- final **903**: splits train 873 / dev 30; verdicts invalid
  404 / valid 499
- independent verification `verify_v198_iv.py`: **903 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE (`srte_tunnelospf`)

Generator: `gen_corpus_v198.py srte_tunnelospf`. The 67
eligible classes only.

- generated **536**; yangson drops **32** (after 24 / before 8 —
  the multi-area-id-cost classes whose leaf-omitted SR/TE
  states yangson rejects, the v95-documented behaviour,
  identical to v156/v166/v180/v188; dropped, never relabeled);
  prompt dedupes **0**
- final **504**: SR 252 / TE 252; splits train 478 / dev 26
- independent verification `verify_v198_srte.py`: **504
  checked, 0 errors** (first run clean); holdout re-verified
  after the train parts landed: **332 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: 40 (holdout SR/TE 8, train SR/TE 32; IV 0)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v199 (the v196→v197 pattern); PM breadth exhausted at v21;
  PV NO_RENDERER

## Finalize

- additions: train +1,351 / dev +56; holdout-v198 332
- corpus total after v198: **train 170,198** / dev 9,672 /
  holdouts 30,225
- coverage (strict, v3_coverage.py): before v198 75,168 raw /
  39,775 normalized → after v198 additions **75,168 raw /
  39,775 normalized** (flat by design — every
  ospfv3-under-Tunnel rule-target leaf was already evidenced by
  the v5–v21 PM breadth; depth, not breadth; 97.6% of the
  77,026 goal)
- manifest: `corpus/manifest_v198_addendum.json`
- git freeze check: no v1–v197 corpus file modified by this
  build (all v198 work in new files)
- MILESTONE: with v198 the ospfv3-under-Tunnel subtree has
  IV/SR/TE depth over the v196 probe map (103 GO classes, 67
  SR/TE-eligible; batch counts identical in shape to the
  v156/v166/v180/v188 Ethernet/Dialer/Port-channel ospfv3
  tranches). Next frontier: RS profiles over the ospfv3 range
  classes (v199), then the remaining deferred Tunnel protocol
  subtrees (isis, then ip, then ipv6 — 87 GO classes) and the
  remaining non-reserved interface list types. Blockers
  unchanged (B1, VRF_DEF_MUST, NO_RENDERER); reserved pools
  stay holdout-only; training held, $0 spend.
