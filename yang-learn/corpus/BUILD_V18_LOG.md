# Corpus v18 build log — BREADTH tranche 16 (PM-focused, interface-only)

Plan: `yang-learn/CORPUS_V18_PLAN.md` (commit 535a82d, before any
v18 generation). Direction: Avinash, in chat 2026-11-30 — focus
only on generating the dataset, do not wait for Codex's review.
Launched by the hourly self-check 2026-12-01 ~11:25 PT. Method:
pyang facts only; scoped yangson library unmodified (B1 stands,
BGP/RIP PM-only); this tranche is PM-only by scope. $0 spend, no
training, no publishing.

Baseline (line-counted 2026-12-01): train 74,909 (v1 1,047 + v2
371 + v3 2,782 + v4 5,213 + v5 22,419 + v6 19,732 + v7 3,562 +
v8 3,508 + v9 3,283 + v10 2,833 + v11 2,317 + v12 1,626 + v13
1,280 + v14 1,244 + v15 1,244 + v16 1,231 + v17 1,217); dev
(incl. base) 2,726; holdouts 250 (v3) + 223 (v4) + 307 (v5) +
162 (v6) + 90 (v7) + 90 (v8) + 90 (v9) + 90 (v10) + 90 (v11) +
90 (v12) + 90 (v13) + 90 (v14) + 90 (v15) + 90 (v16) + 90 (v17).
Coverage after v17: 72,039 raw / 39,596 normalized of 154,052 /
68,248 eligible (93.5% of the 77,026-path 50% goal).

Inventory (measured pre-generation, plan §1): wide facts
99,491; PM paths used by v1–v17: 73,847; remaining 25,773
(interface 23,473, non-interface 2,300 — ALL 2,300 in the v5
mod-17 / v6 mod-23 reserved hash slices, re-verified 0 outside,
so non-interface train breadth remains exhausted). Interface
train-eligible (twenty-five reserved lists excluded): 3,630
facts in 687 (segment, normalized, type) groups → at most
1,369 records at 2 new concrete lists per group before the §2
reservations, and exactly 1,363 after them (train-eligible
falls to 3,153 facts; groups with only 1 eligible fact rise
from five to eleven).

Reservations (plan §2, fixed before generation): holdout
interface lists Wlan-GigabitEthernet + vasileft (least-used
lists remaining — 504 and 519 prior PM paths respectively;
vasiright ties vasileft at 519 prior / 240 remaining and the
tie is broken alphabetically, so vasiright stays
train-eligible; NO completely fresh list remains, recorded in
the plan); FiveGigabitEthernet + TwoGigabitEthernet stay
train-excluded (holdout-v5 lists); TwentyFiveGigE + HundredGigE
stay train-excluded (holdout-v6 lists); BDI stays
train-excluded (holdout-v7 list); BD-VIF + Ethernet stay
train-excluded (holdout-v8 lists); Bundle + WPAN stay
train-excluded (holdout-v9 lists); Embedded-Service-Engine +
Service-Engine stay train-excluded (holdout-v10 lists);
Virtual-WPAN + AppNav-Compress stay train-excluded
(holdout-v11 lists); L2LISP + Async stay train-excluded
(holdout-v12 lists); GMPLS + LORAWAN stay train-excluded
(holdout-v13 lists); SM + Group-Async stay train-excluded
(holdout-v14 lists); AppNav-UnCompress + MFR stay
train-excluded (holdout-v15 lists); Virtual-PPP + nve stay
train-excluded (holdout-v16 lists); PRP-channel + HSR-ring stay
train-excluded (holdout-v17 lists); both ambiguous ATM
load-interval paths stay excluded.
Holdout-v18 sizing: 45 per reserved list (plan §2, so both
lists are represented).


## Batch 1 — Holdout-v18 (2026-12-01)

Generator: `gen_corpus_v18.py holdout`. PM only, from reserved
material only (plan §2): interface lists Wlan-GigabitEthernet +
vasileft (45 records per list, 1 per (child segment, normalized
fact, type) group, capped by priority order).

- total **90**: all path_meaning (Wlan-GigabitEthernet 45,
  vasileft 45)
- zero-overlap gate inside the generator (against all v1–v17
  train/dev files, parts_v4–parts_v17, holdout-v3–v17, bench v1)
  passed before writing: 0 dropped
- independent verification: `verify_v18_holdout.py` (fresh code:
  zero overlap vs all v1–v17 files and v18 parts, PM facts
  re-derived from a fresh pyang wide load, reservation checks on
  every path): **90 checked, 0 errors**

Note: `gen_corpus_v18.py`, `verify_v18_holdout.py` and
`verify_v18_pm.py` were written after the plan commit 535a82d
and are committed with this batch (in v16 they rode in the plan
commit); no v18 generation preceded the plan commit.


## Batch 2 — PM breadth (2026-12-01)

Generator: `gen_corpus_v18.py pm`. Interface only: up to 2 NEW
concrete lists per (child segment, normalized path, type)
group, v5–v17 preference order, all twenty-seven reserved lists
excluded (FiveGigabitEthernet, TwoGigabitEthernet,
TwentyFiveGigE, HundredGigE, BDI, Ethernet, BD-VIF, Bundle,
WPAN, Embedded-Service-Engine, Service-Engine, Virtual-WPAN,
AppNav-Compress, L2LISP, Async, GMPLS, LORAWAN, SM,
Group-Async, AppNav-UnCompress, MFR, Virtual-PPP, nve,
PRP-channel, HSR-ring, Wlan-GigabitEthernet, vasileft).

- generated **1,363** records, 1,363 distinct paths, 0 deduped
  (exactly the plan's 1,363 group-arithmetic maximum after the
  §2 reservations)
- by class (largest): interface 1,363 (storm-control 816, ip
  138, ipv6 81, standby 64, l2protocol-tunnel 60, redundancy 28,
  backup 24, uplink-extension 16, ntp 14, access-session 12,
  dampening 10, l2protocol 10, …)
- splits: train 1,203 / dev 160 (group-ordered, quota 160)
- yangson drops: n/a — PM facts are pyang-only; no instance was
  arbitrated in this tranche and the scoped library is
  unmodified
- independent verification `verify_v18_pm.py` (facts
  re-derived from a fresh pyang load, overlap + reservation +
  used-path checks against every v1–v17 file and holdout-v18):
  **1,363 checked, 0 errors** on the first run — no new
  ambiguous/conflicting-definition path surfaced (both known
  AMBIGUOUS_PATHS were already excluded by construction)
