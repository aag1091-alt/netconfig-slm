# Corpus v7 plan — BREADTH tranche 5 (PM-focused, interface-only)

Status: written 2026-11-30 BEFORE any v7 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
2026-11-30 direction: focus only on generating the dataset, do not
wait for Codex's review, keep working. No Codex gate, no training,
no publishing, $0 spend. Corpus v1–v6 files are FROZEN: no earlier
corpus file, part, manifest, holdout or combined train file is
modified. All v7 work lands as new files: `gen_corpus_v7.py`,
`corpus/parts_v7/`, `corpus/train_v7_additions.jsonl`,
`corpus/dev_v7_additions.jsonl`, `corpus/holdout_v7.jsonl`,
`corpus/BUILD_V7_LOG.md`, `corpus/manifest_v7_addendum.json`,
`verify_v7_pm.py`, `verify_v7_holdout.py`.

Method is v3/v4/v5/v6's, unchanged: facts ONLY from pyang (wide
load via `gen_corpus_v4.wide_facts`, run in the repo `.venv`); the
scoped yangson library (`yang-learn/scoped-library.json`, 64
modules) stays UNMODIFIED — blocker B1 stands: Cisco-IOS-XE-bgp/-rip
are absent, so BGP/RIP stay PM-only. This tranche is PM-only by
scope: PM needs no yangson arbitration, and no new IV/SR/TE classes
are probed in this tranche (PV stays NO_RENDERER for the new
families). Every batch is verified by fresh independent checker
code (`verify_v7_*.py`), not the generator's own logic.

Baseline (re-verified 2026-11-30 by line count): corpus total
**51,564 train** (v1 1,047 + v2 371 + v3 2,782 + v4 5,213 + v5
22,419 + v6 19,732), dev additions 966, holdout-v3 250,
holdout-v4 223, holdout-v5 307, holdout-v6 162. Coverage after v6
(strict, v3_coverage.py): **46,951 raw / 39,596 normalized** of
154,052 / 68,248 eligible (goal 77,026 raw = 50%; 46,951 = 60.9%
of the goal).

## 1. Inventory (measured 2026-11-30, pre-generation, .venv pyang)

Wide-load constrained leaf facts: 99,491 total (unchanged from
v6). Distinct PM paths already used by v1–v6 (all train/dev files,
parts_v4/v5/v6, holdout-v3/v4/v5/v6, bench/test, root
held_out/records): 47,752. Remaining: **51,869** — interface
49,569, non-interface 2,300.

- **Non-interface breadth is EXHAUSTED for train**: all 2,300
  remaining non-interface facts sit in the v5 (sha256 mod 17) or
  v6 (sha256 mod 23, mod 17 != 0) holdout-reserved hash slices —
  v6 took every train-eligible non-interface fact. None of the
  2,300 is reused in v7 (they stay reserved-slice material).
- **Interface**: 42,460 train-eligible facts remain after
  excluding the four prior reserved lists (FiveGigabitEthernet
  1,702 + TwoGigabitEthernet 1,808 + TwentyFiveGigE 1,846 +
  HundredGigE 1,753 = 7,109 facts stay excluded). The 42,460 sit
  in **1,875 (child segment, normalized path, type) groups**, so
  at v5/v6's rate of up to 2 NEW concrete lists per group this
  tranche yields at most **3,725** records. The other ~38,700
  train-eligible interface facts are further concrete lists for
  those same groups, available to later tranches at the same
  2-per-group-per-tranche rate. (v6's log estimated ~49,900
  interface facts remaining; the measured 49,569 differs by the
  holdout-v6 interface picks and PM paths in bench/test/root
  files that the v7 used-set also excludes.)
- Largest expected-yield child segments: storm-control 818,
  ip 510, ospfv3 438, ipv6 316, service 200, isis 192,
  ethernet 112, plim 98, switchport-config 98.
- **Fresh interface list names** — never used in any prior
  train/dev/holdout/bench file, verified two ways (no PM fact
  path at the list, and zero `/interface/<name>/` occurrences in
  the full text of every prior corpus file/part): BD-VIF, BDI,
  Bundle, Embedded-Service-Engine, Ethernet, SM, Service-Engine,
  TwentyFiveGigabitEthernet, WPAN (9 names).

## 2. Reservations (fixed BEFORE any train generation)

Holdout-v7 is generated FIRST (batch 1), from reserved material
only; train generation mechanically excludes it:

- **Interface lists**: BDI + Ethernet are holdout-v7-only (fresh
  per §1: 1,541 and 1,268 remaining facts respectively, each in
  its own (child segment, normalized fact, type) groups).
  FiveGigabitEthernet + TwoGigabitEthernet stay excluded from
  train (holdout-v5 lists, NOT reused for holdout-v7), and
  TwentyFiveGigE + HundredGigE stay excluded from train
  (holdout-v6 lists, NOT reused). Train therefore uses none of
  the six lists. The other seven fresh names (BD-VIF, Bundle,
  Embedded-Service-Engine, SM, Service-Engine,
  TwentyFiveGigabitEthernet, WPAN) are NOT reserved in v7 and
  stay train-eligible like any other list.
- The ambiguous-schema path excluded in v5/v6 stays excluded:
  `/native/interface/ATM-subinterface/ATM/load-interval` (two
  conflicting leaf definitions).
- Holdout-v7 is PM-only and interface-only (v5/v6's non-interface
  holdout component has no v7 analogue: non-interface train
  breadth is exhausted and its remaining facts already sit in
  the v5/v6 reserved slices, which are not reused). Sizing
  follows v5/v6's interface component: 1 new concrete path per
  (child segment, normalized fact, type) group at the reserved
  lists, capped at 90 by priority order.
- Holdout-v7 is verified zero prompt overlap against every
  v1–v6 train/dev file, holdout-v3/v4/v5/v6, bench v1 and test,
  in the generator AND by independent checker code, before it is
  committed.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v7** — PM from reserved lists only (§2).
2. **PM breadth** — the tranche (interface only):
   - Grouped by (child segment, normalized transparent path,
     type); up to **2 NEW concrete lists** per group (paths used
     by v1–v6 excluded, all six reserved lists excluded), same
     preference order as v5/v6 (train lists first, then hash
     rotation filler).
   - Expected ≈3,725 records (the §1 group arithmetic; the build
     log reports the counted result).
3. **Finalize** — additions assembly, manifest_v7_addendum with
   strict coverage before/after (same file-set convention as v6
   finalize — v6 set + v7 train/dev additions),
   BUILD_V7_LOG completion, git freeze check on v1–v6 files.

Every batch: generate → prompt dedupe against ALL prior
splits/parts/holdouts → independent verification (fresh checker
per batch) → BUILD_V7_LOG.md entry → commit, direct to main. No
"Co-Authored-By: Muse" trailer on any commit.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: Cisco-IOS-XE-bgp / Cisco-IOS-XE-rip absent from
  the scoped yangson library → no BGP/RIP instance arbitration;
  BGP/RIP proceed PM-only. Library extension NOT done (requires
  re-validating all prior verdicts — a parent/Avinash decision).
- **VRF_DEF_MUST**: VRF static routes need a full /native/vrf
  definition subtree in-state; out of scope, unchanged.
- **NO_RENDERER**: no deterministic CLI renderer for the new
  families → PV skipped for them, unchanged.
- Subtrees whose shapes fail during generation get a reason code
  in BUILD_V7_LOG.md and are skipped, never stalled on.
