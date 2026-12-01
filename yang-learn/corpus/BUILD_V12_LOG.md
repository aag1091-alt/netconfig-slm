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

