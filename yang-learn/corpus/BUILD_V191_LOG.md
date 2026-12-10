# Corpus v191 build log — DEPTH tranche 188 (RS, isis-under-Port-channel profiles)

Plan: `yang-learn/CORPUS_V191_PLAN.md` (commit 9ec8cba1a, committed
BEFORE any v191 generation).
Standing direction: Avinash, 2026-12-02 — dataset generation runs
freely; the ONLY thing held is model TRAINING ($0 spend, no paid
jobs, no Hugging Face publishing). Codex coordinates on the Muse
Board; generation never waits on the board.

Baseline (counted on disk 2026-12-09): train 166,534 / dev 9,341 /
holdouts 29,139; coverage strict 75,161 raw / 39,775 normalized
(97.6% of the 77,026 goal).

Generator `gen_corpus_v191.py` and verifiers `verify_v191_common.py`,
`verify_v191_holdout.py`, `verify_v191_rs.py` were written after the
plan commit and are committed with batch 1 (same as v20–v190
practice); no v191 generation preceded the plan commit. The generator
is adapted from gen_corpus_v169.py (the isis-under-AppGigabitEthernet
RS tranche): AppGigabitEthernet → Port-channel in all paths, profile
ids P679–P684 train / P685/P686 holdout, part rs_ageisis →
rs_portchannelisis, finalize base-file set extended through v190,
validation-method list extended with v169–v189, blocker text updated
with the v186 probe outcome; the adapted generator was diffed
against gen_corpus_v169.py (normalizing the renamed tokens) before
any generation — only the intended token, tranche, precedent-list,
profile/path, blocker and finalize base-set changes differ, and the
profile question-value arrays are byte-identical to v169's. The 24
rule leaves were re-verified before generation against the v190
classes() derivation (42 classes, 24 range / 18 enumeration; all 24
paths present in the derivation, ranges identical to the plan §1
values; derive_v191.py + derive_out.txt in hidden_files/v191probe/).

## Batch 1 — holdout-v191 (`holdout`)

Generator: `gen_corpus_v191.py holdout`. Profiles P685/P686 only.

- generated **120**; prompt overlap dropped **0**
- final **120**: all revised_schema, split `held_out_v191`
- independent verification `verify_v191_holdout.py`: **120 checked,
  0 errors** (first run clean)
