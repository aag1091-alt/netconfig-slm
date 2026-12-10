# Corpus v188 build log — DEPTH tranche 185 (IV + SR/TE, Port-channel/ospfv3)

Plan: `yang-learn/CORPUS_V188_PLAN.md` (commit 3ca5702e3, committed
BEFORE any v188 generation). Built 2026-12-09 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v186 completed the Port-channel interface-native
subtrees (106 GO classes, IV/SR/TE) and v187 their RS profiles;
this tranche takes the FIRST of the protocol subtrees v186
deferred — **ospfv3 under Port-channel** (103 GO classes in the
v186 probe supply), mirroring v180's ospfv3-under-Dialer tranche
with the list type changed (uint32 interface key). RS profiles
over these classes are deferred to v189. This tranche launches
NO training, spends $0, and publishes nothing to Hugging Face —
its records land in later snapshots.

Generator: `gen_corpus_v188.py` (adapted from gen_corpus_v180.py;
disclosed adaptations in CORPUS_V188_PLAN.md §3: scope Dialer →
Port-channel (list key uint16 0..255 → uint32 1..512 in the
reservation text), version v180 → v188 throughout, probe
references v178 → v186, NO_GO set replaced with the four ospfv3
entries of the v186 generator's NO_GO, part names
iv_dialerospf/srte_dialerospf → iv_portchannelospf/
srte_portchannelospf, holdout IP 10.180.0.1 → 10.188.0.1,
finalize base-file set extended with the v180–v187 additions, RS
deferral v181 → v189, tranche 177 → 185, coverage dir v180cov →
v188cov). The adapted generator was diffed against
gen_corpus_v180.py (normalizing the renamed tokens) before any
generation: the only differences are the intended
version/scope/count changes above. The class derivation was run
pre-generation as a confirmation count on 2026-12-09 (in-memory
derivation from the transformed v180 generator; derive_v188.py +
derive_out.txt in hidden_files/v188probe/): exactly 103 classes
(99 range / 4 enumeration), 67 SR/TE-eligible, 0 PRE_EXCLUDED —
identical counts to the v156/v166/v180 ospfv3 sets. No generator
bring-up fixes were needed; all files passed py_compile before
any generation.

Baseline (counted on disk 2026-12-09, manifest accounting):
train 164,429 / dev 9,206 / holdouts 28,557; coverage 75,161 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v188 (generated FIRST)

Generator: `gen_corpus_v188.py holdout`. Reservations:
Port-channel name 24 only, holdout IP 10.188.0.1.

- generated **340**: IV 206 + SR 67 + TE 67
- yangson drops **8** (SR/TE only: 4 scenario pairs whose
  before/after states yangson rejected — after 6 / before 2;
  the multi-area-id-cost leaf-omitted-state class of
  disagreement documented since v95, identical to the
  v156/v166/v180 ospfv3 holdout drops; dropped, never
  relabeled); prompt-overlap drops **0**
- final **332**: IV 206 / SR 63 / TE 63, split held_out_v188
- independent verification `verify_v188_holdout.py`: **332
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v188.py`, `verify_v188_holdout.py`,
`verify_v188_iv.py`, `verify_v188_srte.py` and
`verify_v188_common.py` were written after the plan commit
3ca5702e3 and are committed with this batch (same as v20–v187
practice); no v188 generation preceded the plan commit.

## Batch 2 — IV (`iv_portchannelospf`)

Generator: `gen_corpus_v188.py iv_portchannelospf`. All 103
classes.

- generated **903**; yangson drops **0**; prompt dedupes **0**
- final **903**: splits train 876 / dev 27; verdicts invalid
  404 / valid 499
- independent verification `verify_v188_iv.py`: **903 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE (`srte_portchannelospf`)

Generator: `gen_corpus_v188.py srte_portchannelospf`. The 67
eligible classes only.

- generated **536**; yangson drops **32** (after 24 / before 8 —
  the multi-area-id-cost classes whose leaf-omitted SR/TE
  states yangson rejects, the v95-documented behaviour,
  identical to v156/v166/v180; dropped, never relabeled);
  prompt dedupes **0**
- final **504**: SR 252 / TE 252; splits train 478 / dev 26
- independent verification `verify_v188_srte.py`: **504
  checked, 0 errors** (first run clean); holdout re-verified
  after the train parts landed: **332 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: 40 (holdout SR/TE 8, train SR/TE 32; IV 0)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v189 (the v186→v187 pattern); PM breadth exhausted at v21;
  PV NO_RENDERER

## Finalize

- additions: train +1,354 / dev +53; holdout-v188 332
- corpus total after v188: **train 165,783** / dev 9,259 /
  holdouts 28,889
- coverage (strict, v3_coverage.py): before v188 75,161 raw /
  39,775 normalized → after v188 additions **75,161 raw /
  39,775 normalized** (flat by design — every
  ospfv3-under-Port-channel rule-target leaf was already
  evidenced by the v5–v21 PM breadth; depth, not breadth;
  97.6% of the 77,026 goal)
- manifest: `corpus/manifest_v188_addendum.json`
- git freeze check: no v1–v187 corpus file modified by this
  build (all v188 work in new files)
- MILESTONE: with v188 the ospfv3-under-Port-channel subtree has
  IV/SR/TE depth over the v186 probe map (103 GO classes, 67
  SR/TE-eligible; batch counts identical in shape to the
  v156/v166/v180 Ethernet/Dialer ospfv3 tranches). Next
  frontier: RS profiles over the ospfv3 range classes (v189),
  then the remaining deferred Port-channel protocol subtrees
  (isis, then ip, then ipv6 — 88 GO classes) and the remaining
  non-reserved interface list types. Blockers unchanged (B1,
  VRF_DEF_MUST, NO_RENDERER); reserved pools stay holdout-only;
  training held, $0 spend.
