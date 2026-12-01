# Corpus v20 plan — BREADTH tranche 18 (PM-focused, interface-only)

Status: written 2026-12-01 BEFORE any v20 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
2026-11-30 direction: focus only on generating the dataset, do not
wait for Codex's review, keep working. No Codex gate, no training,
no publishing, $0 spend. Corpus v1–v19 files are FROZEN: no earlier
corpus file, part, manifest, holdout or combined train file is
modified. All v20 work lands as new files: `gen_corpus_v20.py`,
`corpus/parts_v20/`, `corpus/train_v20_additions.jsonl`,
`corpus/dev_v20_additions.jsonl`, `corpus/holdout_v20.jsonl`,
`corpus/BUILD_V20_LOG.md`, `corpus/manifest_v20_addendum.json`,
`verify_v20_pm.py`, `verify_v20_holdout.py`.

Method is v3/v4/v5/v6/v7/v8/v9/v10/v11/v12/v13/v14/v15/v16/v17/v18/v19's,
unchanged: facts ONLY from pyang (wide load via
`gen_corpus_v4.wide_facts`, run in the repo `.venv`); the scoped
yangson library (`yang-learn/scoped-library.json`, 64 modules)
stays UNMODIFIED — blocker B1 stands: Cisco-IOS-XE-bgp/-rip are
absent, so BGP/RIP stay PM-only. This tranche is PM-only by scope:
PM needs no yangson arbitration, and no new IV/SR/TE classes are
probed in this tranche (PV stays NO_RENDERER for the new
families). Every batch is verified by fresh independent checker
code (`verify_v20_*.py`), not the generator's own logic.

Baseline (re-verified 2026-12-01 by line count): corpus total
**77,080 train** (v1 1,047 + v2 371 + v3 2,782 + v4 5,213 + v5
22,419 + v6 19,732 + v7 3,562 + v8 3,508 + v9 3,283 + v10 2,833 +
v11 2,317 + v12 1,626 + v13 1,280 + v14 1,244 + v15 1,244 + v16
1,231 + v17 1,217 + v18 1,203 + v19 968), dev (incl. base) 3,046,
holdout-v3 250, holdout-v4 223, holdout-v5 307, holdout-v6 162,
holdout-v7 90, holdout-v8 90, holdout-v9 90, holdout-v10 90,
holdout-v11 90, holdout-v12 90, holdout-v13 90, holdout-v14 90,
holdout-v15 90, holdout-v16 90, holdout-v17 90, holdout-v18 90,
holdout-v19 90 (holdouts total 2,112).
Coverage after v19 (strict, v3_coverage.py): **74,530 raw /
39,596 normalized** of 154,052 / 68,248 eligible (goal 77,026
raw = 50%; 74,530 = 96.8% of the goal).

## 1. Inventory (measured 2026-12-01, pre-generation, .venv pyang)

Wide-load constrained leaf facts: 99,491 total (unchanged from
v19). Distinct PM paths already used by v1–v19: 76,518.
Remaining (non-obsolete, unused, non-ambiguous): **23,102** —
interface 20,802, non-interface 2,300.

- **Non-interface breadth remains EXHAUSTED for train**: all
  2,300 remaining non-interface facts sit in the v5 (sha256 mod
  17) or v6 (sha256 mod 23, mod 17 != 0) holdout-reserved hash
  slices (re-verified this run: 0 non-interface facts outside
  those slices). None is reused in v20.
- **Interface**: 402 train-eligible facts remain after
  excluding the twenty-nine reserved lists in §2 (exactly the
  v19 build log's recount). The 402 sit in **277 (child
  segment, normalized path, type) groups** (177 groups with
  only 1 eligible fact), so at v5–v19's rate of up to 2 NEW
  concrete lists per group this tranche yields exactly
  **377** records — exactly the v19 log's prediction.
- Largest train-eligible child segments: storm-control 258,
  l2protocol-tunnel 29, standby 25, ip 17, ntp 16, redundancy
  14 (group-capped in generation).
- **No fresh 45+45 holdout reservation is possible any more**:
  among the non-reserved interface lists, only Serial has as
  many as 45 remaining groups (exactly 45); the next largest,
  LISP, has 40, and every other non-reserved list has fewer.
  A two-list fresh reservation at the established 45-per-list
  sizing therefore cannot be formed without shrinking the
  holdout or splitting it across more lists. §2 instead reuses
  two lists that are ALREADY train-excluded, so the train pool
  above is untouched and the expected yield stays exactly 377.
  (The v11 plan note recorded that Avinash's pick among holdout
  options would govern v12+; no pick is on record in the repo
  or goal guide, so this tranche follows the same
  least-used-list spirit v11–v19 used, disclosed here rather
  than stalling generation per his Nov 30 direction.)

## 2. Reservations (fixed BEFORE any train generation)

Holdout-v20 is generated FIRST (batch 1), from reserved material
only; train generation mechanically excludes it:

- **Interface lists**: TwentyFiveGigE + BD-VIF are
  holdout-v20's lists. Both are already train-excluded
  (TwentyFiveGigE since holdout-v6, BD-VIF since holdout-v8),
  so NO_TRAIN_LISTS for v20 is the same twenty-nine lists as
  v19 — no new list is removed from the train pool. They are
  the two already-reserved lists with the fewest distinct PM
  paths used so far and ample remaining groups, measured this
  run: TwentyFiveGigE 25 distinct prior PM paths / 1,846
  remaining groups; BD-VIF 45 distinct prior PM paths / 1,089
  remaining groups. Holdout-v20 uses only PM paths never used
  before, gated zero-overlap in the generator and by
  independent verification, exactly as in v5–v19. As in
  v11–v19, the holdout remains prompt- and path-disjoint from
  all training material; here its two list names have also
  appeared in earlier holdouts (v6 / v8), for other paths —
  that relaxation is disclosed here, not hidden.
  All other reserved lists stay excluded from train exactly as
  in v19: FiveGigabitEthernet + TwoGigabitEthernet (holdout-v5
  lists), TwentyFiveGigE + HundredGigE (holdout-v6 lists), BDI
  (holdout-v7 list), BD-VIF + Ethernet (holdout-v8 lists),
  Bundle + WPAN (holdout-v9 lists), Embedded-Service-Engine +
  Service-Engine (holdout-v10 lists), Virtual-WPAN +
  AppNav-Compress (holdout-v11 lists), L2LISP + Async
  (holdout-v12 lists), GMPLS + LORAWAN (holdout-v13 lists), SM
  + Group-Async (holdout-v14 lists), AppNav-UnCompress + MFR
  (holdout-v15 lists), Virtual-PPP + nve (holdout-v16 lists),
  PRP-channel + HSR-ring (holdout-v17 lists),
  Wlan-GigabitEthernet + vasileft (holdout-v18 lists), and
  vasiright + Ethernet-Internal (holdout-v19 lists). Train
  therefore uses none of the twenty-nine lists.
- The ambiguous-schema paths excluded in v5–v19 stay excluded:
  `/native/interface/ATM-subinterface/ATM/load-interval` and
  `/native/interface/ATM/load-interval` (two conflicting leaf
  definitions each).
- Holdout-v20 is PM-only and interface-only (no non-interface
  analogue: non-interface train breadth is exhausted and its
  remaining facts already sit in the v5/v6 reserved slices,
  which are not reused). Sizing follows v8–v19's split scheme
  (90 total), split evenly across the two lists in §2 so both
  are represented: per list, 1 new concrete path per (child
  segment, normalized fact, type) group, capped at 45 by
  priority order.
- Holdout-v20 is verified zero prompt overlap against every
  v1–v19 train/dev file, holdout-v3/v4/v5/v6/v7/v8/v9/v10/v11/v12/v13/v14/v15/v16/v17/v18/v19,
  bench v1 and test, in the generator AND by independent
  checker code, before it is committed.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v20** — PM from reserved lists only (§2).
2. **PM breadth** — the tranche (interface only):
   - Grouped by (child segment, normalized transparent path,
     type); up to **2 NEW concrete lists** per group (paths used
     by v1–v19 excluded, all twenty-nine reserved lists
     excluded), same preference order as v5–v19 (train lists
     first, then hash rotation filler).
   - Expected 377 records (the §1 group arithmetic; the build
     log reports the counted result). Splits use the established
     group-ordered quota of 160 dev, so the expected split is
     train 217 / dev 160.
3. **Finalize** — additions assembly, manifest_v20_addendum with
   strict coverage before/after (same file-set convention as
   v19 finalize — v19 set + v20 train/dev additions),
   BUILD_V20_LOG completion, git freeze check on v1–v19 files.

Every batch: generate → prompt dedupe against ALL prior
splits/parts/holdouts → independent verification (fresh checker
per batch) → BUILD_V20_LOG.md entry → commit, direct to main. No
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
  code in BUILD_V20_LOG.md and are skipped, never stalled on.
