# Corpus v10 build log — BREADTH tranche 8 (PM-focused, interface-only)

Plan: `yang-learn/CORPUS_V10_PLAN.md` (commit b7c424e, before any
v10 generation). Direction: Avinash, in chat 2026-11-30 — focus
only on generating the dataset, do not wait for Codex's review.
Launched by the hourly self-check 2026-12-01 ~00:25 PT. Method:
pyang facts only; scoped yangson library unmodified (B1 stands,
BGP/RIP PM-only); this tranche is PM-only by scope. $0 spend, no
training, no publishing.

Baseline (line-counted 2026-12-01): train 61,917 (v1 1,047 + v2
371 + v3 2,782 + v4 5,213 + v5 22,419 + v6 19,732 + v7 3,562 +
v8 3,508 + v9 3,283); dev (incl. base) 1,446; holdouts 250 (v3) +
223 (v4) + 307 (v5) + 162 (v6) + 90 (v7) + 90 (v8) + 90 (v9).
Coverage after v9: 57,767 raw / 39,596 normalized of 154,052 /
68,248 eligible (75.0% of the 77,026-path 50% goal).

Inventory (measured pre-generation): wide facts 99,491; PM paths
used by v1–v9: 58,855; remaining 40,766 (interface 38,466,
non-interface 2,300 — ALL 2,300 in the v5 mod-17 / v6 mod-23
reserved hash slices, so non-interface train breadth remains
exhausted). Interface train-eligible (nine reserved lists
excluded): 26,346 facts in 1,557 (segment, normalized, type)
groups → at most 2,993 records at 2 new concrete lists per group.

Reservations (plan §2, fixed before generation): holdout
interface lists Embedded-Service-Engine + Service-Engine (fresh —
never used in any prior train/dev/holdout/bench file, verified by
PM-path scan and full-text scan); FiveGigabitEthernet +
TwoGigabitEthernet stay train-excluded (holdout-v5 lists);
TwentyFiveGigE + HundredGigE stay train-excluded (holdout-v6
lists); BDI stays train-excluded (holdout-v7 list); BD-VIF +
Ethernet stay train-excluded (holdout-v8 lists); Bundle + WPAN
stay train-excluded (holdout-v9 lists); ambiguous ATM
load-interval path stays excluded. Holdout-v10 sizing: 45 per
reserved list (plan §2, so both lists are represented).

## Batch 1 — Holdout-v10 (2026-12-01)

Generator: `gen_corpus_v10.py holdout`. PM only, from reserved
material only (plan §2): interface lists Embedded-Service-Engine
+ Service-Engine (45 records per list, 1 per (child segment,
normalized fact, type) group, capped by priority order).

- total **90**: all path_meaning (Embedded-Service-Engine 45,
  Service-Engine 45)
- zero-overlap gate inside the generator (against all v1–v9
  train/dev files, parts_v4–parts_v9, holdout-v3–v9, bench v1)
  passed before writing: 0 dropped
- independent verification: `verify_v10_holdout.py` (fresh code:
  zero overlap vs all v1–v9 files and v10 parts, PM facts
  re-derived from a fresh pyang wide load, reservation checks on
  every path): **90 checked, 0 errors**

## Batch 2 — PM breadth (2026-12-01)

Generator: `gen_corpus_v10.py pm`. Interface only: up to 2 NEW
concrete lists per (child segment, normalized path, type) group,
v5–v9 preference order, all eleven reserved lists excluded
(FiveGigabitEthernet, TwoGigabitEthernet, TwentyFiveGigE,
HundredGigE, BDI, Ethernet, BD-VIF, Bundle, WPAN,
Embedded-Service-Engine, Service-Engine).

- generated **2,993** records, 2,993 distinct paths, 0 deduped
  (exactly the plan's 2,993 group-arithmetic maximum)
- by class (largest): interface 2,993 (storm-control 818, ip 415,
  ospfv3 438, ipv6 237, isis 159, service 182, ethernet 112,
  plim 98, standby 64, l2protocol-tunnel 60, …)
- splits: train 2,833 / dev 160 (group-ordered, quota 160)
- yangson drops: n/a — PM facts are pyang-only; no instance was
  arbitrated in this tranche and the scoped library is unmodified
- independent verification `verify_v10_pm.py` (facts re-derived
  from a fresh pyang load, overlap + reservation + used-path
  checks against every v1–v9 file and holdout-v10): **2,993
  checked, 0 errors**
