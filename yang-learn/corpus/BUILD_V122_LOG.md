# Corpus v122 build log — DEPTH tranche 119 (IV + SR/TE, /native/interface/FortyGigabitEthernet/ipv6)

Plan: `yang-learn/CORPUS_V122_PLAN.md` (commit ae0a7dda, committed
BEFORE any v122 generation). Built 2026-12-06 by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation
runs freely; the ONLY thing held is model TRAINING ($0 spend, no
paid jobs, no Hugging Face publishing). Codex acts as
coordinator/reviewer on the Muse Board; generation never waits
on the board. v114 deferred the protocol-under-FortyGigabitEthernet
subtrees; ospfv3 landed in v116/v117, isis in v118/v119, ip in
v120/v121; this tranche takes the fourth and last deferred
subtree, ipv6. RS is deferred to v123 (the v120→v121 pattern).

Generator: `gen_corpus_v122.py` (adapted from gen_corpus_v112.py;
disclosed adaptations: TenGigabitEthernet → FortyGigabitEthernet
in all paths, v112 → v122, tranche 109 → 119, holdout IP
10.112.0.1 → 10.122.0.1, probe references v104 → v114 (366
candidates, 303 GO / 63 NO-GO / 1 PRE_EXCLUDED), frozen range
v1–v111 → v1–v121, RS deferral v113 → v123, finalize base-file
set extended with the v112–v121 additions, part names
iv_tipv6/srte_tipv6 → iv_fipv6/srte_fipv6, v112 ids/groups/origins).
The class derivation was run pre-generation as a confirmation
count on 2026-12-06: exactly 11 classes (9 range / 2 enumeration),
10 SR/TE-eligible, 0 PRE_EXCLUDED — matching the v114 probe and
the v112 TenGigabitEthernet set; the generator asserts 11 / 10.
The NO_GO set after the list-type rename equals the v120
FortyGigabitEthernet NO_GO set exactly (63/63, verified
2026-12-06).

Baseline (counted on disk 2026-12-06, manifest accounting):
train 130,448 / dev 6,632 / holdouts 18,531; coverage 75,125 raw
/ 39,775 normalized (97.5% of the 77,026 goal).

## Batch 1 — holdout-v122 (generated FIRST)

Generator: `gen_corpus_v122.py holdout`. Reservations: interface
name 1/0/24 + holdout IP 10.122.0.1 only.

- generated **42**: IV 22 + SR 10 + TE 10
- yangson drops **0**; prompt-overlap drops **0**
- final **42**: IV 22 / SR 10 / TE 10, split held_out_v122 —
  exactly the v112 holdout shape (42)
- independent verification `verify_v122_holdout.py`: **42
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v122.py`, `verify_v122_holdout.py`,
`verify_v122_iv.py`, `verify_v122_srte.py` and
`verify_v122_common.py` were written after the plan commit
ae0a7dda and are committed with this batch (same as v20–v121
practice); no v122 generation preceded the plan commit.

## Batch 2 — IV (`iv_fipv6`)

Generator: `gen_corpus_v122.py iv_fipv6`. All 11 classes.

- generated **89**; yangson drops **0**; prompt dedupes **0**
- final **89**: valid 49 / invalid 40; splits train 62 / dev 27
  (dev quota 26 is met by whole scenario groups — the
  group-ordered assign_splits of the established method; the
  8–9-record IV groups overshoot the quota, disclosed here;
  v112's identical class set realized the identical split)
- independent verification `verify_v122_iv.py`: **89 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **42 checked, 0 errors**
