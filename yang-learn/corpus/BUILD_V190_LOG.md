# Corpus v190 build log — DEPTH tranche 187 (IV + SR/TE, Port-channel/isis)

Plan: `yang-learn/CORPUS_V190_PLAN.md` (commit b909665ab, committed
BEFORE any v190 generation). Built 2026-12-09 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v186 completed the Port-channel interface-native
subtrees (106 GO classes, IV/SR/TE) and v187 their RS profiles;
v188/v189 completed ospfv3-under-Port-channel; this tranche takes
the SECOND of the protocol subtrees v186 deferred — **isis under
Port-channel** (42 GO classes in the v186 probe supply), mirroring
v168's isis-under-AppGigabitEthernet tranche with the list type
changed (uint32 interface key). RS profiles over these classes
are deferred to v191. This tranche launches NO training, spends
$0, and publishes nothing to Hugging Face — its records land in
later snapshots.

Generator: `gen_corpus_v190.py` (adapted from gen_corpus_v188.py;
disclosed adaptations in CORPUS_V190_PLAN.md §3: scope subtree
ospfv3 → isis, version v188 → v190 throughout, NO_GO set replaced
with the 21 isis entries of the v186 generator's NO_GO, class-count
assertions 103/67 → 42/24, part names
iv_portchannelospf/srte_portchannelospf →
iv_portchannelisis/srte_portchannelisis, holdout IP 10.188.0.1 →
10.190.0.1, finalize base-file set extended with the v188–v189
additions, RS deferral v189 → v191, tranche 185 → 187, coverage
dir v188cov → v190cov). The adapted generator was diffed against
gen_corpus_v188.py (normalizing the renamed tokens) before any
generation: the only differences are the intended
version/scope/count changes above. The class derivation was run
pre-generation as a confirmation count on 2026-12-09 (in-memory
derivation from the transformed v188 generator; derive_v190.py +
derive_out.txt in hidden_files/v190probe/): exactly 42 classes
(24 range / 18 enumeration), 24 SR/TE-eligible, 0 PRE_EXCLUDED —
identical counts to the v158/v168 isis sets. No generator
bring-up fixes were needed; all files passed py_compile before
any generation.

Baseline (counted on disk 2026-12-09, manifest accounting):
train 166,118 / dev 9,284 / holdouts 29,009; coverage 75,161 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v190 (generated FIRST)

Generator: `gen_corpus_v190.py holdout`. Reservations:
Port-channel name 24 only, holdout IP 10.190.0.1.

- generated **132**: IV 84 + SR 24 + TE 24
- yangson drops **2** (SR/TE only: 1 scenario pair whose
  after state yangson rejected — the isis-lan authentication
  mode/options class, identical to the v168 isis holdout drops;
  dropped, never relabeled); prompt-overlap drops **0**
- final **130**: IV 84 / SR 23 / TE 23, split held_out_v190
- independent verification `verify_v190_holdout.py`: **130
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v190.py`, `verify_v190_holdout.py`,
`verify_v190_iv.py`, `verify_v190_srte.py` and
`verify_v190_common.py` were written after the plan commit
b909665ab and are committed with this batch (same as v20–v189
practice); no v190 generation preceded the plan commit.

## Batch 2 — IV (`iv_portchannelisis`)

Generator: `gen_corpus_v190.py iv_portchannelisis`. All 42
classes.

- generated **289**; yangson drops **0**; prompt dedupes **0**
- final **289**: splits train 258 / dev 31; verdicts invalid
  132 / valid 157
- independent verification `verify_v190_iv.py`: **289 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE (`srte_portchannelisis`)

Generator: `gen_corpus_v190.py srte_portchannelisis`. The 24
eligible classes only.

- generated **192**; yangson drops **8** (all `after:invalid` —
  the four variants of the same authentication mode/options
  class whose holdout pair also dropped; intended labels
  yangson disagreed with, dropped never relabeled);
  prompt dedupes **0**
- final **184**: SR 92 / TE 92; splits train 158 / dev 26
- independent verification `verify_v190_srte.py`: **184
  checked, 0 errors** (first run clean); holdout re-verified
  after the train parts landed: **130 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: 10 (holdout SR/TE 2, train SR/TE 8; IV 0)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v191 (the v188→v189 pattern); PM breadth exhausted at v21;
  PV NO_RENDERER

## Finalize

- additions: train +416 / dev +57; holdout-v190 130
- corpus total after v190: **train 166,534** / dev 9,341 /
  holdouts 29,139
- coverage (strict, v3_coverage.py): before v190 75,161 raw /
  39,775 normalized → after v190 additions **75,161 raw /
  39,775 normalized** (flat by design — every
  isis-under-Port-channel rule-target leaf was already
  evidenced by the v5–v21 PM breadth; depth, not breadth;
  97.6% of the 77,026 goal)
- manifest: `corpus/manifest_v190_addendum.json`
- git freeze check: no v1–v189 corpus file modified by this
  build (all v190 work in new files)
- MILESTONE: with v190 the isis-under-Port-channel subtree has
  IV/SR/TE depth over the v186 probe map (42 GO classes, 24
  SR/TE-eligible; batch counts identical in shape to the
  v158/v168 isis tranches). Next frontier: RS profiles over
  the isis range classes (v191), then the remaining deferred
  Port-channel protocol subtrees (ip, then ipv6 — 46 GO
  classes) and the remaining non-reserved interface list
  types. Blockers unchanged (B1, VRF_DEF_MUST, NO_RENDERER);
  reserved pools stay holdout-only; training held, $0 spend.
