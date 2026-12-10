# Corpus v202 build log — DEPTH tranche 199 (IV + SR/TE, Tunnel/ip)

Plan: `yang-learn/CORPUS_V202_PLAN.md` (commit 4234fcf10,
committed BEFORE any v202 generation). Built 2026-12-10 by the
hourly self-check (netconfig-dataset-hourly-progress) under
Avinash's standing direction as clarified 2026-12-02: dataset
generation runs freely; the ONLY thing held is model TRAINING
($0 spend, no paid jobs, no Hugging Face publishing). Codex acts
as coordinator/reviewer on the Muse Board; generation never
waits on the board. v196 took the 40 interface-native Tunnel GO
classes (IV/SR/TE) and v197 their RS profiles; v198/v199 built
ospfv3, v200/v201 built isis. This tranche takes the THIRD
deferred protocol subtree — **ip under Tunnel** (35 GO classes
in the v196 probe supply), mirroring v192's ip-under-Port-channel
tranche and v200's isis-under-Tunnel tranche with the subtree
changed. RS profiles over these classes are deferred to v203.
This tranche launches NO training, spends $0, and publishes
nothing to Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v202.py` (adapted from
gen_corpus_v200.py; disclosed adaptations in
CORPUS_V202_PLAN.md §3: scope subtree isis → ip, version
v200 → v202 throughout, NO_GO set replaced with the 10 ip
entries of the v196 generator's NO_GO, class-count assertions
41/26 → 35/27 (derivation confirmed pre-generation, plan §1:
exactly 35 classes, 35 range / 0 enumeration, 27 SR/TE-eligible,
0 PRE_EXCLUDED), part names iv_tunnelisis/srte_tunnelisis →
iv_tunnelip/srte_tunnelip, holdout IP 10.200.0.1 →
10.202.0.1, finalize base-file set extended with the v200–v201
additions, RS deferral v201 → v203, tranche 197 → 199, coverage
dir v200cov → v202cov). The adapted generator was diffed against
gen_corpus_v200.py (normalizing the renamed tokens) before any
generation: the only differences are the intended
version/scope/count changes above. All files passed py_compile
before any generation. Verifiers run under the repo `.venv`
python (system python3 has no pyang/yangson).

Baseline (counted on disk 2026-12-10, manifest accounting):
train 171,302 / dev 9,775 / holdouts 30,599; coverage 75,168
raw / 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v202 (generated FIRST)

Generator: `gen_corpus_v202.py holdout`. Reservations: Tunnel
name 24 only, holdout IP 10.202.0.1.

- final **124**: IV 70 / SR 27 / TE 27, split held_out_v202;
  yangson drops 0; overlap dropped 0
- independent verification `verify_v202_holdout.py`: **124
  checked, 0 errors** (first run clean); re-verified after the
  IV train part landed: **124 checked, 0 errors**

Note: `gen_corpus_v202.py`, `verify_v202_holdout.py`,
`verify_v202_iv.py`, `verify_v202_srte.py` and
`verify_v202_common.py` were written after the plan commit
4234fcf10 and are committed with this batch (same as v20–v201
practice); no v202 generation preceded the plan commit.

## Batch 2 — IV (`iv_tunnelip`)

Generator: `gen_corpus_v202.py iv_tunnelip`. All 35 classes.

- generated **313**; yangson drops **0**; prompt dedupes **0**
- final **313**: splits train 286 / dev 27; verdicts invalid
  140 / valid 173
- independent verification `verify_v202_iv.py`: **313 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE (`srte_tunnelip`)

Generator: `gen_corpus_v202.py srte_tunnelip`. The 27
eligible classes only.

- generated **216**; yangson drops **0**; prompt dedupes **0**
- final **216**: SR 108 / TE 108; splits train 190 / dev 26
- independent verification `verify_v202_srte.py`: **216
  checked, 0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: 0 across all batches
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v203 (the v200→v201 pattern); PM breadth exhausted at v21;
  PV NO_RENDERER

## Finalize

- additions: train +476 / dev +53; holdout-v202 124
- corpus total after v202: **train 171,778** / dev 9,828 /
  holdouts 30,723
- coverage (strict, v3_coverage.py): before v202 75,168 raw /
  39,775 normalized → after v202 additions **75,168 raw /
  39,775 normalized** (flat by design — every
  ip-under-Tunnel rule-target leaf was already evidenced by
  the v5–v21 PM breadth; depth, not breadth; 97.6% of the
  77,026 goal)
- manifest: `corpus/manifest_v202_addendum.json`
- git freeze check: no v1–v201 corpus file modified by this
  build (all v202 work in new files)
- MILESTONE: with v202 the ip-under-Tunnel subtree has
  IV/SR/TE depth over the v196 probe map (35 GO classes, 27
  SR/TE-eligible). Next frontier: RS profiles over the ip
  range classes (v203), then the remaining deferred Tunnel
  protocol subtree (ipv6 — 11 GO classes) and the
  remaining non-reserved interface list types. Blockers
  unchanged (B1, VRF_DEF_MUST, NO_RENDERER); reserved pools
  stay holdout-only; training held, $0 spend.
