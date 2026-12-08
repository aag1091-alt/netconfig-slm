# Corpus v157 build log — DEPTH tranche 154 (RS, ospfv3-under-FastEthernet profiles)

Plan: yang-learn/CORPUS_V157_PLAN.md (committed before generating).
Standing direction: Avinash, 2026-12-02 — dataset generation runs
freely; the ONLY thing held is model TRAINING ($0 spend, no paid
jobs, no Hugging Face publishing). Codex coordinates on the Muse
Board; generation never waits on the board.

Baseline (counted on disk 2026-12-08): train 150,512 / dev 8,033 /
holdouts 24,345; coverage strict 75,136 raw / 39,775 normalized
(97.5% of the 77,026 goal).

Generator `gen_corpus_v157.py` and verifiers `verify_v157_common.py`,
`verify_v157_holdout.py`, `verify_v157_rs.py` were written after the
plan commit and are committed with batch 1 (same as v20–v156
practice); no v157 generation preceded the plan commit. The generator
is adapted from gen_corpus_v147.py (the ospfv3-under-FourHundredGigE
RS tranche): FourHundredGigE → FastEthernet in all paths, profile ids
P543–P548 train / P549/P550 holdout, part rs_400ospf → rs_feospf,
finalize base-file set extended through v156; the adapted generator
was diffed against gen_corpus_v147.py (normalizing the renamed
tokens) before any generation — only the intended token, date,
tranche and precedent-list changes differ.

## Batch 1 — holdout-v157 (`holdout`)

Generator: `gen_corpus_v157.py holdout`. Profiles P549/P550 only.

- generated **120**; prompt overlap dropped **0**
- final **120**: all revised_schema, split `held_out_v157`
- independent verification `verify_v157_holdout.py`: **120 checked,
  0 errors** (first run clean)

## Batch 2 — RS (`rs_feospf`)

Generator: `gen_corpus_v157.py rs_feospf`. Profiles P543–P548.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts allowed 233 /
  not_allowed 127
- independent verification `verify_v157_rs.py`: **360 checked,
  0 errors** (first run clean)

## Drops summary (whole build)

- yangson drops: n/a (RS tranche — profile rules, no yangson
  arbitration; RS records carry `validation: {tool: none}`)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche — IV/SR/TE
  for these classes landed in v156; PM breadth exhausted at v21;
  PV NO_RENDERER

## Finalize (2026-12-08)

`gen_corpus_v157.py finalize` assembled the RS part (360) into
`train_v157_additions.jsonl` (**335**) and
`dev_v157_additions.jsonl` (**25**) and wrote
`manifest_v157_addendum.json`. By family: all revised_schema.

Strict coverage (v3_coverage.py accounting, file set = v156 set
+ v157 train/dev additions): **75,136 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,136 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v156**, the usual depth
pattern: every ospfv3-under-FastEthernet leaf in scope was
already direct-evidenced, so this tranche adds RS depth, not
new paths.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v157 (gated in-generator; independently verified by
verify_v157_holdout.py / verify_v157_rs.py, all 0 errors). Git
freeze check: the v157 commits (plan f699bfbc8, batches
f60d1a058 / 07f41090b and this finalize) touch only v157 files —
no v1–v156 corpus file, generator, or the scoped library was
modified.

Corpus totals after v157: **train 150,512 + 335 = 150,847**;
dev 8,033 + 25 = 8,058; holdouts 24,345 + 120 = 24,465.

MILESTONE: with v157 the ospfv3-under-FastEthernet subtree has
full IV/SR/TE/RS depth (RS over 24 of the 99 range classes,
mirroring v147's ospfv3-under-FourHundredGigE). Next frontiers:
the remaining deferred protocol-under-FastEthernet subtrees
(isis, then ip/ipv6), the other interface list types,
cross-family compositions tranche 2+, or the held B1 library
extension. Blockers unchanged (B1, VRF_DEF_MUST, NO_RENDERER);
reserved pools stay holdout-only; no training launched by this
tranche, $0 spend.
