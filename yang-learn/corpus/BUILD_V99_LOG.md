# Corpus v99 build log — DEPTH tranche 96 (RS, isis-under-GigabitEthernet profiles)

Plan: `yang-learn/CORPUS_V99_PLAN.md` (commit b0a3c57b, committed
BEFORE any v99 generation). Built 2026-12-05 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v97 supplied IV/SR/TE depth over the 42
isis-under-GigabitEthernet GO classes and deferred RS to the next
tranche (the v95→v96 pattern); the v98 slot was taken by
COMPOSITION tranche 1 (Codex #176/#210), so the RS lands here.

Generator: `gen_corpus_v99.py` (adapted from gen_corpus_v96.py;
disclosed adaptations: class supply switched to the v97
`classes()` table — isis subtree only, holdout profiles
P317/P318, train profiles P311–P316, v99 ids/groups/origins,
finalize base-file set extended with the v96/v97/v98 additions;
the RS record builder, predicate question builders, per-part dev
quota of 24 and the holdout-first batch order are unchanged from
v96).

Baseline (counted on disk 2026-12-05, manifest accounting):
train 118,332 / dev 5,734 / holdouts 14,955; coverage 75,111 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Probe basis (plan §1, reused — no fresh yangson probe)

- RS verdicts are profile predicates over pyang facts, not yangson
  arbitrations (the v23–v96 RS precedent): the base ranges come
  from the v97 `classes()` table, itself derived from the v93
  re-probe (unqualified-`interface` encoding, 736 instances over
  the 368-class GigabitEthernet slice: 304 GO / 64 NO-GO /
  1 PRE_EXCLUDED; isis 42 GO, deferred in v93, built in v97).
- Pre-generation confirmation count (the v97 generator's own
  class derivation, same filter as the probe, run 2026-12-05):
  **42 classes (24 range / 18 enumeration)** — exactly the probe
  count. RS targets the 24 range classes only; all 24 are used
  as 24 leaf-disjoint train rules (the supply exactly fills the
  standard 6×4 shape).

## Batch 1 — holdout-v99 (generated FIRST)

Generator: `gen_corpus_v99.py holdout`. Reservations: profiles
P317/P318 only; their ids never appear in train/dev (asserted
in-generator).

- RS **120** records, split held_out_v99
- prompt-overlap drops **0**
- independent verification `verify_v99_holdout.py` (fresh code:
  split field, reservation profiles, zero overlap vs prior files,
  verdict re-evaluation from prompt text): **120 checked,
  0 errors** (first run clean)

Note: `gen_corpus_v99.py`, `verify_v99_holdout.py`,
`verify_v99_rs.py` and `verify_v99_common.py` were written after
the plan commit b0a3c57b and are committed with this batch (same
as v20–v98 practice); no v99 generation preceded the plan commit.

## Batch 2 — RS (`rs_gi`)

Generator: `gen_corpus_v99.py rs_gi`. Profiles P311–P316, 24
leaf-disjoint rules over the 24 v97 range classes.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts allowed 231
  / not_allowed 129
- independent verification `verify_v99_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**
