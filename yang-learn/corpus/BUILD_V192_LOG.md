# Corpus v192 build log — DEPTH tranche 189 (IV + SR/TE, Port-channel/ip)

Plan: `yang-learn/CORPUS_V192_PLAN.md` (commit beb49801a, committed
BEFORE any v192 generation). Built 2026-12-09 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v186 completed the Port-channel interface-native
subtrees (106 GO classes, IV/SR/TE) and v187 their RS profiles;
v188/v189 completed ospfv3-under-Port-channel and v190/v191
isis-under-Port-channel; this tranche takes the THIRD of the
protocol subtrees v186 deferred — **ip under Port-channel**
(35 GO classes in the v186 probe supply). RS profiles over
these classes are deferred to v193. This tranche launches NO
training, spends $0, and publishes nothing to Hugging Face — its
records land in later snapshots.

Generator: `gen_corpus_v192.py` (adapted from gen_corpus_v190.py;
disclosed adaptations in CORPUS_V192_PLAN.md §3: scope subtree
isis → ip, version v190 → v192 throughout, NO_GO set replaced
with the 7 ip entries of the v186 generator's NO_GO, class-count
assertions 42/24 → 35/27, part names
iv_portchannelisis/srte_portchannelisis →
iv_portchannelip/srte_portchannelip, holdout IP 10.190.0.1 →
10.192.0.1, finalize base-file set extended with the v190–v191
additions, RS deferral v191 → v193, tranche 187 → 189, coverage
dir v190cov → v192cov). The adapted generator was diffed against
gen_corpus_v190.py (normalizing the renamed tokens) before any
generation: the only differences are the intended
version/scope/count changes above. The class derivation was run
pre-generation as a confirmation count on 2026-12-09 (in-memory
derivation from the transformed v190 generator; derive_v192.py +
derive_out.txt in hidden_files/v192probe/): exactly 35 classes
(35 range / 0 enumeration), 27 SR/TE-eligible, 0 PRE_EXCLUDED —
matching the v186 probe's ip GO count. No generator bring-up
fixes were needed; all files passed py_compile before any
generation.

Baseline (counted on disk 2026-12-09, manifest accounting):
train 166,869 / dev 9,366 / holdouts 29,259; coverage 75,161 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v192 (generated FIRST)

Generator: `gen_corpus_v192.py holdout`. Reservations:
Port-channel name 24 only, holdout IP 10.192.0.1.

- generated **124**: IV 70 + SR 27 + TE 27
- yangson drops **0**; prompt-overlap drops **0**
- final **124**: IV 70 / SR 27 / TE 27, split held_out_v192
- independent verification `verify_v192_holdout.py`: **124
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v192.py`, `verify_v192_holdout.py`,
`verify_v192_iv.py`, `verify_v192_srte.py` and
`verify_v192_common.py` were written after the plan commit
beb49801a and are committed with this batch (same as v20–v191
practice); no v192 generation preceded the plan commit.

## Batch 2 — IV (`iv_portchannelip`)

Generator: `gen_corpus_v192.py iv_portchannelip`. All 35
classes.

- generated **313**; yangson drops **0**; prompt dedupes **0**
- final **313**: splits train 279 / dev 34; verdicts invalid
  140 / valid 173
- independent verification `verify_v192_iv.py`: **313 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE (`srte_portchannelip`)

Generator: `gen_corpus_v192.py srte_portchannelip`. The 27
eligible classes only.

- generated **216**; yangson drops **0**; prompt dedupes **0**
- final **216**: SR 108 / TE 108; splits train 190 / dev 26
- independent verification `verify_v192_srte.py`: **216
  checked, 0 errors** (first run clean); holdout re-verified
  after the train parts landed: **124 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: 0 across all batches
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v193 (the v188→v189 / v190→v191 pattern); PM breadth
  exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +469 / dev +60; holdout-v192 124
- corpus total after v192: **train 167,338** / dev 9,426 /
  holdouts 29,383
- coverage (strict, v3_coverage.py): before v192 75,161 raw /
  39,775 normalized → after v192 additions **75,161 raw /
  39,775 normalized** (flat by design — every
  ip-under-Port-channel rule-target leaf was already evidenced
  by the v5–v21 PM breadth; depth, not breadth; 97.6% of the
  77,026 goal)
- manifest: `corpus/manifest_v192_addendum.json`
- git freeze check: no v1–v191 corpus file modified by this
  build (all v192 work in new files)
- MILESTONE: with v192 the ip-under-Port-channel subtree has
  IV/SR/TE depth over the v186 probe map (all 35 GO classes,
  27 SR/TE-eligible, zero drops in any batch). Next frontier:
  RS profiles over the ip range classes (v193), then the
  remaining deferred Port-channel protocol subtree (ipv6 —
  11 GO classes) and the remaining non-reserved interface list
  types. Blockers unchanged (B1, VRF_DEF_MUST, NO_RENDERER);
  reserved pools stay holdout-only; training held, $0 spend.
