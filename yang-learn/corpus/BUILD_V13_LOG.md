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


## Batch 2 — PM breadth (2026-12-01)

Generator: `gen_corpus_v13.py pm`. Interface only: up to 2 NEW
concrete lists per (child segment, normalized path, type) group,
v5–v12 preference order, all seventeen reserved lists excluded
(FiveGigabitEthernet, TwoGigabitEthernet, TwentyFiveGigE,
HundredGigE, BDI, Ethernet, BD-VIF, Bundle, WPAN,
Embedded-Service-Engine, Service-Engine, Virtual-WPAN,
AppNav-Compress, L2LISP, Async, GMPLS, LORAWAN).

- generated **1,440** records, 1,440 distinct paths, 0 deduped
  (exactly the plan's 1,440 group-arithmetic maximum)
- by class (largest): interface 1,440 (storm-control 818, ip
  167, ipv6 90, standby 64, l2protocol-tunnel 60, redundancy 28,
  service-policy 26, backup 24, …)
- splits: train 1,280 / dev 160 (group-ordered, quota 160)
- yangson drops: n/a — PM facts are pyang-only; no instance was
  arbitrated in this tranche and the scoped library is unmodified
- independent verification `verify_v13_pm.py` (facts re-derived
  from a fresh pyang load, overlap + reservation + used-path
  checks against every v1–v12 file and holdout-v13): **1,440
  checked, 0 errors** on the first run — no new
  ambiguous/conflicting-definition path surfaced (both v12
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

`gen_corpus_v13.py finalize` assembled the PM part (1,440
records) into `train_v13_additions.jsonl` (**1,280**) and
`dev_v13_additions.jsonl` (**160**) and wrote
`manifest_v13_addendum.json`. All additions are path_meaning.

Strict coverage (v3_coverage.py accounting, file set = v12 set +
v13 train/dev additions): **65,023 → 66,463 raw** and **39,596 →
39,596 normalized** (of 154,052 / 68,248 eligible; 66,463 raw =
86.3% of the 77,026-path 50% goal). Raw rises by exactly the
1,440 new paths; normalized is unchanged because every v13
record is a further concrete list under a normalized path an
earlier tranche already covered — this tranche buys raw-leaf
depth, not new normalized breadth, exactly as the plan's group
arithmetic implied.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v13 (gated in-generator; independently verified by
verify_v13_pm.py / verify_v13_holdout.py). Git freeze check:
since the v12 finalize commit 05ce9e0, only v13 files were
created — no v1–v12 corpus file, generator, or the scoped
library was touched (the untracked docs/CLARIFY_BENCHMARK_SCOPE.md
and outputs/ entries predate this build and are unrelated).

Corpus totals after v13: **train 68,693 + 1,280 = 69,973**;
dev (incl. base) 1,926 + 160 = 2,086; holdouts 250 (v3) + 223
(v4) + 307 (v5) + 162 (v6) + 90 (v7) + 90 (v8) + 90 (v9) + 90
(v10) + 90 (v11) + 90 (v12) + 90 (v13) = 1,572.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified), VRF_DEF_MUST, NO_RENDERER for PV on the new
families. Remaining breadth for later tranches (recounted after
v13): 29,409 interface facts remain unused — 12,502
train-eligible in 702 (segment, normalized, type) groups (next
tranche at the same 2-per-group rate yields ≈1,404), 16,907 at
the seventeen reserved lists (holdout-only), plus the 2,300
non-interface facts in the v5/v6 reserved hash slices and
IV/SR/TE/RS depth for the families PM-covered in v5–v13. Token
counts not computed (tokenizer file absent on this VM, same as
v4–v12).
