# Corpus v21 plan — BREADTH tranche 19 (PM-focused, interface-only, FINAL PM train sweep)

Status: written 2026-12-01 BEFORE any v21 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
2026-11-30 direction: focus only on generating the dataset, do not
wait for Codex's review, keep working. No Codex gate, no training,
no publishing, $0 spend. Corpus v1–v20 files are FROZEN: no earlier
corpus file, part, manifest, holdout or combined train file is
modified. All v21 work lands as new files: `gen_corpus_v21.py`,
`corpus/parts_v21/`, `corpus/train_v21_additions.jsonl`,
`corpus/dev_v21_additions.jsonl`, `corpus/holdout_v21.jsonl`,
`corpus/BUILD_V21_LOG.md`, `corpus/manifest_v21_addendum.json`,
`verify_v21_pm.py`, `verify_v21_holdout.py`.

Method is v3/v4/v5/v6/v7/v8/v9/v10/v11/v12/v13/v14/v15/v16/v17/v18/v19/v20's,
unchanged: facts ONLY from pyang (wide load via
`gen_corpus_v4.wide_facts`, run in the repo `.venv`); the scoped
yangson library (`yang-learn/scoped-library.json`, 64 modules)
stays UNMODIFIED — blocker B1 stands: Cisco-IOS-XE-bgp/-rip are
absent, so BGP/RIP stay PM-only. This tranche is PM-only by scope:
PM needs no yangson arbitration, and no new IV/SR/TE classes are
probed in this tranche (PV stays NO_RENDERER for the new
families). Every batch is verified by fresh independent checker
code (`verify_v21_*.py`), not the generator's own logic.

Baseline (re-verified 2026-12-01 by line count): corpus total
**77,297 train** (v1 1,047 + v2 371 + v3 2,782 + v4 5,213 + v5
22,419 + v6 19,732 + v7 3,562 + v8 3,508 + v9 3,283 + v10 2,833 +
v11 2,317 + v12 1,626 + v13 1,280 + v14 1,244 + v15 1,244 + v16
1,231 + v17 1,217 + v18 1,203 + v19 968 + v20 217), dev (incl.
base) 3,206, holdout-v3 250, holdout-v4 223, holdout-v5 307,
holdout-v6 162, holdout-v7 through holdout-v20 90 each
(holdouts total 2,202).
Coverage after v20 (strict, v3_coverage.py): **74,907 raw /
39,596 normalized** of 154,052 / 68,248 eligible (goal 77,026
raw = 50%; 74,907 = 97.2% of the goal).

## 1. Inventory (measured 2026-12-01, pre-generation, .venv pyang)

Wide-load constrained leaf facts: 99,491 total (unchanged from
v20). Distinct PM paths already used by v1–v20: 76,985.
Remaining (non-obsolete, unused, non-ambiguous): **22,635** —
interface 20,335, non-interface 2,300.

- **Non-interface breadth remains EXHAUSTED for train**: all
  2,300 remaining non-interface facts sit in the v5 (sha256 mod
  17) or v6 (sha256 mod 23, mod 17 != 0) holdout-reserved hash
  slices (re-verified this run: 0 non-interface facts outside
  those slices). None is reused in v21.
- **Interface**: exactly **25 train-eligible facts** remain after
  excluding the twenty-nine reserved lists in §2 (exactly the
  v20 build log's recount). The 25 sit in **24 (child
  segment, normalized path, type) groups** (23 groups with 1
  eligible fact, 1 group with 2), so at v5–v20's rate of up to
  2 NEW concrete lists per group this tranche yields exactly
  **25** records — every remaining train-eligible fact. This is
  the FINAL PM interface train sweep: after v21, train-eligible
  PM interface breadth is 0.
- Largest train-eligible child segments: storm-control 14,
  ntp 4, redundancy 2, backup 1, flowcontrol 1, punt-control 1,
  standby 1, uplink-extension 1 (group-capped in generation).
- **No fresh 45+45 holdout reservation is possible any more**
  (same situation as v20): among the non-reserved interface
  lists, only Serial has as many as 45 remaining groups and the
  next largest has fewer. §2 instead reuses two lists that are
  ALREADY train-excluded, so the train pool above is untouched
  and the expected yield stays exactly 25. (The v11 plan note
  recorded that Avinash's pick among holdout options would
  govern v12+; no pick is on record in the repo or goal guide,
  so this tranche follows the same least-used-list spirit
  v11–v20 used, disclosed here rather than stalling generation
  per his Nov 30 direction.)

## 2. Reservations (fixed BEFORE any train generation)

Holdout-v21 is generated FIRST (batch 1), from reserved material
only; train generation mechanically excludes it:

- **Interface lists**: TwoGigabitEthernet + Ethernet are
  holdout-v21's lists. Both are already train-excluded
  (TwoGigabitEthernet since holdout-v5, Ethernet since
  holdout-v7/v8), so NO_TRAIN_LISTS for v21 is the same
  twenty-nine lists as v20 — no new list is removed from the
  train pool. They are the two already-reserved lists with the
  fewest PM paths used so far (45 distinct used paths each,
  measured this run by raw path count) and ample remaining
  groups, measured this run: TwoGigabitEthernet 45 distinct
  used / 1,808 remaining groups; Ethernet 45 distinct used /
  1,223 remaining groups (ties on distinct-used were broken by
  largest remaining-group count). Holdout-v21 uses only PM
  paths never used before, gated zero-overlap in the generator
  and by independent verification, exactly as in v5–v20. As in
  v11–v20, the holdout remains prompt- and path-disjoint from
  all training material; here its two list names have also
  appeared in earlier holdouts (v5 / v7–v8), for other paths —
  that relaxation is disclosed here, not hidden.
  All other reserved lists stay excluded from train exactly as
  in v20: FiveGigabitEthernet + TwoGigabitEthernet (holdout-v5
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
  vasiright + Ethernet-Internal (holdout-v19 lists), plus
  TwentyFiveGigE + BD-VIF again as holdout-v20 lists. Train
  therefore uses none of the twenty-nine lists.
- The ambiguous-schema paths excluded in v5–v20 stay excluded:
  `/native/interface/ATM-subinterface/ATM/load-interval` and
  `/native/interface/ATM/load-interval` (two conflicting leaf
  definitions each).
- Holdout-v21 is PM-only and interface-only (no non-interface
  analogue: non-interface train breadth is exhausted and its
  remaining facts already sit in the v5/v6 reserved slices,
  which are not reused). Sizing follows v8–v20's split scheme
  (90 total), split evenly across the two lists in §2 so both
  are represented: per list, 1 new concrete path per (child
  segment, normalized fact, type) group, capped at 45 by
  priority order.
- Holdout-v21 is verified zero prompt overlap against every
  v1–v20 train/dev file, holdout-v3/v4/v5/v6/v7/v8/v9/v10/v11/v12/v13/v14/v15/v16/v17/v18/v19/v20,
  bench v1 and test, in the generator AND by independent
  checker code, before it is committed.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v21** — PM from reserved lists only (§2).
2. **PM breadth** — the final sweep (interface only):
   - Grouped by (child segment, normalized transparent path,
     type); up to **2 NEW concrete lists** per group (paths used
     by v1–v20 excluded, all twenty-nine reserved lists
     excluded), same preference order as v5–v20 (train lists
     first, then hash rotation filler).
   - Expected 25 records (the §1 group arithmetic; the build
     log reports the counted result). **Split-quota deviation,
     disclosed here**: the established fixed dev quota of 160
     would send all 25 records to dev (each PM record is its
     own scenario group, and the group-ordered quota fills dev
     first), leaving zero train additions. This tranche
     therefore uses a scaled dev quota of **5** (~20% dev, in
     line with the dev share of recent tranches), so the
     expected split is train 20 / dev 5. The split mechanism
     itself (group-ordered by sha256 of scenario_group) is
     unchanged.
3. **Finalize** — additions assembly, manifest_v21_addendum with
   strict coverage before/after (same file-set convention as
   v20 finalize — v20 set + v21 train/dev additions),
   BUILD_V21_LOG completion, git freeze check on v1–v20 files.

Every batch: generate → prompt dedupe against ALL prior
splits/parts/holdouts → independent verification (fresh checker
per batch) → BUILD_V21_LOG.md entry → commit, direct to main. No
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
  code in BUILD_V21_LOG.md and are skipped, never stalled on.

## 5. After v21

PM train breadth is then exhausted everywhere: 0 train-eligible
interface facts, 0 non-interface facts outside the reserved
hash slices. Remaining frontiers for later tranches are
IV/SR/TE/RS depth for the families PM-covered in v5–v21 (new
yangson probes required per family, plan-first), the ~20,310
interface facts at the twenty-nine reserved lists (holdout-only
material — reusing them for train would break holdout
disjointness and needs Avinash's word), and the 2,300
non-interface reserved-hash facts (same caveat).
