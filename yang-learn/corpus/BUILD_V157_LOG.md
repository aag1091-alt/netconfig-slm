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
