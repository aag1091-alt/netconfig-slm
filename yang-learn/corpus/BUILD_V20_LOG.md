# Corpus v20 build log — BREADTH tranche 18 (PM-focused, interface-only)

Plan: `yang-learn/CORPUS_V20_PLAN.md` (commit cc1b979, before any
v20 generation). Direction: Avinash, in chat 2026-11-30 — focus
only on generating the dataset, do not wait for Codex's review.
Launched by the hourly self-check 2026-12-01 ~13:25 PT. Method:
pyang facts only; scoped yangson library unmodified (B1 stands,
BGP/RIP PM-only); this tranche is PM-only by scope. $0 spend, no
training, no publishing.

Baseline (line-counted 2026-12-01): train 77,080 (v1 1,047 + v2
371 + v3 2,782 + v4 5,213 + v5 22,419 + v6 19,732 + v7 3,562 +
v8 3,508 + v9 3,283 + v10 2,833 + v11 2,317 + v12 1,626 + v13
1,280 + v14 1,244 + v15 1,244 + v16 1,231 + v17 1,217 + v18
1,203 + v19 968); dev (incl. base) 3,046; holdouts 250 (v3) +
223 (v4) + 307 (v5) + 162 (v6) + 90 (v7) + 90 (v8) + 90 (v9) +
90 (v10) + 90 (v11) + 90 (v12) + 90 (v13) + 90 (v14) + 90 (v15) +
90 (v16) + 90 (v17) + 90 (v18) + 90 (v19) = 2,112.
Coverage after v19: 74,530 raw / 39,596 normalized of 154,052 /
68,248 eligible (96.8% of the 77,026-path 50% goal).

Inventory (measured pre-generation, plan §1): wide facts
99,491; PM paths used by v1–v19: 76,518; remaining 23,102
(interface 20,802, non-interface 2,300 — ALL 2,300 in the v5
mod-17 / v6 mod-23 reserved hash slices, re-verified 0 outside,
so non-interface train breadth remains exhausted). Interface
train-eligible (twenty-nine reserved lists excluded): 402
facts in 277 (segment, normalized, type) groups → at most
377 records at 2 new concrete lists per group (exactly the
v19 log's prediction).

Reservations (plan §2, fixed before generation): holdout
interface lists TwentyFiveGigE + BD-VIF — both ALREADY
train-excluded (holdout-v6 / holdout-v8 lists respectively),
chosen because no fresh 45+45 reservation is possible any
more (among non-reserved lists only Serial has 45 remaining
groups; the next largest, LISP, has 40) and because they have
the fewest distinct prior PM paths among the already-reserved
lists (TwentyFiveGigE 25 distinct / 1,846 remaining groups;
BD-VIF 45 distinct / 1,089 remaining groups). NO_TRAIN_LISTS
is therefore unchanged from v19 (twenty-nine lists):
FiveGigabitEthernet, TwoGigabitEthernet, TwentyFiveGigE,
HundredGigE, BDI, Ethernet, BD-VIF, Bundle, WPAN,
Embedded-Service-Engine, Service-Engine, Virtual-WPAN,
AppNav-Compress, L2LISP, Async, GMPLS, LORAWAN, SM,
Group-Async, AppNav-UnCompress, MFR, Virtual-PPP, nve,
PRP-channel, HSR-ring, Wlan-GigabitEthernet, vasileft,
vasiright, Ethernet-Internal; both ambiguous ATM
load-interval paths stay excluded.
Holdout-v20 sizing: 45 per list (plan §2, so both lists are
represented).


## Batch 1 — Holdout-v20 (2026-12-01)

Generator: `gen_corpus_v20.py holdout`. PM only, from reserved
material only (plan §2): interface lists TwentyFiveGigE +
BD-VIF (45 records per list, 1 per (child segment, normalized
fact, type) group, capped by priority order).

- total **90**: all path_meaning (BD-VIF 45,
  TwentyFiveGigE 45)
- zero-overlap gate inside the generator (against all v1–v19
  train/dev files, parts_v4–parts_v19, holdout-v3–v19, bench v1)
  passed before writing: 0 dropped
- independent verification: `verify_v20_holdout.py` (fresh code:
  zero overlap vs all v1–v19 files and v20 parts, PM facts
  re-derived from a fresh pyang wide load, reservation checks on
  every path): **90 checked, 0 errors**

Note: `gen_corpus_v20.py`, `verify_v20_holdout.py` and
`verify_v20_pm.py` were written after the plan commit cc1b979
and are committed with this batch (same as v19); no v20
generation preceded the plan commit.


## Batch 2 — PM breadth (2026-12-01)

Generator: `gen_corpus_v20.py pm`. Interface only: up to 2 NEW
concrete lists per (child segment, normalized path, type)
group, v5–v19 preference order, all twenty-nine reserved lists
excluded (FiveGigabitEthernet, TwoGigabitEthernet,
TwentyFiveGigE, HundredGigE, BDI, Ethernet, BD-VIF, Bundle,
WPAN, Embedded-Service-Engine, Service-Engine, Virtual-WPAN,
AppNav-Compress, L2LISP, Async, GMPLS, LORAWAN, SM,
Group-Async, AppNav-UnCompress, MFR, Virtual-PPP, nve,
PRP-channel, HSR-ring, Wlan-GigabitEthernet, vasileft,
vasiright, Ethernet-Internal).

- generated **377** records, 377 distinct paths, 0 deduped
  (exactly the plan's 377 group-arithmetic maximum)
- by class (largest): interface 377 (storm-control 244, ip
  17, standby 24, l2protocol-tunnel 29, ipv6 4, redundancy 12,
  backup 6, uplink-extension 6, ntp 12, access-session 1, …)
- splits: train 217 / dev 160 (group-ordered, quota 160)
- yangson drops: n/a — PM facts are pyang-only; no instance was
  arbitrated in this tranche and the scoped library is
  unmodified
- independent verification `verify_v20_pm.py` (facts
  re-derived from a fresh pyang load, overlap + reservation +
  used-path checks against every v1–v19 file and holdout-v20):
  **377 checked, 0 errors** on the first run — no new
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

`gen_corpus_v20.py finalize` assembled the PM part (377
records) into `train_v20_additions.jsonl` (**217**) and
`dev_v20_additions.jsonl` (**160**) and wrote
`manifest_v20_addendum.json`. All additions are path_meaning.

Strict coverage (v3_coverage.py accounting, file set = v19 set +
v20 train/dev additions): **74,530 → 74,907 raw** and **39,596 →
39,596 normalized** (of 154,052 / 68,248 eligible; 74,907 raw =
97.2% of the 77,026-path 50% goal). Raw rises by exactly the
377 new paths; normalized is unchanged because every v20
record is a further concrete list under a normalized path an
earlier tranche already covered — this tranche buys raw-leaf
depth, not new normalized breadth, exactly as the plan's group
arithmetic implied.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v20 (gated in-generator; independently verified by
verify_v20_pm.py / verify_v20_holdout.py). Git freeze check:
since the v19 finalize commit 0373793, only v20 files were
created — no v1–v19 corpus file, generator, or the scoped
library was touched (the untracked docs/CLARIFY_BENCHMARK_SCOPE.md
and outputs/ entries predate this build and are unrelated).

Corpus totals after v20: **train 77,080 + 217 = 77,297**;
dev (incl. base) 3,046 + 160 = 3,206; holdouts 250 (v3) + 223
(v4) + 307 (v5) + 162 (v6) + 90 (v7) + 90 (v8) + 90 (v9) + 90
(v10) + 90 (v11) + 90 (v12) + 90 (v13) + 90 (v14) + 90 (v15) +
90 (v16) + 90 (v17) + 90 (v18) + 90 (v19) + 90 (v20) = 2,202.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified), VRF_DEF_MUST, NO_RENDERER for PV on the new
families. Remaining breadth for later tranches (recounted after
v20): 20,335 interface facts remain unused — only 25
train-eligible in 24 (segment, normalized, type) groups (a
further tranche at the same 2-per-group rate yields exactly
25 — PM interface train breadth is effectively exhausted),
20,310 at the twenty-nine reserved lists (holdout-only), plus
the 2,300 non-interface facts in the v5/v6 reserved hash
slices and IV/SR/TE/RS depth for the families PM-covered in
v5–v20. Token counts not computed (tokenizer file absent on
this VM, same as v4–v19).
