# Corpus v101 build log — DEPTH tranche 98 (RS, ip-under-GigabitEthernet profiles)

Plan: `yang-learn/CORPUS_V101_PLAN.md` (commit 96f98083, committed
BEFORE any v101 generation). Built 2026-12-06 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v100 supplied IV/SR/TE depth over the 35
ip-under-GigabitEthernet GO classes and deferred RS to this
tranche (the v95→v96 / v97→v99 pattern); the v98 slot in that
sequence was taken by COMPOSITION tranche 1, here RS lands as v101.

Generator: `gen_corpus_v101.py` (adapted from gen_corpus_v99.py;
disclosed adaptations: class supply switched to the v100
`classes()` table — ip subtree only, holdout profiles
P325/P326, train profiles P319–P324, v101 ids/groups/origins,
finalize base-file set extended with the v99/v100 additions;
the RS record builder, predicate question builders, per-part dev
quota of 24 and the holdout-first batch order are unchanged from
v99. One disclosed generator fix before any record was written:
a packet-size multiple-of-8 question value of 123 lay below the
leaf's 576 minimum; corrected to 624 so every question value lies
inside its leaf's base schema range, per plan §1.)

Baseline (counted on disk 2026-12-06, manifest accounting):
train 119,143 / dev 5,812 / holdouts 15,199; coverage 75,111 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Probe basis (plan §1, reused — no fresh yangson probe)

- RS verdicts are profile predicates over pyang facts, not yangson
  arbitrations (the v23–v99 RS precedent): the base ranges come
  from the v100 `classes()` table, itself derived from the v93
  re-probe (unqualified-`interface` encoding, 736 instances over
  the 368-class GigabitEthernet slice: 304 GO / 64 NO-GO /
  1 PRE_EXCLUDED; ip 35 GO, deferred in v93, built in v100).
- Pre-generation confirmation count (the v100 generator's own
  class derivation, same filter as the probe, run 2026-12-06):
  **35 classes (35 range / 0 enumeration)** — exactly the probe
  count. RS targets range classes only; 24 of the 35 are used as
  24 leaf-disjoint train rules (the standard 6×4 shape); the
  remaining 11 keep v100 IV/SR/TE depth only.

## Batch 1 — holdout-v101 (generated FIRST)

Generator: `gen_corpus_v101.py holdout`. Reservations: profiles
P325/P326 only; their ids never appear in train/dev (asserted
in-generator).

- RS **120** records, split held_out_v101
- prompt-overlap drops **0**
- independent verification `verify_v101_holdout.py` (fresh code:
  split field, reservation profiles, zero overlap vs prior files,
  verdict re-evaluation from prompt text): **120 checked,
  0 errors** (first run clean)

Note: `gen_corpus_v101.py`, `verify_v101_holdout.py`,
`verify_v101_rs.py` and `verify_v101_common.py` were written after
the plan commit 96f98083 and are committed with this batch (same
as v20–v100 practice); no v101 generation preceded the plan commit.

## Batch 2 — RS (`rs_gi`)

Generator: `gen_corpus_v101.py rs_gi`. Profiles P319–P324, 24
leaf-disjoint rules over 24 of the 35 v100 range classes.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts allowed 231
  / not_allowed 129
- independent verification `verify_v101_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: n/a (RS records are profile predicates, not
  yangson arbitrations — the v23–v99 RS precedent)
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- IV / SR / TE / PM / PV: not generated in this tranche — RS
  only; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize (2026-12-06)

`gen_corpus_v101.py finalize` assembled the RS part (360) into
`train_v101_additions.jsonl` (**335**) and
`dev_v101_additions.jsonl` (**25**) and wrote
`manifest_v101_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v100 set +
v101 train/dev additions): **75,111 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,111 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v100**, the usual depth
pattern: every ip-under-Gi leaf in scope was already
direct-evidenced by the v5–v21 interface PM breadth and the v100
IV/SR/TE depth, so this tranche adds RS depth, not new paths.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v101 (gated in-generator; independently verified by
verify_v101_holdout.py / verify_v101_rs.py, all 0 errors). Git
freeze check: the v101 commits (plan 96f98083, batches 0f20b751 /
8feaf154 and this finalize) touch only v101 files — no v1–v100
corpus file, generator, or the scoped library was modified.
(Interleaved parallel work on the tinker-candidate-v98 snapshot
— its log files — touches no corpus files.)

Corpus totals after v101: **train 119,143 + 335 = 119,478**;
dev (incl. base) 5,812 + 25 = 5,837; holdouts 15,199 + 120
(v101) = 15,319.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified; the same absence documented for ip/ipv6
top-level trees in v92, the 64 NO-GO GigabitEthernet classes of
the v93 plan §1, the four ospfv3 multi-area-id-cost classes'
leaf-omitted SR/TE states in v95, and the isis
authentication-lan mode/options class's SR/TE after-states in
v97), VRF_DEF_MUST, NO_RENDERER for PV on the new families.
Next frontiers: the last deferred protocol-under-Gi subtree
(ipv6 — 11 GO classes from the v93 re-probe), the other
interface list types, further cross-family compositions, or
the held B1 library extension. The 20,220 interface facts at
the reserved lists stay holdout-only by design, as do the 2,300
non-interface facts in the v5/v6 reserved hash slices. Token
counts not computed (tokenizer file absent on this VM, same as
v4–v100).
