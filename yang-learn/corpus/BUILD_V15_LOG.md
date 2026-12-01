# Corpus v15 build log — BREADTH tranche 13 (PM-focused, interface-only)

Plan: `yang-learn/CORPUS_V15_PLAN.md` (commit 80de5ed, before any
v15 generation). Direction: Avinash, in chat 2026-11-30 — focus
only on generating the dataset, do not wait for Codex's review.
Launched by the hourly self-check 2026-12-01 ~07:25 PT. Method:
pyang facts only; scoped yangson library unmodified (B1 stands,
BGP/RIP PM-only); this tranche is PM-only by scope. $0 spend, no
training, no publishing.

Baseline (line-counted 2026-12-01): train 71,217 (v1 1,047 + v2
371 + v3 2,782 + v4 5,213 + v5 22,419 + v6 19,732 + v7 3,562 +
v8 3,508 + v9 3,283 + v10 2,833 + v11 2,317 + v12 1,626 + v13
1,280 + v14 1,244); dev (incl. base) 2,246; holdouts 250 (v3) +
223 (v4) + 307 (v5) + 162 (v6) + 90 (v7) + 90 (v8) + 90 (v9) +
90 (v10) + 90 (v11) + 90 (v12) + 90 (v13) + 90 (v14).
Coverage after v14: 67,867 raw / 39,596 normalized of 154,052 /
68,248 eligible (88.1% of the 77,026-path 50% goal).

Inventory (measured pre-generation): wide facts 99,491; PM paths
used by v1–v14: 69,405; remaining 30,215 (interface 27,915,
non-interface 2,300 — ALL 2,300 in the v5 mod-17 / v6 mod-23
reserved hash slices, so non-interface train breadth remains
exhausted). Interface train-eligible (nineteen reserved lists
excluded): 10,064 facts in 702 (segment, normalized, type)
groups → at most 1,404 records at 2 new concrete lists per group.

Reservations (plan §2, fixed before generation): holdout
interface lists AppNav-UnCompress + MFR (least-used lists
remaining — 238 and 254 prior PM paths respectively; NO
completely fresh list remains, recorded in the plan);
FiveGigabitEthernet + TwoGigabitEthernet stay train-excluded
(holdout-v5 lists); TwentyFiveGigE + HundredGigE stay
train-excluded (holdout-v6 lists); BDI stays train-excluded
(holdout-v7 list); BD-VIF + Ethernet stay train-excluded
(holdout-v8 lists); Bundle + WPAN stay train-excluded
(holdout-v9 lists); Embedded-Service-Engine + Service-Engine
stay train-excluded (holdout-v10 lists); Virtual-WPAN +
AppNav-Compress stay train-excluded (holdout-v11 lists);
L2LISP + Async stay train-excluded (holdout-v12 lists);
GMPLS + LORAWAN stay train-excluded (holdout-v13 lists);
SM + Group-Async stay train-excluded (holdout-v14 lists); both
ambiguous ATM load-interval paths stay excluded.
Holdout-v15 sizing: 45 per reserved list (plan §2, so both lists
are represented).


## Batch 1 — Holdout-v15 (2026-12-01)

Generator: `gen_corpus_v15.py holdout`. PM only, from reserved
material only (plan §2): interface lists AppNav-UnCompress + MFR
(45 records per list, 1 per (child segment, normalized fact, type)
group, capped by priority order).

- total **90**: all path_meaning (AppNav-UnCompress 45, MFR 45)
- zero-overlap gate inside the generator (against all v1–v14
  train/dev files, parts_v4–parts_v14, holdout-v3–v14, bench v1)
  passed before writing: 0 dropped
- independent verification: `verify_v15_holdout.py` (fresh code:
  zero overlap vs all v1–v14 files and v15 parts, PM facts
  re-derived from a fresh pyang wide load, reservation checks on
  every path): **90 checked, 0 errors**


## Batch 2 — PM breadth (2026-12-01)

Generator: `gen_corpus_v15.py pm`. Interface only: up to 2 NEW
concrete lists per (child segment, normalized path, type) group,
v5–v14 preference order, all twenty-one reserved lists excluded
(FiveGigabitEthernet, TwoGigabitEthernet, TwentyFiveGigE,
HundredGigE, BDI, Ethernet, BD-VIF, Bundle, WPAN,
Embedded-Service-Engine, Service-Engine, Virtual-WPAN,
AppNav-Compress, L2LISP, Async, GMPLS, LORAWAN, SM, Group-Async,
AppNav-UnCompress, MFR).

- generated **1,404** records, 1,404 distinct paths, 0 deduped
  (exactly the plan's 1,404 group-arithmetic maximum)
- by class (largest): interface 1,404 (storm-control 818, ip
  142, ipv6 90, standby 64, l2protocol-tunnel 60, redundancy 28,
  service-policy 26, backup 24, …)
- splits: train 1,244 / dev 160 (group-ordered, quota 160)
- yangson drops: n/a — PM facts are pyang-only; no instance was
  arbitrated in this tranche and the scoped library is unmodified
- independent verification `verify_v15_pm.py` (facts re-derived
  from a fresh pyang load, overlap + reservation + used-path
  checks against every v1–v14 file and holdout-v15): **1,404
  checked, 0 errors** on the first run — no new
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

`gen_corpus_v15.py finalize` assembled the PM part (1,404
records) into `train_v15_additions.jsonl` (**1,244**) and
`dev_v15_additions.jsonl` (**160**) and wrote
`manifest_v15_addendum.json`. All additions are path_meaning.

Strict coverage (v3_coverage.py accounting, file set = v14 set +
v15 train/dev additions): **67,867 → 69,271 raw** and **39,596 →
39,596 normalized** (of 154,052 / 68,248 eligible; 69,271 raw =
89.9% of the 77,026-path 50% goal). Raw rises by exactly the
1,404 new paths; normalized is unchanged because every v15
record is a further concrete list under a normalized path an
earlier tranche already covered — this tranche buys raw-leaf
depth, not new normalized breadth, exactly as the plan's group
arithmetic implied.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v15 (gated in-generator; independently verified by
verify_v15_pm.py / verify_v15_holdout.py). Git freeze check:
since the v14 finalize commit 738fa0a, only v15 files were
created — no v1–v14 corpus file, generator, or the scoped
library was touched (the untracked docs/CLARIFY_BENCHMARK_SCOPE.md
and outputs/ entries predate this build and are unrelated).

Corpus totals after v15: **train 71,217 + 1,244 = 72,461**;
dev (incl. base) 2,246 + 160 = 2,406; holdouts 250 (v3) + 223
(v4) + 307 (v5) + 162 (v6) + 90 (v7) + 90 (v8) + 90 (v9) + 90
(v10) + 90 (v11) + 90 (v12) + 90 (v13) + 90 (v14) + 90 (v15) =
1,752.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified), VRF_DEF_MUST, NO_RENDERER for PV on the new
families. Remaining breadth for later tranches (recounted after
v15): 26,421 interface facts remain unused — 7,766
train-eligible in 702 (segment, normalized, type) groups (next
tranche at the same 2-per-group rate yields ≈1,404), 18,655 at
the twenty-one reserved lists (holdout-only), plus the 2,300
non-interface facts in the v5/v6 reserved hash slices and
IV/SR/TE/RS depth for the families PM-covered in v5–v15. Token
counts not computed (tokenizer file absent on this VM, same as
v4–v14).
