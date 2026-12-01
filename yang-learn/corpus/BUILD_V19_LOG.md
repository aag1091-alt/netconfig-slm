# Corpus v19 build log — BREADTH tranche 17 (PM-focused, interface-only)

Plan: `yang-learn/CORPUS_V19_PLAN.md` (commit d2dd96e, before any
v19 generation). Direction: Avinash, in chat 2026-11-30 — focus
only on generating the dataset, do not wait for Codex's review.
Launched by the hourly self-check 2026-12-01 ~12:25 PT. Method:
pyang facts only; scoped yangson library unmodified (B1 stands,
BGP/RIP PM-only); this tranche is PM-only by scope. $0 spend, no
training, no publishing.

Baseline (line-counted 2026-12-01): train 76,112 (v1 1,047 + v2
371 + v3 2,782 + v4 5,213 + v5 22,419 + v6 19,732 + v7 3,562 +
v8 3,508 + v9 3,283 + v10 2,833 + v11 2,317 + v12 1,626 + v13
1,280 + v14 1,244 + v15 1,244 + v16 1,231 + v17 1,217 + v18
1,203); dev (incl. base) 2,886; holdouts 250 (v3) + 223 (v4) +
307 (v5) + 162 (v6) + 90 (v7) + 90 (v8) + 90 (v9) + 90 (v10) +
90 (v11) + 90 (v12) + 90 (v13) + 90 (v14) + 90 (v15) + 90 (v16) +
90 (v17) + 90 (v18).
Coverage after v18: 73,402 raw / 39,596 normalized of 154,052 /
68,248 eligible (95.3% of the 77,026-path 50% goal).

Inventory (measured pre-generation, plan §1): wide facts
99,491; PM paths used by v1–v18: 75,300; remaining 24,320
(interface 22,020, non-interface 2,300 — ALL 2,300 in the v5
mod-17 / v6 mod-23 reserved hash slices, re-verified 0 outside,
so non-interface train breadth remains exhausted). Interface
train-eligible (twenty-seven reserved lists excluded): 1,790
facts in 644 (segment, normalized, type) groups → at most
1,200 records at 2 new concrete lists per group before the §2
reservations (exactly the v18 log's prediction), and exactly
1,128 after them (train-eligible falls to 1,530 facts; groups
with only 1 eligible fact rise from 88 to 124).

Reservations (plan §2, fixed before generation): holdout
interface lists vasiright + Ethernet-Internal (least-used
interface lists remaining — 632 and 645 prior PM paths
respectively; NO completely fresh list remains, recorded in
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
train-excluded (holdout-v17 lists); Wlan-GigabitEthernet +
vasileft stay train-excluded (holdout-v18 lists); both
ambiguous ATM load-interval paths stay excluded.
Holdout-v19 sizing: 45 per reserved list (plan §2, so both
lists are represented).


## Batch 1 — Holdout-v19 (2026-12-01)

Generator: `gen_corpus_v19.py holdout`. PM only, from reserved
material only (plan §2): interface lists vasiright +
Ethernet-Internal (45 records per list, 1 per (child segment,
normalized fact, type) group, capped by priority order).

- total **90**: all path_meaning (vasiright 45,
  Ethernet-Internal 45)
- zero-overlap gate inside the generator (against all v1–v18
  train/dev files, parts_v4–parts_v18, holdout-v3–v18, bench v1)
  passed before writing: 0 dropped
- independent verification: `verify_v19_holdout.py` (fresh code:
  zero overlap vs all v1–v18 files and v19 parts, PM facts
  re-derived from a fresh pyang wide load, reservation checks on
  every path): **90 checked, 0 errors**

Note: `gen_corpus_v19.py`, `verify_v19_holdout.py` and
`verify_v19_pm.py` were written after the plan commit d2dd96e
and are committed with this batch (same as v18); no v19
generation preceded the plan commit.


## Batch 2 — PM breadth (2026-12-01)

Generator: `gen_corpus_v19.py pm`. Interface only: up to 2 NEW
concrete lists per (child segment, normalized path, type)
group, v5–v18 preference order, all twenty-nine reserved lists
excluded (FiveGigabitEthernet, TwoGigabitEthernet,
TwentyFiveGigE, HundredGigE, BDI, Ethernet, BD-VIF, Bundle,
WPAN, Embedded-Service-Engine, Service-Engine, Virtual-WPAN,
AppNav-Compress, L2LISP, Async, GMPLS, LORAWAN, SM,
Group-Async, AppNav-UnCompress, MFR, Virtual-PPP, nve,
PRP-channel, HSR-ring, Wlan-GigabitEthernet, vasileft,
vasiright, Ethernet-Internal).

- generated **1,128** records, 1,128 distinct paths, 0 deduped
  (exactly the plan's 1,128 group-arithmetic maximum after the
  §2 reservations)
- by class (largest): interface 1,128 (storm-control 696, ip
  100, standby 56, l2protocol-tunnel 54, ipv6 45, redundancy 25,
  backup 21, uplink-extension 15, ntp 14, access-session 8, …)
- splits: train 968 / dev 160 (group-ordered, quota 160)
- yangson drops: n/a — PM facts are pyang-only; no instance was
  arbitrated in this tranche and the scoped library is
  unmodified
- independent verification `verify_v19_pm.py` (facts
  re-derived from a fresh pyang load, overlap + reservation +
  used-path checks against every v1–v18 file and holdout-v19):
  **1,128 checked, 0 errors** on the first run — no new
  ambiguous/conflicting-definition path surfaced (both known
  AMBIGUOUS_PATHS were already excluded by construction)


## Drops summary (whole build)

- prompt-collision dedupes: 0 (holdout 0, PM 0)
- ambiguous-schema exclusions: both ATM load-interval paths
  (the v5 ATM-subinterface path and the v12-found
  `/native/interface/ATM/load-interval`) stay excluded by
  construction in `AMBIGUOUS_PATHS`; no new ambiguous path was
  found by verification in this build
- relabels: 0; padding: none
- PV / IV / SR / TE / RS: not generated in this tranche — PM-only
  scope per plan (no new yangson probes run; NO_RENDERER stands
  for PV on the new families)

## Finalize (2026-12-01)

`gen_corpus_v19.py finalize` assembled the PM part (1,128
records) into `train_v19_additions.jsonl` (**968**) and
`dev_v19_additions.jsonl` (**160**) and wrote
`manifest_v19_addendum.json`. All additions are path_meaning.

Strict coverage (v3_coverage.py accounting, file set = v18 set +
v19 train/dev additions): **73,402 → 74,530 raw** and **39,596 →
39,596 normalized** (of 154,052 / 68,248 eligible; 74,530 raw =
96.8% of the 77,026-path 50% goal). Raw rises by exactly the
1,128 new paths; normalized is unchanged because every v19
record is a further concrete list under a normalized path an
earlier tranche already covered — this tranche buys raw-leaf
depth, not new normalized breadth, exactly as the plan's group
arithmetic implied.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v19 (gated in-generator; independently verified by
verify_v19_pm.py / verify_v19_holdout.py). Git freeze check:
since the v18 finalize commit a387c39, only v19 files were
created — no v1–v18 corpus file, generator, or the scoped
library was touched (the untracked docs/CLARIFY_BENCHMARK_SCOPE.md
and outputs/ entries predate this build and are unrelated).

Corpus totals after v19: **train 76,112 + 968 = 77,080**;
dev (incl. base) 2,886 + 160 = 3,046; holdouts 250 (v3) + 223
(v4) + 307 (v5) + 162 (v6) + 90 (v7) + 90 (v8) + 90 (v9) + 90
(v10) + 90 (v11) + 90 (v12) + 90 (v13) + 90 (v14) + 90 (v15) +
90 (v16) + 90 (v17) + 90 (v18) + 90 (v19) = 2,112.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified), VRF_DEF_MUST, NO_RENDERER for PV on the new
families. Remaining breadth for later tranches (recounted after
v19): 20,802 interface facts remain unused — 402
train-eligible in 277 (segment, normalized, type) groups (next
tranche at the same 2-per-group rate yields exactly 377 by
group-size arithmetic), 20,400 at the twenty-nine reserved
lists (holdout-only), plus the 2,300 non-interface facts in the
v5/v6 reserved hash slices and IV/SR/TE/RS depth for the
families PM-covered in v5–v19. Token counts not computed
(tokenizer file absent on this VM, same as v4–v18).
