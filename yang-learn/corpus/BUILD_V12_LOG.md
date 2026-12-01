# Corpus v12 build log — BREADTH tranche 10 (PM-focused, interface-only)

Plan: `yang-learn/CORPUS_V12_PLAN.md` (commit 90b739d, before any
v12 generation). Direction: Avinash, in chat 2026-11-30 — focus
only on generating the dataset, do not wait for Codex's review.
Launched by the hourly self-check 2026-12-01 ~04:25 PT. Method:
pyang facts only; scoped yangson library unmodified (B1 stands,
BGP/RIP PM-only); this tranche is PM-only by scope. $0 spend, no
training, no publishing.

Baseline (line-counted 2026-12-01): train 67,067 (v1 1,047 + v2
371 + v3 2,782 + v4 5,213 + v5 22,419 + v6 19,732 + v7 3,562 +
v8 3,508 + v9 3,283 + v10 2,833 + v11 2,317); dev (incl. base)
1,766; holdouts 250 (v3) + 223 (v4) + 307 (v5) + 162 (v6) + 90 (v7) +
90 (v8) + 90 (v9) + 90 (v10) + 90 (v11).
Coverage after v11: 63,237 raw / 39,596 normalized of 154,052 /
68,248 eligible (82.1% of the 77,026-path 50% goal).

Inventory (measured pre-generation): wide facts 99,491; PM paths
used by v1–v11: 64,505; remaining 35,116 (interface 32,816,
non-interface 2,300 — ALL 2,300 in the v5 mod-17 / v6 mod-23
reserved hash slices, so non-interface train breadth remains
exhausted). Interface train-eligible (thirteen reserved lists
excluded): 18,137 facts in 1,040 (segment, normalized, type)
groups → at most 1,786 records at 2 new concrete lists per group.

Reservations (plan §2, fixed before generation): holdout
interface lists L2LISP + Async (least-used lists remaining — 65
and 67 prior PM paths respectively; NO completely fresh list
remains, recorded in the plan); FiveGigabitEthernet +
TwoGigabitEthernet stay train-excluded (holdout-v5 lists);
TwentyFiveGigE + HundredGigE stay train-excluded (holdout-v6
lists); BDI stays train-excluded (holdout-v7 list); BD-VIF +
Ethernet stay train-excluded (holdout-v8 lists); Bundle + WPAN
stay train-excluded (holdout-v9 lists); Embedded-Service-Engine
+ Service-Engine stay train-excluded (holdout-v10 lists);
Virtual-WPAN + AppNav-Compress stay train-excluded (holdout-v11
lists); ambiguous ATM load-interval path stays excluded.
Holdout-v12 sizing: 45 per reserved list (plan §2, so both lists
are represented).


## Batch 1 — Holdout-v12 (2026-12-01)

Generator: `gen_corpus_v12.py holdout`. PM only, from reserved
material only (plan §2): interface lists L2LISP + Async (45
records per list, 1 per (child segment, normalized fact, type)
group, capped by priority order).

- total **90**: all path_meaning (Async 45, L2LISP 45)
- zero-overlap gate inside the generator (against all v1–v11
  train/dev files, parts_v4–parts_v11, holdout-v3–v11, bench v1)
  passed before writing: 0 dropped
- independent verification: `verify_v12_holdout.py` (fresh code:
  zero overlap vs all v1–v11 files and v12 parts, PM facts
  re-derived from a fresh pyang wide load, reservation checks on
  every path): **90 checked, 0 errors**


## Batch 2 — PM breadth (2026-12-01)

Generator: `gen_corpus_v12.py pm`. Interface only: up to 2 NEW
concrete lists per (child segment, normalized path, type) group,
v5–v11 preference order, all fifteen reserved lists excluded
(FiveGigabitEthernet, TwoGigabitEthernet, TwentyFiveGigE,
HundredGigE, BDI, Ethernet, BD-VIF, Bundle, WPAN,
Embedded-Service-Engine, Service-Engine, Virtual-WPAN,
AppNav-Compress, L2LISP, Async).

- generated **1,786** records, 1,786 distinct paths, 0 deduped
  (exactly the plan's 1,786 group-arithmetic maximum)
- by class (largest): interface 1,786 (storm-control 818, ip
  240, ospfv3 219, ipv6 124, standby 64, l2protocol-tunnel 60,
  redundancy 28, service-policy 26, backup 24, …)
- splits: train 1,626 / dev 160 (group-ordered, quota 160)
- yangson drops: n/a — PM facts are pyang-only; no instance was
  arbitrated in this tranche and the scoped library is unmodified
- independent verification `verify_v12_pm.py` (facts re-derived
  from a fresh pyang load, overlap + reservation + used-path
  checks against every v1–v11 file and holdout-v12): first run
  found 2 errors on ONE record — `/native/interface/ATM/
  load-interval` has the same two conflicting leaf definitions
  as the v5 ATM-subinterface path (Cisco-IOS-XE-interfaces:
  uint16 30..600, default 300, yang line 3951; Cisco-IOS-XE-atm:
  uint32, no default, yang line 151). The generator now excludes
  that path too (`AMBIGUOUS_PATHS`, v5 precedent — dropped, never
  arbitrated by hand); the re-run replaced it in-group with
  another list's load-interval fact and reports **1,786 checked,
  0 errors**


## Drops summary (whole build)

- prompt-collision dedupes: 0 (holdout 0, PM 0)
- ambiguous-schema exclusions: the v5 ATM-subinterface
  load-interval path stays excluded by construction, and
  `/native/interface/ATM/load-interval` was added to the
  generator's exclusions during this build after independent
  verification caught its two conflicting leaf definitions
  (see Batch 2); the in-group replacement kept the tranche at
  the full 1,786 records
- relabels: 0; padding: none
- PV / IV / SR / TE / RS: not generated in this tranche — PM-only
  scope per plan (no new yangson probes run; NO_RENDERER stands
  for PV on the new families)

## Finalize (2026-12-01)

`gen_corpus_v12.py finalize` assembled the PM part (1,786
records) into `train_v12_additions.jsonl` (**1,626**) and
`dev_v12_additions.jsonl` (**160**) and wrote
`manifest_v12_addendum.json`. All additions are path_meaning.

Strict coverage (v3_coverage.py accounting, file set = v11 set +
v12 train/dev additions): **63,237 → 65,023 raw** and **39,596 →
39,596 normalized** (of 154,052 / 68,248 eligible; 65,023 raw =
84.4% of the 77,026-path 50% goal). Raw rises by exactly the
1,786 new paths; normalized is unchanged because every v12
record is a further concrete list under a normalized path an
earlier tranche already covered — this tranche buys raw-leaf
depth, not new normalized breadth, exactly as the plan's group
arithmetic implied.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v12 (gated in-generator; independently verified by
verify_v12_pm.py / verify_v12_holdout.py). Git freeze check:
since the v11 finalize commit 27a1189, only v12 files were
created — no v1–v11 corpus file, generator, or the scoped
library was touched (the untracked docs/CLARIFY_BENCHMARK_SCOPE.md
and outputs/ entries predate this build and are unrelated).

Corpus totals after v12: **train 67,067 + 1,626 = 68,693**;
dev (incl. base) 1,766 + 160 = 1,926; holdouts 250 (v3) + 223
(v4) + 307 (v5) + 162 (v6) + 90 (v7) + 90 (v8) + 90 (v9) + 90
(v10) + 90 (v11) + 90 (v12) = 1,482.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified), VRF_DEF_MUST, NO_RENDERER for PV on the new
families. Remaining breadth for later tranches (recounted after
v12): 30,940 interface facts remain unused — 15,102
train-eligible in 735 (segment, normalized, type) groups (next
tranche at the same 2-per-group rate yields ≈1,440), 15,838 at
the fifteen reserved lists (holdout-only), plus the 2,300
non-interface facts in the v5/v6 reserved hash slices and
IV/SR/TE/RS depth for the families PM-covered in v5–v12. Token
counts not computed (tokenizer file absent on this VM, same as
v4–v11).
