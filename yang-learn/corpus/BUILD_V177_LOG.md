# Corpus v177 build log — DEPTH tranche 174 (RS, ATM profiles)

Plan: `yang-learn/CORPUS_V177_PLAN.md` (commit e8160d433, committed
BEFORE any v177 generation). Built 2026-12-09 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v176 completed IV/SR/TE depth over the whole
ATM tree (33 GO classes of the v176 fresh probe) and
deferred RS to this tranche; this tranche supplies that RS over
23 of the 29 range leaves (plan §1 supply note). This tranche
launches NO training, spends $0, and publishes nothing to Hugging
Face — its records land in later snapshots.

Generator: `gen_corpus_v177.py` (adapted from gen_corpus_v175.py;
disclosed adaptations in CORPUS_V177_PLAN.md §1–§3: scope
Cellular → ATM, source-path table replaced with the 23
v176-table RS-targeted range leaves, profiles
P615–P620/P621/P622 → P623–P628/P629/P630 with new
authored predicates, part name rs_cell → rs_atm, finalize
base-file set extended with the v175–v176 additions, probe
references v174 → v176, tranche 172 → 174). The adapted generator
was diffed against gen_corpus_v175.py (normalizing the renamed
tokens) before any generation: the only differences are the
intended version/scope/profile changes above. The class
derivation was run pre-generation as a confirmation count on
2026-12-09: exactly 33 classes (29 range / 4 enumeration) —
identical to the v176 probe GO list; all 23 RS-targeted paths
present, ranges identical, must/when-free. No generator bring-up
fixes were needed; all files passed py_compile before any
generation.

Baseline (counted on disk 2026-12-09, manifest accounting):
train 159,374 / dev 8,812 / holdouts 27,037; coverage 75,154 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v177 (generated FIRST)

Generator: `gen_corpus_v177.py holdout`. Reservations: RS
profiles P629/P630 only — never in any train record (asserted
in-generator).

- generated **120 final**: RS 120 (split held_out_v177)
- prompt-overlap drops **0**
- independent verification `verify_v177_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v177.py`, `verify_v177_holdout.py`,
`verify_v177_rs.py` and `verify_v177_common.py` were written
after the plan commit e8160d433 and are committed with this
batch (same as v20–v176 practice); no v177 generation preceded
the plan commit.

## Batch 2 — RS (`rs_atm`)

Generator: `gen_corpus_v177.py rs_atm`. Profiles P623–P628.

- generated **360**; prompt dedupes **0** → **360 final**:
  splits train 335 / dev 25; verdicts allowed 231 / not_allowed
  129
- independent verification `verify_v177_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  RS batch landed: **120 checked, 0 errors**
