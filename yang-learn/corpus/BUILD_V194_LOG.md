# Corpus v194 build log — DEPTH tranche 191 (IV + SR/TE, Port-channel/ipv6)

Plan: `yang-learn/CORPUS_V194_PLAN.md` (commit 4217a314a, committed
BEFORE any v194 generation). Built 2026-12-10 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v186 completed the Port-channel interface-native
subtrees (106 GO classes, IV/SR/TE) and v187 their RS profiles;
v188/v189 completed ospfv3-under-Port-channel, v190/v191
isis-under-Port-channel and v192/v193 ip-under-Port-channel;
this tranche takes the FOURTH and LAST of the protocol subtrees
v186 deferred — **ipv6 under Port-channel** (11 GO classes in
the v186 probe supply). RS profiles over these classes are
deferred to v195. This tranche launches NO training, spends $0,
and publishes nothing to Hugging Face — its records land in
later snapshots.

Generator: `gen_corpus_v194.py` (adapted from gen_corpus_v192.py;
disclosed adaptations in CORPUS_V194_PLAN.md §3: scope subtree
ip → ipv6, version v192 → v194 throughout, NO_GO set replaced
with the 11 ipv6 entries of the v186 generator's NO_GO,
class-count assertions 35/27 → 11/10, part names
iv_portchannelip/srte_portchannelip →
iv_portchannelipv6/srte_portchannelipv6, holdout IP 10.192.0.1 →
10.194.0.1, finalize base-file set extended with the v192–v193
additions, RS deferral v193 → v195, tranche 189 → 191, coverage
dir v192cov → v194cov). The adapted generator was diffed against
gen_corpus_v192.py (normalizing the renamed tokens) before any
generation: the only differences are the intended
version/scope/count changes above. The class derivation was run
pre-generation as a confirmation count on 2026-12-10
(derive_v194.py + derive_out.txt in hidden_files/v194probe/):
exactly 11 classes (9 range / 2 enumeration), 10 SR/TE-eligible,
0 PRE_EXCLUDED — matching the v186 probe's ipv6 GO count. No
generator bring-up fixes were needed; all files passed
py_compile before any generation. (One holdout invocation was
interrupted by a runtime restart before any file was written;
it was re-run cleanly from scratch — no partial output existed.)

Baseline (counted on disk 2026-12-10, manifest accounting):
train 167,673 / dev 9,451 / holdouts 29,503; coverage 75,161 raw
/ 39,775 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v194 (generated FIRST)

Generator: `gen_corpus_v194.py holdout`. Reservations:
Port-channel name 24 only, holdout IP 10.194.0.1.

- generated **42**: IV 22 + SR 10 + TE 10
- yangson drops **0**; prompt-overlap drops **0**
- final **42**: IV 22 / SR 10 / TE 10, split held_out_v194
- independent verification `verify_v194_holdout.py`: **42
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v194.py`, `verify_v194_holdout.py`,
`verify_v194_iv.py`, `verify_v194_srte.py` and
`verify_v194_common.py` were written after the plan commit
4217a314a and are committed with this batch (same as v20–v193
practice); no v194 generation preceded the plan commit.

## Batch 2 — IV (`iv_portchannelipv6`)

Generator: `gen_corpus_v194.py iv_portchannelipv6`. All 11
classes.

- generated **89**; yangson drops **0**; prompt dedupes **0**
- final **89**: splits train 57 / dev 32; verdicts invalid
  40 / valid 49
- independent verification `verify_v194_iv.py`: **89 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE (`srte_portchannelipv6`)

Generator: `gen_corpus_v194.py srte_portchannelipv6`. The 10
eligible classes only.

- generated **80**; yangson drops **0**; prompt dedupes **0**
- final **80**: SR 40 / TE 40; splits train 54 / dev 26
- independent verification `verify_v194_srte.py`: **80
  checked, 0 errors** (first run clean); holdout re-verified
  after the train parts landed: **42 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: 0 across all batches
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v195 (the v188→v189 / v190→v191 / v192→v193 pattern); PM
  breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +111 / dev +58; holdout-v194 42
- corpus total after v194: **train 167,784** / dev 9,509 /
  holdouts 29,545
- coverage (strict, v3_coverage.py): before v194 75,161 raw /
  39,775 normalized → after v194 additions **75,168 raw /
  39,775 normalized** (+7 raw / +0 normalized — seven concrete
  ipv6 leaves first directly evidenced by these IV/SR/TE
  records, all under already-covered normalized paths; depth,
  not breadth; 97.6% of the 77,026 goal)
- manifest: `corpus/manifest_v194_addendum.json`
- git freeze check: no v1–v193 corpus file modified by this
  build (all v194 work in new files)
- MILESTONE: with v194 the ipv6-under-Port-channel subtree has
  IV/SR/TE depth over the v186 probe map (all 11 GO classes,
  10 SR/TE-eligible, zero drops in any batch), and with it ALL
  FOUR deferred Port-channel protocol subtrees (ospfv3, isis,
  ip, ipv6) now have IV/SR/TE depth. Next frontier: RS profiles
  over the ipv6 range classes (v195), then the remaining
  non-reserved interface list types. Blockers unchanged (B1,
  VRF_DEF_MUST, NO_RENDERER); reserved pools stay holdout-only;
  training held, $0 spend.
