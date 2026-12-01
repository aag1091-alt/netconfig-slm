# Corpus v8 plan — BREADTH tranche 6 (PM-focused, interface-only)

Status: written 2026-11-30 BEFORE any v8 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
2026-11-30 direction: focus only on generating the dataset, do not
wait for Codex's review, keep working. No Codex gate, no training,
no publishing, $0 spend. Corpus v1–v7 files are FROZEN: no earlier
corpus file, part, manifest, holdout or combined train file is
modified. All v8 work lands as new files: `gen_corpus_v8.py`,
`corpus/parts_v8/`, `corpus/train_v8_additions.jsonl`,
`corpus/dev_v8_additions.jsonl`, `corpus/holdout_v8.jsonl`,
`corpus/BUILD_V8_LOG.md`, `corpus/manifest_v8_addendum.json`,
`verify_v8_pm.py`, `verify_v8_holdout.py`.

Method is v3/v4/v5/v6/v7's, unchanged: facts ONLY from pyang (wide
load via `gen_corpus_v4.wide_facts`, run in the repo `.venv`); the
scoped yangson library (`yang-learn/scoped-library.json`, 64
modules) stays UNMODIFIED — blocker B1 stands: Cisco-IOS-XE-bgp/-rip
are absent, so BGP/RIP stay PM-only. This tranche is PM-only by
scope: PM needs no yangson arbitration, and no new IV/SR/TE classes
are probed in this tranche (PV stays NO_RENDERER for the new
families). Every batch is verified by fresh independent checker
code (`verify_v8_*.py`), not the generator's own logic.

Baseline (re-verified 2026-11-30 by line count): corpus total
**55,126 train** (v1 1,047 + v2 371 + v3 2,782 + v4 5,213 + v5
22,419 + v6 19,732 + v7 3,562), dev additions 1,126, holdout-v3
250, holdout-v4 223, holdout-v5 307, holdout-v6 162, holdout-v7 90.
Coverage after v7 (strict, v3_coverage.py): **50,668 raw / 39,596
normalized** of 154,052 / 68,248 eligible (goal 77,026 raw = 50%;
50,668 = 65.8% of the goal).

## 1. Inventory (measured 2026-11-30, pre-generation, .venv pyang)

Wide-load constrained leaf facts: 99,491 total (unchanged from
v7). Distinct PM paths already used by v1–v7: 51,564. Remaining
(non-obsolete, unused, non-ambiguous): **48,057** — interface
45,757, non-interface 2,300.

- **Non-interface breadth remains EXHAUSTED for train**: all 2,300
  remaining non-interface facts sit in the v5 (sha256 mod 17:
  1,709) or v6 (sha256 mod 23, mod 17 != 0: 591) holdout-reserved
  hash slices. None is reused in v8.
- **Interface**: 34,795 train-eligible facts remain after
  excluding the seven reserved lists in §2 (10,962 facts stay
  excluded at those lists). The 34,795 sit in **1,841 (child
  segment, normalized path, type) groups** (same group count as
  v7's recount — the newly reserved BD-VIF facts are further
  concrete lists in those same groups), so at v5/v6/v7's rate of
  up to 2 NEW concrete lists per group this tranche yields at
  most **3,668** records. The other ~31,100 train-eligible
  interface facts are further concrete lists for those same
  groups, available to later tranches at the same
  2-per-group-per-tranche rate.
- Largest expected-yield child segments (train-eligible):
  storm-control 16,360 facts in the eligible pool before grouping
  (group-capped in generation), ip 3,956, ipv6 2,316, ospfv3
  1,971, standby 1,280, l2protocol-tunnel 1,256, service 664,
  isis 625.
- **Fresh interface list names** — never used in any prior
  train/dev/holdout/bench file, verified two ways (no PM fact
  path at the list, and zero `/interface/<name>/` occurrences in
  the full text of every prior corpus file/part, v7 files
  included): BD-VIF (1,134 remaining facts), Bundle (669),
  Embedded-Service-Engine (698), Ethernet (1,268), SM (690),
  Service-Engine (698), TwentyFiveGigabitEthernet (8), WPAN
  (669). Note: Ethernet was reserved for holdout-v7 but the v7
  holdout's 90 picks all landed at BDI under the priority cap, so
  Ethernet still has zero records in any prior file and remains
  genuinely fresh.

## 2. Reservations (fixed BEFORE any train generation)

Holdout-v8 is generated FIRST (batch 1), from reserved material
only; train generation mechanically excludes it:

- **Interface lists**: BD-VIF + Ethernet are holdout-v8-only
  (fresh per §1: 1,134 and 1,268 remaining facts respectively,
  each fact in its own (child segment, normalized fact, type)
  group). FiveGigabitEthernet + TwoGigabitEthernet stay excluded
  from train (holdout-v5 lists), TwentyFiveGigE + HundredGigE
  stay excluded (holdout-v6 lists), and BDI stays excluded
  (holdout-v7 list). Train therefore uses none of the seven
  lists. The other fresh names (Bundle, Embedded-Service-Engine,
  SM, Service-Engine, TwentyFiveGigabitEthernet, WPAN) are NOT
  reserved in v8 and stay train-eligible like any other list.
- The ambiguous-schema path excluded in v5/v6/v7 stays excluded:
  `/native/interface/ATM-subinterface/ATM/load-interval` (two
  conflicting leaf definitions).
- Holdout-v8 is PM-only and interface-only (no non-interface
  analogue: non-interface train breadth is exhausted and its
  remaining facts already sit in the v5/v6 reserved slices, which
  are not reused). Sizing follows v5/v6/v7's interface component
  (90 total), split evenly across the two reserved lists so both
  are represented (v7's single priority pool let one list take
  all 90): per list, 1 new concrete path per (child segment,
  normalized fact, type) group, capped at 45 by priority order.
- Holdout-v8 is verified zero prompt overlap against every
  v1–v7 train/dev file, holdout-v3/v4/v5/v6/v7, bench v1 and test,
  in the generator AND by independent checker code, before it is
  committed.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v8** — PM from reserved lists only (§2).
2. **PM breadth** — the tranche (interface only):
   - Grouped by (child segment, normalized transparent path,
     type); up to **2 NEW concrete lists** per group (paths used
     by v1–v7 excluded, all seven reserved lists excluded), same
     preference order as v5/v6/v7 (train lists first, then hash
     rotation filler).
   - Expected ≈3,668 records (the §1 group arithmetic; the build
     log reports the counted result).
3. **Finalize** — additions assembly, manifest_v8_addendum with
   strict coverage before/after (same file-set convention as v7
   finalize — v7 set + v8 train/dev additions),
   BUILD_V8_LOG completion, git freeze check on v1–v7 files.

Every batch: generate → prompt dedupe against ALL prior
splits/parts/holdouts → independent verification (fresh checker
per batch) → BUILD_V8_LOG.md entry → commit, direct to main. No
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
  in BUILD_V8_LOG.md and are skipped, never stalled on.
