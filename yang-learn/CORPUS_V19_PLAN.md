# Corpus v19 plan — BREADTH tranche 17 (PM-focused, interface-only)

Status: written 2026-12-01 BEFORE any v19 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
2026-11-30 direction: focus only on generating the dataset, do not
wait for Codex's review, keep working. No Codex gate, no training,
no publishing, $0 spend. Corpus v1–v18 files are FROZEN: no earlier
corpus file, part, manifest, holdout or combined train file is
modified. All v19 work lands as new files: `gen_corpus_v19.py`,
`corpus/parts_v19/`, `corpus/train_v19_additions.jsonl`,
`corpus/dev_v19_additions.jsonl`, `corpus/holdout_v19.jsonl`,
`corpus/BUILD_V19_LOG.md`, `corpus/manifest_v19_addendum.json`,
`verify_v19_pm.py`, `verify_v19_holdout.py`.

Method is v3/v4/v5/v6/v7/v8/v9/v10/v11/v12/v13/v14/v15/v16/v17/v18's,
unchanged: facts ONLY from pyang (wide load via
`gen_corpus_v4.wide_facts`, run in the repo `.venv`); the scoped
yangson library (`yang-learn/scoped-library.json`, 64 modules)
stays UNMODIFIED — blocker B1 stands: Cisco-IOS-XE-bgp/-rip are
absent, so BGP/RIP stay PM-only. This tranche is PM-only by scope:
PM needs no yangson arbitration, and no new IV/SR/TE classes are
probed in this tranche (PV stays NO_RENDERER for the new
families). Every batch is verified by fresh independent checker
code (`verify_v19_*.py`), not the generator's own logic.

Baseline (re-verified 2026-12-01 by line count): corpus total
**76,112 train** (v1 1,047 + v2 371 + v3 2,782 + v4 5,213 + v5
22,419 + v6 19,732 + v7 3,562 + v8 3,508 + v9 3,283 + v10 2,833 +
v11 2,317 + v12 1,626 + v13 1,280 + v14 1,244 + v15 1,244 + v16
1,231 + v17 1,217 + v18 1,203), dev (incl. base) 2,886,
holdout-v3 250, holdout-v4 223, holdout-v5 307, holdout-v6 162,
holdout-v7 90, holdout-v8 90, holdout-v9 90, holdout-v10 90,
holdout-v11 90, holdout-v12 90, holdout-v13 90, holdout-v14 90,
holdout-v15 90, holdout-v16 90, holdout-v17 90, holdout-v18 90.
Coverage after v18 (strict, v3_coverage.py): **73,402 raw /
39,596 normalized** of 154,052 / 68,248 eligible (goal 77,026
raw = 50%; 73,402 = 95.3% of the goal).

## 1. Inventory (measured 2026-12-01, pre-generation, .venv pyang)

Wide-load constrained leaf facts: 99,491 total (unchanged from
v18). Distinct PM paths already used by v1–v18: 75,300.
Remaining (non-obsolete, unused, non-ambiguous): **24,320** —
interface 22,020, non-interface 2,300.

- **Non-interface breadth remains EXHAUSTED for train**: all
  2,300 remaining non-interface facts sit in the v5 (sha256 mod
  17) or v6 (sha256 mod 23, mod 17 != 0) holdout-reserved hash
  slices (re-verified this run: 0 non-interface facts outside
  those slices). None is reused in v19.
- **Interface**: 1,790 train-eligible facts remain after
  excluding the twenty-seven reserved lists in §2 (exactly the
  v18 build log's recount). The 1,790 sit in **644 (child
  segment, normalized path, type) groups**, so at v5–v18's rate
  of up to 2 NEW concrete lists per group this tranche yields
  at most **1,200** records (644 groups, 88 groups with only 1
  eligible fact remaining) — exactly the v18 log's prediction.
  Reserving the two lists in §2 removes their facts from the
  candidate pool (train-eligible falls to 1,530; the group
  count falls to 626, and groups with only 1 eligible fact rise
  from 88 to 124), so the expected yield after reservations is
  **1,128** records by the same group arithmetic — the build
  log reports the counted result. The other ~402 train-eligible
  interface facts are further concrete lists for those same
  groups, available to later tranches at the same
  2-per-group-per-tranche rate.
- Largest train-eligible child segments (before the §2
  reservations): storm-control 1,121, ip 130, standby 96,
  l2protocol-tunnel 93, ipv6 56, redundancy 45 (group-capped in
  generation).
- **No completely fresh interface list remains** (true since
  v11). Every list with enough remaining facts for a 45-record
  holdout component already has some PM paths used by earlier
  files. The two least-used such interface lists, measured by
  prior PM-path count, are vasiright (632 prior PM paths; 127
  remaining facts, 127 groups) and Ethernet-Internal (645 prior
  PM paths; 133 remaining facts, 133 groups). vasiright is the
  list the v18 plan's alphabetical tie-break left train-eligible
  (vasileft was reserved instead); v18's PM tranche consumed
  113 of its paths, and it is still the least-used candidate.
  They are reserved in §2; holdout-v19 uses only PM paths never
  used before, gated zero-overlap in the generator and by
  independent verification, exactly as in v5–v18. As in
  v11/v12/v13/v14/v15/v16/v17/v18, the holdout remains prompt-
  and path-disjoint from all training material, but its two
  list names have appeared in earlier PM records for other
  paths. (The v11 plan note recorded that Avinash's pick among
  holdout options would govern v12+; no pick is on record in
  the repo or goal guide, so this tranche follows the same
  least-used-list rule v11–v18 used, disclosed here rather than
  stalling generation per his Nov 30 direction.)

## 2. Reservations (fixed BEFORE any train generation)

Holdout-v19 is generated FIRST (batch 1), from reserved material
only; train generation mechanically excludes it:

- **Interface lists**: vasiright + Ethernet-Internal are
  holdout-v19-only (least-used per §1: 127 and 133 remaining
  facts, each fact in its own (child segment, normalized fact,
  type) group).
  FiveGigabitEthernet + TwoGigabitEthernet stay excluded from
  train (holdout-v5 lists), TwentyFiveGigE + HundredGigE stay
  excluded (holdout-v6 lists), BDI stays excluded (holdout-v7
  list), BD-VIF + Ethernet stay excluded (holdout-v8 lists),
  Bundle + WPAN stay excluded (holdout-v9 lists),
  Embedded-Service-Engine + Service-Engine stay excluded
  (holdout-v10 lists), Virtual-WPAN + AppNav-Compress stay
  excluded (holdout-v11 lists), L2LISP + Async stay excluded
  (holdout-v12 lists), GMPLS + LORAWAN stay excluded
  (holdout-v13 lists), SM + Group-Async stay excluded
  (holdout-v14 lists), AppNav-UnCompress + MFR stay excluded
  (holdout-v15 lists), Virtual-PPP + nve stay excluded
  (holdout-v16 lists), PRP-channel + HSR-ring stay excluded
  (holdout-v17 lists), and Wlan-GigabitEthernet + vasileft stay
  excluded (holdout-v18 lists). Train therefore uses none of
  the twenty-nine lists.
- The ambiguous-schema paths excluded in v5–v18 stay excluded:
  `/native/interface/ATM-subinterface/ATM/load-interval` and
  `/native/interface/ATM/load-interval` (two conflicting leaf
  definitions each).
- Holdout-v19 is PM-only and interface-only (no non-interface
  analogue: non-interface train breadth is exhausted and its
  remaining facts already sit in the v5/v6 reserved slices,
  which are not reused). Sizing follows v8–v18's split scheme
  (90 total), split evenly across the two reserved lists so
  both are represented: per list, 1 new concrete path per
  (child segment, normalized fact, type) group, capped at 45 by
  priority order.
- Holdout-v19 is verified zero prompt overlap against every
  v1–v18 train/dev file, holdout-v3/v4/v5/v6/v7/v8/v9/v10/v11/v12/v13/v14/v15/v16/v17/v18,
  bench v1 and test, in the generator AND by independent
  checker code, before it is committed.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v19** — PM from reserved lists only (§2).
2. **PM breadth** — the tranche (interface only):
   - Grouped by (child segment, normalized transparent path,
     type); up to **2 NEW concrete lists** per group (paths used
     by v1–v18 excluded, all twenty-nine reserved lists
     excluded), same preference order as v5–v18 (train lists
     first, then hash rotation filler).
   - Expected 1,128 records (the §1 group arithmetic after
     reservations; the build log reports the counted result).
3. **Finalize** — additions assembly, manifest_v19_addendum with
   strict coverage before/after (same file-set convention as
   v18 finalize — v18 set + v19 train/dev additions),
   BUILD_V19_LOG completion, git freeze check on v1–v18 files.

Every batch: generate → prompt dedupe against ALL prior
splits/parts/holdouts → independent verification (fresh checker
per batch) → BUILD_V19_LOG.md entry → commit, direct to main. No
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
  code in BUILD_V19_LOG.md and are skipped, never stalled on.
