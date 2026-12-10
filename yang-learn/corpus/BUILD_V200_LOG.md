# Corpus v200 build log — DEPTH tranche 197 (IV + SR/TE, Tunnel/isis)

Plan: `yang-learn/CORPUS_V200_PLAN.md` (commit 6d61946e4,
committed BEFORE any v200 generation). Built 2026-12-10 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v196 took the 40 interface-native Tunnel GO
classes (IV/SR/TE) and v197 their RS profiles; v198 took the
first deferred protocol subtree (ospfv3, 103 classes) and v199
its RS profiles. This tranche takes the SECOND deferred
protocol subtree — **isis under Tunnel** (41 GO classes in the
v196 probe supply), mirroring v190's isis-under-Port-channel
tranche with the list type changed. RS profiles over these
classes are deferred to v201. This tranche launches NO
training, spends $0, and publishes nothing to Hugging Face —
its records land in later snapshots.

Generator: `gen_corpus_v200.py` (adapted from
gen_corpus_v198.py; disclosed adaptations in
CORPUS_V200_PLAN.md §3: scope subtree ospfv3 → isis, version
v198 → v200 throughout, NO_GO set replaced with the 13 isis
entries of the v196 generator's NO_GO, class-count assertions
103/67 → 41/26 (derivation confirmed pre-generation, plan §1:
exactly 41 classes, 24 range / 17 enumeration, 26 SR/TE-eligible,
0 PRE_EXCLUDED), part names iv_tunnelospf/srte_tunnelospf →
iv_tunnelisis/srte_tunnelisis, holdout IP 10.198.0.1 →
10.200.0.1, finalize base-file set extended with the v198–v199
additions, RS deferral v199 → v201, tranche 195 → 197, coverage
dir v198cov → v200cov).

Baseline (counted on disk 2026-12-10, manifest accounting):
train 170,533 / dev 9,697 / holdouts 30,345; coverage 75,168
raw / 39,775 normalized (97.6% of the 77,026 goal).

NOTE (2026-12-10): the run that launched this tranche generated
the holdout file and stopped before verification/commit; the
next hourly run found NO running v200 process and the holdout
output COMPLETE on disk (134 records, IDs sequential
HIV-001..082 / HSR..HTE-052, written 14:33 UTC). The holdout
was independently verified (below) and the tranche completed
from there — the v198 repair pattern. Verifiers run under the
repo `.venv` python (system python3 has no yangson).

## Batch 1 — holdout-v200 (generated FIRST)

Generator: `gen_corpus_v200.py holdout`. Reservations: Tunnel
name 24 only, holdout IP 10.200.0.1.

- final **134**: IV 82 / SR 26 / TE 26, split held_out_v200
- independent verification `verify_v200_holdout.py`: **134
  checked, 0 errors**; re-verified after the train parts
  landed: **134 checked, 0 errors**

Note: `gen_corpus_v200.py`, `verify_v200_holdout.py`,
`verify_v200_iv.py`, `verify_v200_srte.py` and
`verify_v200_common.py` were written after the plan commit
6d61946e4 and are committed with this batch (same as v20–v199
practice); no v200 generation preceded the plan commit.

## Batch 2 — IV (`iv_tunnelisis`)

Generator: `gen_corpus_v200.py iv_tunnelisis`. All 41 classes.

- generated **285**; yangson drops **0**; prompt dedupes **0**
- final **285**: splits train 258 / dev 27; verdicts invalid
  130 / valid 155
- independent verification `verify_v200_iv.py`: **285 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE (`srte_tunnelisis`)

Generator: `gen_corpus_v200.py srte_tunnelisis`. The 26
eligible classes only.

- generated **208**; yangson drops **0**; prompt dedupes **6**
- final **202**: SR 101 / TE 101; splits train 176 / dev 26
- independent verification `verify_v200_srte.py`: **202
  checked, 0 errors** (first run clean); holdout re-verified
  after the train parts landed: **134 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: 0 across all batches
- prompt-collision dedupes: 6 (SR/TE only)
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v201 (the v198→v199 pattern); PM breadth exhausted at v21;
  PV NO_RENDERER

## Finalize

- additions: train +434 / dev +53; holdout-v200 134
- corpus total after v200: **train 170,967** / dev 9,750 /
  holdouts 30,479
- coverage (strict, v3_coverage.py): before v200 75,168 raw /
  39,775 normalized → after v200 additions **75,168 raw /
  39,775 normalized** (flat by design — every
  isis-under-Tunnel rule-target leaf was already evidenced by
  the v5–v21 PM breadth; depth, not breadth; 97.6% of the
  77,026 goal)
- manifest: `corpus/manifest_v200_addendum.json`
- git freeze check: no v1–v199 corpus file modified by this
  build (all v200 work in new files)
- MILESTONE: with v200 the isis-under-Tunnel subtree has
  IV/SR/TE depth over the v196 probe map (41 GO classes, 26
  SR/TE-eligible). Next frontier: RS profiles over the isis
  range classes (v201), then the remaining deferred Tunnel
  protocol subtrees (ip, then ipv6 — 46 GO classes) and the
  remaining non-reserved interface list types. Blockers
  unchanged (B1, VRF_DEF_MUST, NO_RENDERER); reserved pools
  stay holdout-only; training held, $0 spend.
