# Corpus v162 build log — DEPTH tranche 159 (IV + SR/TE, ipv6-under-FastEthernet)

Plan: `yang-learn/CORPUS_V162_PLAN.md` (commit f6279f828, committed
BEFORE any v162 generation). Built 2026-12-08 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v160/v161 completed ip-under-FastEthernet depth;
this tranche takes the fourth and last protocol subtree v154
deferred — ipv6 under FastEthernet — mirroring v152's
ipv6-under-FourHundredGigE tranche with the list type changed.
RS profiles over these classes are deferred to v163. This
tranche launches NO training, spends $0, and publishes nothing
to Hugging Face — its records land in later snapshots.

Generator: `gen_corpus_v162.py` (adapted from gen_corpus_v160.py;
disclosed adaptations in CORPUS_V162_PLAN.md §3: scope subtree
ip → ipv6 in all paths, assertions 35 classes / 27 SR/TE-eligible
→ 11 classes / 10 SR/TE-eligible, holdout IP 10.160.0.1 →
10.162.0.1, part names iv_feip/srte_feip → iv_feipv6/srte_feipv6,
NO_GO set carried unchanged (the v154 generator's 63-class
FastEthernet set), finalize base-file set extended with the
v160–v161 additions, probe/deferral references updated to the
ipv6 scope, RS deferral corrected to v163). The adapted generator
was diffed against gen_corpus_v160.py (normalizing the renamed
tokens) before any generation: the only differences are the
intended version/scope/count changes above. The class derivation
was run pre-generation as a confirmation count on 2026-12-08:
exactly 11 classes (9 range / 2 enumeration), 10 SR/TE-eligible,
0 PRE_EXCLUDED — matching the v154 probe (ipv6 11 GO; FastEthernet
has no ipv6/ospf/process/instance GO class — that leaf is
process/id under FastEthernet and arbitrated NO-GO). The
generator asserts 11 / 10. No generator bring-up fixes were
needed; all files passed py_compile before any generation.

Baseline (counted on disk 2026-12-08, manifest accounting):
train 152,414 / dev 8,213 / holdouts 24,959; coverage 75,136 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v162 (generated FIRST)

Generator: `gen_corpus_v162.py holdout`. Reservations:
FastEthernet name 1/0/24 only, holdout IP 10.162.0.1.

- generated **42 final**: IV 22 / SR 10 / TE 10 (split
  held_out_v162)
- yangson drops: **0**; prompt-overlap drops 0
- independent verification `verify_v162_holdout.py`: **42
  checked, 0 errors** (first run clean; re-verified after the
  IV batch landed: 42 checked, 0 errors)

Note: `gen_corpus_v162.py`, `verify_v162_holdout.py`,
`verify_v162_iv.py`, `verify_v162_srte.py` and
`verify_v162_common.py` were written after the plan commit
f6279f828 and are committed with this batch (same as v20–v161
practice); no v162 generation preceded the plan commit.

## Batch 2 — IV (`iv_feipv6`)

Generator: `gen_corpus_v162.py iv_feipv6`. All 11 classes.

- generated **89**; yangson drops **0**; prompt dedupes **0**
- final **89**: splits train 62 / dev 27; verdicts invalid
  40 / valid 49
- independent verification `verify_v162_iv.py`: **89 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE (`srte_feipv6`)

Generator: `gen_corpus_v162.py srte_feipv6`. The 10 eligible
classes only.

- generated **80**; yangson drops **0**; prompt dedupes **0**
- final **80**: SR 40 / TE 40; splits train 54 / dev 26
- independent verification `verify_v162_srte.py`: **80
  checked, 0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: 0 across all batches
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v163; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize (2026-12-08)

`gen_corpus_v162.py finalize` assembled the IV part (89) and
the SR/TE part (80) into `train_v162_additions.jsonl` (**116**)
and `dev_v162_additions.jsonl` (**53**) and wrote
`manifest_v162_addendum.json`. By family: train = IV 62 /
SR 27 / TE 27; dev = IV 27 / SR 13 / TE 13.

Strict coverage (v3_coverage.py accounting, file set = v161 set
+ v162 train/dev additions): **75,143 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,143 raw = 97.5% of the
77,026-path 50% goal) — **+7 raw / flat normalized vs v161**:
seven ipv6-under-FastEthernet concrete leaves are first
direct-evidenced by these IV/SR/TE records; the tranche is
depth, not breadth.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v162 (gated in-generator; independently verified by
verify_v162_holdout.py / verify_v162_iv.py /
verify_v162_srte.py, all 0 errors). Git freeze check: the v162
commits (plan f6279f828, batches 9afbb024d / f7f4d07ab /
7b1b11c3e and this finalize) touch only v162 files — no
v1–v161 corpus file, generator, or the scoped library was
modified. (The tinker-v143 training logs changing in the
working tree belong to the separately launched full-corpus
training run, not to this tranche.)

Corpus totals after v162: **train 152,414 + 116 = 152,530**;
dev 8,213 + 53 = 8,266; holdouts 24,959 + 42 = 25,001.

MILESTONE: with v162 the ipv6-under-FastEthernet subtree has
IV/SR/TE depth (11 classes; RS deferred to v163). Next
frontiers: RS profiles over these classes (v163) — with v163
the protocol-under-FastEthernet subtrees deferred in v154 are
all built and the FastEthernet interface-type map is at full
depth — then the remaining interface list types,
cross-family compositions tranche 2+, or the held B1 library
extension. Blockers unchanged (B1, VRF_DEF_MUST, NO_RENDERER);
reserved pools stay holdout-only; no training launched by this
tranche, $0 spend.
