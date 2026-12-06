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

## Drops summary (whole build)

- yangson drops: n/a (RS records are profile predicates, not
  yangson arbitrations — the v23–v96 RS precedent)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche — RS
  only; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize (2026-12-05)

`gen_corpus_v99.py finalize` assembled the RS part (360) into
`train_v99_additions.jsonl` (**335**) and
`dev_v99_additions.jsonl` (**25**) and wrote
`manifest_v99_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v98 set +
v99 train/dev additions): **75,111 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,111 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v98**, the usual depth
pattern: every isis-under-Gi leaf in scope was already
direct-evidenced by the v5–v21 interface PM breadth and the v97
IV/SR/TE depth, so this tranche adds RS depth, not new paths.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v99 (gated in-generator; independently verified by
verify_v99_holdout.py / verify_v99_rs.py, all 0 errors). Git
freeze check: the v99 commits (plan b0a3c57b, batches d8e69d82 /
21e28c23 and this finalize) touch only v99 files — no v1–v98
corpus file, generator, or the scoped library was modified. (One
interleaved commit by parallel work, 5ff98d90, touched only the
tinker-candidate-v98 snapshot — its 7-record exclusion ledger
leaves all corpus files untouched; corpus train stays 118,332
before v99.)

Corpus totals after v99: **train 118,332 + 335 = 118,667**;
dev (incl. base) 5,734 + 25 = 5,759; holdouts 14,955 + 120
(v99) = 15,075.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified; the same absence documented for ip/ipv6
top-level trees in v92, the 64 NO-GO GigabitEthernet classes of
the v93 plan §1, the four ospfv3 multi-area-id-cost classes'
leaf-omitted SR/TE states in v95, and the isis
authentication-lan mode/options class's SR/TE after-states in
v97), VRF_DEF_MUST, NO_RENDERER for PV on the new families.
Next frontiers: the remaining deferred protocol-under-Gi
subtrees (ip, then ipv6 under-Gi — 46 GO classes from the v93
re-probe), the other interface list types, further cross-family
compositions, or the held B1 library extension. The 20,220
interface facts at the reserved lists stay holdout-only by
design, as do the 2,300 non-interface facts in the v5/v6
reserved hash slices. Token counts not computed (tokenizer file
absent on this VM, same as v4–v98).
