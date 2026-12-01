# Corpus v9 plan — BREADTH tranche 7 (PM-focused, interface-only)

Status: written 2026-11-30 BEFORE any v9 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
2026-11-30 direction: focus only on generating the dataset, do not
wait for Codex's review, keep working. No Codex gate, no training,
no publishing, $0 spend. Corpus v1–v8 files are FROZEN: no earlier
corpus file, part, manifest, holdout or combined train file is
modified. All v9 work lands as new files: `gen_corpus_v9.py`,
`corpus/parts_v9/`, `corpus/train_v9_additions.jsonl`,
`corpus/dev_v9_additions.jsonl`, `corpus/holdout_v9.jsonl`,
`corpus/BUILD_V9_LOG.md`, `corpus/manifest_v9_addendum.json`,
`verify_v9_pm.py`, `verify_v9_holdout.py`.

Method is v3/v4/v5/v6/v7/v8's, unchanged: facts ONLY from pyang
(wide load via `gen_corpus_v4.wide_facts`, run in the repo `.venv`);
the scoped yangson library (`yang-learn/scoped-library.json`, 64
modules) stays UNMODIFIED — blocker B1 stands: Cisco-IOS-XE-bgp/-rip
are absent, so BGP/RIP stay PM-only. This tranche is PM-only by
scope: PM needs no yangson arbitration, and no new IV/SR/TE classes
are probed in this tranche (PV stays NO_RENDERER for the new
families). Every batch is verified by fresh independent checker
code (`verify_v9_*.py`), not the generator's own logic.

Baseline (re-verified 2026-11-30 by line count): corpus total
**58,634 train** (v1 1,047 + v2 371 + v3 2,782 + v4 5,213 + v5
22,419 + v6 19,732 + v7 3,562 + v8 3,508), dev (incl. base) 1,286,
holdout-v3 250, holdout-v4 223, holdout-v5 307, holdout-v6 162,
holdout-v7 90, holdout-v8 90.
Coverage after v8 (strict, v3_coverage.py): **54,330 raw / 39,596
normalized** of 154,052 / 68,248 eligible (goal 77,026 raw = 50%;
54,330 = 70.5% of the goal).

## 1. Inventory (measured 2026-11-30, pre-generation, .venv pyang)

Wide-load constrained leaf facts: 99,491 total (unchanged from
v8). Distinct PM paths already used by v1–v8: 55,322. Remaining
(non-obsolete, unused, non-ambiguous): **44,299** — interface
41,999, non-interface 2,300.

- **Non-interface breadth remains EXHAUSTED for train**: all 2,300
  remaining non-interface facts sit in the v5 (sha256 mod 17:
  1,709) or v6 (sha256 mod 23, mod 17 != 0: 591) holdout-reserved
  hash slices. None is reused in v9.
- **Interface**: 31,127 train-eligible facts remain after
  excluding the seven reserved lists in §2 (10,872 facts stay
  excluded at those lists). The 31,127 sit in **1,754 (child
  segment, normalized path, type) groups**, so at v5/v6/v7/v8's
  rate of up to 2 NEW concrete lists per group this tranche yields
  at most **3,443** records (the exact group arithmetic; reserving
  the two fresh lists in §2 removes their 1,338 facts from the
  candidate pool but they share their groups with other lists, so
  the expected yield stays ≈3,443 — the build log reports the
  counted result). The other ~27,700 train-eligible interface
  facts are further concrete lists for those same groups,
  available to later tranches at the same 2-per-group-per-tranche
  rate.
- Largest expected-yield child segments (train-eligible):
  storm-control, ip, ipv6, ospfv3, standby, l2protocol-tunnel,
  service, isis (same profile as v7/v8 — group-capped in
  generation).
- **Fresh interface list names** — never used in any prior
  train/dev/holdout/bench file, verified two ways (no PM fact
  path at the list, and zero `/interface/<name>/` occurrences in
  the full text of every prior corpus file/part, v8 files
  included): Bundle (669 remaining facts, 669 groups),
  Embedded-Service-Engine (698, 698), Service-Engine (698, 698),
  WPAN (669, 669). SM (689 facts) has exactly 1 prior PM path and
  a handful of full-text occurrences, so it is NOT fresh and is
  not reserved. TwentyFiveGigabitEthernet has only 8 remaining
  facts — too small for a 45-record holdout component.

## 2. Reservations (fixed BEFORE any train generation)

Holdout-v9 is generated FIRST (batch 1), from reserved material
only; train generation mechanically excludes it:

- **Interface lists**: Bundle + WPAN are holdout-v9-only (fresh
  per §1: 669 remaining facts each, each fact in its own (child
  segment, normalized fact, type) group). FiveGigabitEthernet +
  TwoGigabitEthernet stay excluded from train (holdout-v5 lists),
  TwentyFiveGigE + HundredGigE stay excluded (holdout-v6 lists),
  BDI stays excluded (holdout-v7 list), and BD-VIF + Ethernet stay
  excluded (holdout-v8 lists). Train therefore uses none of the
  nine lists. The other fresh names (Embedded-Service-Engine,
  Service-Engine) are NOT reserved in v9 and stay train-eligible
  like any other list (they are the natural holdout-v10
  candidates).
- The ambiguous-schema path excluded in v5/v6/v7/v8 stays
  excluded: `/native/interface/ATM-subinterface/ATM/load-interval`
  (two conflicting leaf definitions).
- Holdout-v9 is PM-only and interface-only (no non-interface
  analogue: non-interface train breadth is exhausted and its
  remaining facts already sit in the v5/v6 reserved slices, which
  are not reused). Sizing follows v8's split scheme (90 total),
  split evenly across the two reserved lists so both are
  represented: per list, 1 new concrete path per (child segment,
  normalized fact, type) group, capped at 45 by priority order.
- Holdout-v9 is verified zero prompt overlap against every
  v1–v8 train/dev file, holdout-v3/v4/v5/v6/v7/v8, bench v1 and
  test, in the generator AND by independent checker code, before
  it is committed.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v9** — PM from reserved lists only (§2).
2. **PM breadth** — the tranche (interface only):
   - Grouped by (child segment, normalized transparent path,
     type); up to **2 NEW concrete lists** per group (paths used
     by v1–v8 excluded, all nine reserved lists excluded), same
     preference order as v5/v6/v7/v8 (train lists first, then hash
     rotation filler).
   - Expected ≈3,443 records (the §1 group arithmetic; the build
     log reports the counted result).
3. **Finalize** — additions assembly, manifest_v9_addendum with
   strict coverage before/after (same file-set convention as v8
   finalize — v8 set + v9 train/dev additions),
   BUILD_V9_LOG completion, git freeze check on v1–v8 files.

Every batch: generate → prompt dedupe against ALL prior
splits/parts/holdouts → independent verification (fresh checker
per batch) → BUILD_V9_LOG.md entry → commit, direct to main. No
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
  in BUILD_V9_LOG.md and are skipped, never stalled on.
