# Corpus v100 build log — DEPTH tranche 97 (IV + SR/TE, /native/interface/GigabitEthernet/ip)

Plan: `yang-learn/CORPUS_V100_PLAN.md` (commit deced3b0, committed
BEFORE any v100 generation). Built 2026-12-06 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v93 deferred the protocol-under-GigabitEthernet
subtrees; ospfv3 landed in v95/v96, isis in v97/v99 (the v98 slot
went to COMPOSITION tranche 1); this tranche takes the third
deferred subtree, ip. RS is deferred to v101 (the v95→v96
pattern).

Generator: `gen_corpus_v100.py` (adapted from gen_corpus_v97.py;
disclosed adaptations: class supply switched to the ip subtree
of the v93 re-probe, SCOPE_SUBTREE ip, assertions 35 classes /
27 SR/TE-eligible, holdout IP 10.100.0.1, v100 ids/groups/origins
and instance subdirs — including the srte100/scen100 label forms —
finalize base-file set extended with the v97/v98/v99 additions;
the IV/SR/TE record builders, per-part dev quota of 26 and the
holdout-first batch order are unchanged from v97).

Baseline (counted on disk 2026-12-06, manifest accounting):
train 118,667 / dev 5,759 / holdouts 15,075; coverage 75,111 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Probe basis (plan §1, reused — no fresh yangson probe)

- The v93 re-probe (unqualified-`interface` encoding, 736
  instances over the 368-class GigabitEthernet slice: 304 GO /
  64 NO-GO / 1 PRE_EXCLUDED) counted **ip 35 GO**, deferred there.
- Pre-generation confirmation count (the v100 generator's own
  class derivation, same filter as the probe, run 2026-12-06):
  **35 classes (35 range / 0 enumeration), 27 SR/TE-eligible,
  0 PRE_EXCLUDED** — exactly the probe count. The 8 ineligible
  classes: 6 choice-ancestor igmp helper-address/mroute-proxy
  interface-name classes, the router-ospf message-digest-key id
  key-target class, and the router-ospf ttl-security hops
  choice-ancestor class (IV depth only).

## Batch 1 — holdout-v100 (generated FIRST)

Generator: `gen_corpus_v100.py holdout`. Reservations: interface
name 1/0/24 + holdout IP 10.100.0.1 only.

- IV 70 + SR 27 + TE 27 = **124** records, split held_out_v100
- yangson drops **0** (IV and SR/TE), prompt-overlap drops **0**
- independent verification `verify_v100_holdout.py` (fresh code:
  split field, reservation tokens, zero overlap vs prior files,
  yangson re-validation, SR/TE apply-check): **124 checked,
  0 errors** (first run clean); re-verified after the IV part
  landed: **124 checked, 0 errors**

Note: `gen_corpus_v100.py`, `verify_v100_holdout.py`,
`verify_v100_iv.py`, `verify_v100_srte.py` and
`verify_v100_common.py` were written after the plan commit
deced3b0 and are committed with this batch (same as v93–v99
practice); no v100 generation preceded the plan commit. One
disclosed regeneration: the first holdout run carried three
internal label strings inherited verbatim from the v97 generator
(instance subdir `srte97_holdout`, scenario groups `scen97` /
`hscen97`); the labels were corrected to the v100 forms and the
holdout was regenerated BEFORE any train part was generated —
identical 124 records, 0 drops, re-verified clean; the discarded
first run was never committed.

## Batch 2 — IV (`iv_gi`)

Generator: `gen_corpus_v100.py iv_gi`. All 35 classes.

- generated **313**; yangson drops **0**; prompt dedupes **0**
- final **313**: valid 173 / invalid 140; splits train 286 / dev 27
- independent verification `verify_v100_iv.py`: **313 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE (`srte_gi`)

Generator: `gen_corpus_v100.py srte_gi`. 27 eligible classes, op
rotation set/add/unset, 4 variants per class.

- generated **216**; yangson drops **0**; prompt dedupes **0**
- final **216**: state_reconstruction 108 / typed_edit 108;
  splits train 190 / dev 26
- independent verification `verify_v100_srte.py` (incl.
  independent apply-check): **216 checked, 0 errors** (first
  run clean)
- Note: unlike the v95 ospfv3 build, the router-ospf
  multi-area-id-cost/delay classes arbitrated cleanly here —
  no leaf-omitted-state drops arose in this subtree.

## Drops summary (whole build)

- yangson drops: 0 across all batches
- prompt-collision dedupes: 0 across all batches
- relabels: 0; padding: none
- RS / PM / PV: not generated in this tranche — RS deferred to
  v101; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize (2026-12-06)

`gen_corpus_v100.py finalize` assembled the parts (IV 313 +
SR/TE 216) into `train_v100_additions.jsonl` (**476**) and
`dev_v100_additions.jsonl` (**53**) and wrote
`manifest_v100_addendum.json`. By family: train = IV 286, SR 95,
TE 95; dev = IV 27, SR 13, TE 13.

Strict coverage (v3_coverage.py accounting, file set = v99 set +
v100 train/dev additions): **75,111 raw / 39,775 normalized**
(of 154,052 / 68,248 eligible; 75,111 raw = 97.5% of the
77,026-path 50% goal) — **flat vs v99**, the usual depth
pattern: every ip-under-Gi leaf in scope was already
direct-evidenced by the v5–v21 interface PM breadth, so this
tranche adds IV/SR/TE depth, not new paths.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v100 (gated in-generator; independently verified by
verify_v100_holdout.py / verify_v100_iv.py / verify_v100_srte.py,
all 0 errors). Git freeze check: the v100 commits (plan
deced3b0, batches cbd68280 / 5897089e / e05a710b and this
finalize) touch only v100 files — no v1–v99 corpus file,
generator, or the scoped library was modified. (Interleaved
parallel work on the tinker-candidate-v98 snapshot — its log
files — touches no corpus files.)

Corpus totals after v100: **train 118,667 + 476 = 119,143**
(crosses 119k); dev (incl. base) 5,759 + 53 = 5,812; holdouts
15,075 + 124 (v100) = 15,199.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified; the same absence documented for ip/ipv6
top-level trees in v92 and the 64 NO-GO GigabitEthernet classes
of the v93 plan §1), VRF_DEF_MUST, NO_RENDERER for PV on the new
families. Next frontiers: RS profiles over the v100 range
classes (v101), then the last deferred protocol-under-Gi
subtree (ipv6 — 11 GO classes from the v93 re-probe), the other
interface list types, further cross-family compositions, or
the held B1 library extension. The 20,220 interface facts at
the reserved lists stay holdout-only by design, as do the 2,300
non-interface facts in the v5/v6 reserved hash slices. Token
counts not computed (tokenizer file absent on this VM, same as
v4–v99).
