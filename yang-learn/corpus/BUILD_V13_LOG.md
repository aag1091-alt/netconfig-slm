# Corpus v13 build log — BREADTH tranche 11 (PM-focused, interface-only)

Plan: `yang-learn/CORPUS_V13_PLAN.md` (commit a8f7a9f, before any
v13 generation). Direction: Avinash, in chat 2026-11-30 — focus
only on generating the dataset, do not wait for Codex's review.
Launched by the hourly self-check 2026-12-01 ~05:25 PT. Method:
pyang facts only; scoped yangson library unmodified (B1 stands,
BGP/RIP PM-only); this tranche is PM-only by scope. $0 spend, no
training, no publishing.

Baseline (line-counted 2026-12-01): train 68,693 (v1 1,047 + v2
371 + v3 2,782 + v4 5,213 + v5 22,419 + v6 19,732 + v7 3,562 +
v8 3,508 + v9 3,283 + v10 2,833 + v11 2,317 + v12 1,626); dev
(incl. base) 1,926; holdouts 250 (v3) + 223 (v4) + 307 (v5) +
162 (v6) + 90 (v7) + 90 (v8) + 90 (v9) + 90 (v10) + 90 (v11) +
90 (v12).
Coverage after v12: 65,023 raw / 39,596 normalized of 154,052 /
68,248 eligible (84.4% of the 77,026-path 50% goal).

Inventory (measured pre-generation): wide facts 99,491; PM paths
used by v1–v12: 66,381; remaining 33,239 (interface 30,939,
non-interface 2,300 — ALL 2,300 in the v5 mod-17 / v6 mod-23
reserved hash slices, so non-interface train breadth remains
exhausted). Interface train-eligible (fifteen reserved lists
excluded): 15,101 facts in 735 (segment, normalized, type)
groups → at most 1,440 records at 2 new concrete lists per group.

Reservations (plan §2, fixed before generation): holdout
interface lists LORAWAN + GMPLS (least-used lists remaining — 104
and 108 prior PM paths respectively; NO completely fresh list
remains, recorded in the plan); FiveGigabitEthernet +
TwoGigabitEthernet stay train-excluded (holdout-v5 lists);
TwentyFiveGigE + HundredGigE stay train-excluded (holdout-v6
lists); BDI stays train-excluded (holdout-v7 list); BD-VIF +
Ethernet stay train-excluded (holdout-v8 lists); Bundle + WPAN
stay train-excluded (holdout-v9 lists); Embedded-Service-Engine
+ Service-Engine stay train-excluded (holdout-v10 lists);
Virtual-WPAN + AppNav-Compress stay train-excluded (holdout-v11
lists); L2LISP + Async stay train-excluded (holdout-v12 lists);
both ambiguous ATM load-interval paths stay excluded.
Holdout-v13 sizing: 45 per reserved list (plan §2, so both lists
are represented).


## Batch 1 — Holdout-v13 (2026-12-01)

Generator: `gen_corpus_v13.py holdout`. PM only, from reserved
material only (plan §2): interface lists LORAWAN + GMPLS (45
records per list, 1 per (child segment, normalized fact, type)
group, capped by priority order).

- total **90**: all path_meaning (GMPLS 45, LORAWAN 45)
- zero-overlap gate inside the generator (against all v1–v12
  train/dev files, parts_v4–parts_v12, holdout-v3–v12, bench v1)
  passed before writing: 0 dropped
- independent verification: `verify_v13_holdout.py` (fresh code:
  zero overlap vs all v1–v12 files and v13 parts, PM facts
  re-derived from a fresh pyang wide load, reservation checks on
  every path): **90 checked, 0 errors**
