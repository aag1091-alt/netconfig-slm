# Corpus v12 plan — BREADTH tranche 10 (PM-focused, interface-only)

Status: written 2026-12-01 BEFORE any v12 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
2026-11-30 direction: focus only on generating the dataset, do not
wait for Codex's review, keep working. No Codex gate, no training,
no publishing, $0 spend. Corpus v1–v11 files are FROZEN: no earlier
corpus file, part, manifest, holdout or combined train file is
modified. All v12 work lands as new files: `gen_corpus_v12.py`,
`corpus/parts_v12/`, `corpus/train_v12_additions.jsonl`,
`corpus/dev_v12_additions.jsonl`, `corpus/holdout_v12.jsonl`,
`corpus/BUILD_V12_LOG.md`, `corpus/manifest_v12_addendum.json`,
`verify_v12_pm.py`, `verify_v12_holdout.py`.

Method is v3/v4/v5/v6/v7/v8/v9/v10/v11's, unchanged: facts ONLY from
pyang (wide load via `gen_corpus_v4.wide_facts`, run in the repo
`.venv`); the scoped yangson library
(`yang-learn/scoped-library.json`, 64 modules) stays UNMODIFIED —
blocker B1 stands: Cisco-IOS-XE-bgp/-rip are absent, so BGP/RIP
stay PM-only. This tranche is PM-only by scope: PM needs no
yangson arbitration, and no new IV/SR/TE classes are probed in
this tranche (PV stays NO_RENDERER for the new families). Every
batch is verified by fresh independent checker code
(`verify_v12_*.py`), not the generator's own logic.

Baseline (re-verified 2026-12-01 by line count): corpus total
**67,067 train** (v1 1,047 + v2 371 + v3 2,782 + v4 5,213 + v5
22,419 + v6 19,732 + v7 3,562 + v8 3,508 + v9 3,283 + v10 2,833 +
v11 2,317), dev (incl. base) 1,766, holdout-v3 250, holdout-v4 223,
holdout-v5 307, holdout-v6 162, holdout-v7 90, holdout-v8 90,
holdout-v9 90, holdout-v10 90, holdout-v11 90.
Coverage after v11 (strict, v3_coverage.py): **63,237 raw /
39,596 normalized** of 154,052 / 68,248 eligible (goal 77,026
raw = 50%; 63,237 = 82.1% of the goal).

## 1. Inventory (measured 2026-12-01, pre-generation, .venv pyang)

Wide-load constrained leaf facts: 99,491 total (unchanged from
v11). Distinct PM paths already used by v1–v11: 64,505.
Remaining (non-obsolete, unused, non-ambiguous): **35,116** —
interface 32,816, non-interface 2,300.

- **Non-interface breadth remains EXHAUSTED for train**: all
  2,300 remaining non-interface facts sit in the v5 (sha256 mod
  17) or v6 (sha256 mod 23, mod 17 != 0) holdout-reserved hash
  slices. None is reused in v12.
- **Interface**: 18,137 train-eligible facts remain after
  excluding the thirteen reserved lists in §2. The 18,137 sit in
  **1,040 (child segment, normalized path, type) groups**, so at
  v5–v11's rate of up to 2 NEW concrete lists per group this
  tranche yields at most **1,786** records (the exact group
  arithmetic, matching the v11 build log's prediction).
  Reserving the two lists in §2 removes their 1,249 facts from
  the candidate pool (eligible 16,888) but they share their
  groups with other lists, so the expected yield stays 1,786 —
  the build log reports the counted result. The other ~16,300
  train-eligible interface facts are further concrete lists for
  those same groups, available to later tranches at the same
  2-per-group-per-tranche rate.
- Largest train-eligible child segments (after the §2
  reservations): storm-control 10,634, ip 1,831, ipv6 1,046,
  standby 832, l2protocol-tunnel 780, redundancy 364 (group-capped
  in generation).
- **No completely fresh interface list remains** (true since
  v11). Every list with enough remaining facts for a 45-record
  holdout component already has some PM paths used by earlier
  files. The two least-used such lists, measured by prior PM-path
  count, are L2LISP (65 prior PM paths; 614 remaining facts, 614
  groups) and Async (67 prior PM paths; 635 remaining facts, 635
  groups). They are reserved in §2; holdout-v12 uses only PM
  paths never used before, gated zero-overlap in the generator
  and by independent verification, exactly as in v5–v11. As in
  v11, the holdout remains prompt- and path-disjoint from all
  training material, but its two list names have appeared in
  earlier PM records for other paths. (The v11 plan note recorded
  that Avinash's pick among holdout options would govern v12+;
  no pick is on record in the repo or goal guide, so this tranche
  follows the same least-used-list rule v11 used, disclosed here
  rather than stalling generation per his Nov 30 direction.)

## 2. Reservations (fixed BEFORE any train generation)

Holdout-v12 is generated FIRST (batch 1), from reserved material
only; train generation mechanically excludes it:

- **Interface lists**: L2LISP + Async are holdout-v12-only
  (least-used per §1: 614 and 635 remaining facts, each fact in
  its own (child segment, normalized fact, type) group).
  FiveGigabitEthernet + TwoGigabitEthernet stay excluded from
  train (holdout-v5 lists), TwentyFiveGigE + HundredGigE stay
  excluded (holdout-v6 lists), BDI stays excluded (holdout-v7
  list), BD-VIF + Ethernet stay excluded (holdout-v8 lists),
  Bundle + WPAN stay excluded (holdout-v9 lists),
  Embedded-Service-Engine + Service-Engine stay excluded
  (holdout-v10 lists), and Virtual-WPAN + AppNav-Compress stay
  excluded (holdout-v11 lists). Train therefore uses none of
  the fifteen lists.
- The ambiguous-schema path excluded in v5–v11 stays excluded:
  `/native/interface/ATM-subinterface/ATM/load-interval`
  (two conflicting leaf definitions).
- Holdout-v12 is PM-only and interface-only (no non-interface
  analogue: non-interface train breadth is exhausted and its
  remaining facts already sit in the v5/v6 reserved slices,
  which are not reused). Sizing follows v8/v9/v10/v11's split
  scheme (90 total), split evenly across the two reserved lists
  so both are represented: per list, 1 new concrete path per
  (child segment, normalized fact, type) group, capped at 45 by
  priority order.
- Holdout-v12 is verified zero prompt overlap against every
  v1–v11 train/dev file, holdout-v3/v4/v5/v6/v7/v8/v9/v10/v11,
  bench v1 and test, in the generator AND by independent
  checker code, before it is committed.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v12** — PM from reserved lists only (§2).
2. **PM breadth** — the tranche (interface only):
   - Grouped by (child segment, normalized transparent path,
     type); up to **2 NEW concrete lists** per group (paths used
     by v1–v11 excluded, all fifteen reserved lists excluded),
     same preference order as v5–v11 (train lists first, then
     hash rotation filler).
   - Expected 1,786 records (the §1 group arithmetic; the build
     log reports the counted result).
3. **Finalize** — additions assembly, manifest_v12_addendum with
   strict coverage before/after (same file-set convention as
   v11 finalize — v11 set + v12 train/dev additions),
   BUILD_V12_LOG completion, git freeze check on v1–v11 files.

Every batch: generate → prompt dedupe against ALL prior
splits/parts/holdouts → independent verification (fresh checker
per batch) → BUILD_V12_LOG.md entry → commit, direct to main. No
"Co-Authored-By: Muse" trailer on any commit.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: Cisco-IOS-XE-bgp / Cisco-IOS-XE-rip absent
  from the scoped yangson library → no BGP/RIP instance
  arbitration; BGP/RIP proceed PM-only. Library extension NOT
  done (requires re-validating all prior verdicts — a
  parent/Avinash decision).
- **VRF_DEF_MUST**: VRF static routes need a full /native/vrf
  definition subtree in-state; out of scope, unchanged.
- **NO_RENDERER**: no deterministic CLI renderer for the new
  families → PV skipped for them, unchanged.
- Subtrees whose shapes fail during generation get a reason
  code in BUILD_V12_LOG.md and are skipped, never stalled on.
