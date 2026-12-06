# Corpus v102 build log — DEPTH tranche 99 (IV + SR/TE, /native/interface/GigabitEthernet/ipv6)

Plan: `yang-learn/CORPUS_V102_PLAN.md` (commit 6c0bfdb8, committed
BEFORE any v102 generation). Built 2026-12-06 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v93 deferred the protocol-under-GigabitEthernet
subtrees; ospfv3 landed in v95/v96, isis in v97/v99, ip in
v100/v101 (the v98 slot went to COMPOSITION tranche 1); this
tranche takes the fourth and last deferred subtree, ipv6. RS is
deferred to v103 (the v95→v96 / v100→v101 pattern).

Generator: `gen_corpus_v102.py` (adapted from gen_corpus_v100.py;
disclosed adaptations: class supply switched to the ipv6 subtree
of the v93 re-probe, SCOPE_SUBTREE ipv6, assertions 11 classes /
10 SR/TE-eligible, holdout IP 10.100.0.1 unchanged, v102
ids/groups/origins and instance subdirs — including the
srte102/scen102 label forms — finalize base-file set extended
with the v100/v101 additions; the IV/SR/TE record builders,
per-part dev quota of 26 and the holdout-first batch order are
unchanged from v100).

Baseline (counted on disk 2026-12-06, manifest accounting):
train 119,478 / dev 5,837 / holdouts 15,319; coverage 75,111 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Probe basis (plan §1, reused — no fresh yangson probe)

- The v93 re-probe (unqualified-`interface` encoding, 736
  instances over the 368-class GigabitEthernet slice: 304 GO /
  64 NO-GO / 1 PRE_EXCLUDED) counted **ipv6 11 GO**, deferred there.
- Pre-generation confirmation count (the v102 generator's own
  class derivation, same filter as the probe, run 2026-12-06):
  **11 classes (9 range / 2 enumeration), 10 SR/TE-eligible,
  0 PRE_EXCLUDED** — exactly the probe count. The 1 ineligible
  class: ospf database-filter/all (choice ancestor +
  single-member enumeration, IV depth only).

## Batch 1 — holdout-v102 (generated FIRST)

Generator: `gen_corpus_v102.py holdout`. Reservations: interface
name 1/0/24 + holdout IP 10.100.0.1 only.

- IV 22 + SR 10 + TE 10 = **42** records, split held_out_v102
- yangson drops **0** (IV and SR/TE), prompt-overlap drops **0**
- independent verification `verify_v102_holdout.py` (fresh code:
  split field, reservation tokens, zero overlap vs prior files,
  yangson re-validation, SR/TE apply-check): **42 checked,
  0 errors** (first run clean); re-verified after the SR/TE part
  landed: **42 checked, 0 errors**

Note: `gen_corpus_v102.py`, `verify_v102_holdout.py`,
`verify_v102_iv.py`, `verify_v102_srte.py` and
`verify_v102_common.py` were written after the plan commit
6c0bfdb8 and are committed with this batch (same as v93–v101
practice); no v102 generation preceded the plan commit.

## Batch 2 — IV (`iv_gi`)

Generator: `gen_corpus_v102.py iv_gi`. All 11 classes.

- generated **89**; yangson drops **0**; prompt dedupes **0**
- final **89**: valid 49 / invalid 40; splits train 57 / dev 32
  (dev quota 26 is met by whole scenario groups — the
  group-ordered assign_splits of the established method; the
  8–9-record IV groups overshoot the quota, disclosed here)
- independent verification `verify_v102_iv.py`: **89 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE (`srte_gi`)

Generator: `gen_corpus_v102.py srte_gi`. 10 eligible classes, op
rotation set/add/unset, 4 variants per class.

- generated **80**; yangson drops **0**; prompt dedupes **0**
- final **80**: state_reconstruction 40 / typed_edit 40;
  splits train 54 / dev 26
- independent verification `verify_v102_srte.py` (incl.
  independent apply-check): **80 checked, 0 errors** (first run
  clean)

## Drops summary (whole build)

- yangson drops: 0 across all batches
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v103; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize (2026-12-06)

`gen_corpus_v102.py finalize` assembled the parts (IV 89 +
SR/TE 80) into `train_v102_additions.jsonl` (**111**) and
`dev_v102_additions.jsonl` (**58**) and wrote
`manifest_v102_addendum.json`. By family: train = IV 57, SR 27,
TE 27; dev = IV 32, SR 13, TE 13.

Strict coverage (v3_coverage.py accounting, file set = v101 set +
v102 train/dev additions): **75,118 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,118 raw = 97.5% of the
77,026-path 50% goal) — **+7 raw / flat normalized vs v101**:
seven concrete ipv6-under-Gi leaf paths are direct-evidenced for
the first time by these IV/SR/TE records, under normalized paths
already covered; the tranche is otherwise depth, not breadth.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v102 (gated in-generator; independently verified by
verify_v102_holdout.py / verify_v102_iv.py / verify_v102_srte.py,
all 0 errors). Git freeze check: the v102 commits (plan 6c0bfdb8,
batches 1d524046 / 331c68ca / 146ef3bf and this finalize) touch
only v102 files — no v1–v101 corpus file, generator, or the
scoped library was modified. (Interleaved parallel work on the
tinker-candidate-v98 snapshot — its log files — touches no
corpus files.)

Corpus totals after v102: **train 119,478 + 111 = 119,589**;
dev (incl. base) 5,837 + 58 = 5,895; holdouts 15,319 + 42
(v102) = 15,361.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified; the same absence documented for ip/ipv6
top-level trees in v92, the 64 NO-GO GigabitEthernet classes of
the v93 plan §1, the four ospfv3 multi-area-id-cost classes'
leaf-omitted SR/TE states in v95, and the isis
authentication-lan mode/options class's SR/TE after-states in
v97), VRF_DEF_MUST, NO_RENDERER for PV on the new families.
Next frontiers: RS profiles over the v102 range classes (v103),
the other interface list types, further cross-family
compositions, or the held B1 library extension. With v102 the
protocol-under-GigabitEthernet subtrees deferred in v93 are all
built (ospfv3 v95/v96, isis v97/v99, ip v100/v101, ipv6 v102).
The 20,220 interface facts at the reserved lists stay
holdout-only by design, as do the 2,300 non-interface facts in
the v5/v6 reserved hash slices. Token counts not computed
(tokenizer file absent on this VM, same as v4–v101).
