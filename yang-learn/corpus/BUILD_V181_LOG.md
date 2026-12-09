# Corpus v181 build log — DEPTH tranche 178 (RS, ospfv3-under-Dialer profiles)

Plan: `yang-learn/CORPUS_V181_PLAN.md` (commit 92bffd7be, committed
BEFORE any v181 generation).
Standing direction: Avinash, 2026-12-02 — dataset generation runs
freely; the ONLY thing held is model TRAINING ($0 spend, no paid
jobs, no Hugging Face publishing). Codex coordinates on the Muse
Board; generation never waits on the board.

Baseline (counted on disk 2026-12-09): train 161,425 / dev 8,942 /
holdouts 27,621; coverage strict 75,154 raw / 39,775 normalized
(97.5% of the 77,026 goal).

Generator `gen_corpus_v181.py` and verifiers `verify_v181_common.py`,
`verify_v181_holdout.py`, `verify_v181_rs.py` were written after the
plan commit and are committed with batch 1 (same as v20–v180
practice); no v181 generation preceded the plan commit. The generator
is adapted from gen_corpus_v167.py (the ospfv3-under-AppGigabitEthernet
RS tranche): AppGigabitEthernet → Dialer in all paths, profile ids
P639–P644 train / P645/P646 holdout, part rs_ageospf → rs_dialerospf,
finalize base-file set extended through v180, validation-method
list extended with v167–v179, blocker text updated with the v178
probe's 20 NO-GO Dialer classes; the adapted generator was diffed
against gen_corpus_v167.py (normalizing the renamed tokens) before
any generation — only the intended token, tranche, precedent-list
and finalize base-set changes differ, and the profile question-value
arrays are byte-identical to v167's. The 24 rule leaves were
re-verified before generation against the v180 classes() derivation
(103 classes, 99 range / 4 enumeration; all 24 paths present in the
v180 train/dev/holdout records, ranges identical to the plan §1
values).

## Batch 1 — holdout-v181 (`holdout`)

Generator: `gen_corpus_v181.py holdout`. Profiles P645/P646 only.

- generated **120**; prompt overlap dropped **0**
- final **120**: all revised_schema, split `held_out_v181`
- independent verification `verify_v181_holdout.py`: **120 checked,
  0 errors** (first run clean)

## Batch 2 — RS (`rs_dialerospf`)

Generator: `gen_corpus_v181.py rs_dialerospf`. Profiles P639–P644.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts allowed 233 /
  not_allowed 127 (identical counts to v167's RS batch, as
  expected — same predicates and question values, new list type)
- independent verification `verify_v181_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: n/a (RS tranche — profile rules, no yangson
  arbitration; RS records carry `validation: {tool: none}`)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche —
  IV/SR/TE for these classes landed in v180; PM breadth
  exhausted at v21; PV NO_RENDERER
