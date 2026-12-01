# Corpus v21 build log — BREADTH tranche 19 (PM-focused, interface-only, FINAL PM train sweep)

Plan: `yang-learn/CORPUS_V21_PLAN.md` (commit df16034, before any
v21 generation). Direction: Avinash, in chat 2026-11-30 — focus
only on generating the dataset, do not wait for Codex's review.
Launched by the hourly self-check 2026-12-01 ~14:25 PT. Method:
pyang facts only; scoped yangson library unmodified (B1 stands,
BGP/RIP PM-only); this tranche is PM-only by scope. $0 spend, no
training, no publishing.

Baseline (line-counted 2026-12-01): train 77,297 (v1 1,047 + v2
371 + v3 2,782 + v4 5,213 + v5 22,419 + v6 19,732 + v7 3,562 +
v8 3,508 + v9 3,283 + v10 2,833 + v11 2,317 + v12 1,626 + v13
1,280 + v14 1,244 + v15 1,244 + v16 1,231 + v17 1,217 + v18
1,203 + v19 968 + v20 217); dev (incl. base) 3,206; holdouts 250
(v3) + 223 (v4) + 307 (v5) + 162 (v6) + 90 (v7) + 90 (v8) + 90
(v9) + 90 (v10) + 90 (v11) + 90 (v12) + 90 (v13) + 90 (v14) + 90
(v15) + 90 (v16) + 90 (v17) + 90 (v18) + 90 (v19) + 90 (v20) =
2,202.
Coverage after v20: 74,907 raw / 39,596 normalized of 154,052 /
68,248 eligible (97.2% of the 77,026-path 50% goal).

Inventory (measured pre-generation, plan §1): wide facts
99,491; PM paths used by v1–v20: 76,985; remaining 22,635
(interface 20,335, non-interface 2,300 — ALL 2,300 in the v5
mod-17 / v6 mod-23 reserved hash slices, re-verified 0 outside,
so non-interface train breadth remains exhausted). Interface
train-eligible (twenty-nine reserved lists excluded): 25
facts in 24 (segment, normalized, type) groups → at most
25 records at 2 new concrete lists per group (exactly the
v20 log's prediction). This is the final PM interface train
sweep.

Reservations (plan §2, fixed before generation): holdout
interface lists TwoGigabitEthernet + Ethernet — both ALREADY
train-excluded (holdout-v5 / holdout-v7–v8 lists respectively),
chosen because no fresh 45+45 reservation is possible any
more and because they have the fewest PM paths used so far
among the already-reserved lists (45 distinct used paths
each; remaining groups 1,808 / 1,223 respectively, ties broken
by largest remaining-group count). NO_TRAIN_LISTS is
therefore unchanged from v20 (twenty-nine lists):
FiveGigabitEthernet, TwoGigabitEthernet, TwentyFiveGigE,
HundredGigE, BDI, Ethernet, BD-VIF, Bundle, WPAN,
Embedded-Service-Engine, Service-Engine, Virtual-WPAN,
AppNav-Compress, L2LISP, Async, GMPLS, LORAWAN, SM,
Group-Async, AppNav-UnCompress, MFR, Virtual-PPP, nve,
PRP-channel, HSR-ring, Wlan-GigabitEthernet, vasileft,
vasiright, Ethernet-Internal; both ambiguous ATM
load-interval paths stay excluded.
Holdout-v21 sizing: 45 per list (plan §2, so both lists are
represented).

Split-quota deviation (plan §3, disclosed): the PM batch uses
a scaled dev quota of 5 instead of the established fixed 160,
because 160 would send all 25 records to dev and leave zero
train additions; the group-ordered split mechanism is
unchanged.


## Batch 1 — Holdout-v21 (2026-12-01)

Generator: `gen_corpus_v21.py holdout`. PM only, from reserved
material only (plan §2): interface lists TwoGigabitEthernet +
Ethernet (45 records per list, 1 per (child segment, normalized
fact, type) group, capped by priority order).

- total **90**: all path_meaning (Ethernet 45,
  TwoGigabitEthernet 45)
- zero-overlap gate inside the generator (against all v1–v20
  train/dev files, parts_v4–parts_v20, holdout-v3–v20, bench v1)
  passed before writing: 0 dropped
- independent verification: `verify_v21_holdout.py` (fresh code:
  zero overlap vs all v1–v20 files and v21 parts, PM facts
  re-derived from a fresh pyang wide load, reservation checks on
  every path): **90 checked, 0 errors**

Note: `gen_corpus_v21.py`, `verify_v21_holdout.py` and
`verify_v21_pm.py` were written after the plan commit df16034
and are committed with this batch (same as v20); no v21
generation preceded the plan commit.


## Batch 2 — PM breadth, FINAL sweep (2026-12-01)

Generator: `gen_corpus_v21.py pm`. Interface only: up to 2 NEW
concrete lists per (child segment, normalized path, type)
group, v5–v20 preference order, all twenty-nine reserved lists
excluded (FiveGigabitEthernet, TwoGigabitEthernet,
TwentyFiveGigE, HundredGigE, BDI, Ethernet, BD-VIF, Bundle,
WPAN, Embedded-Service-Engine, Service-Engine, Virtual-WPAN,
AppNav-Compress, L2LISP, Async, GMPLS, LORAWAN, SM,
Group-Async, AppNav-UnCompress, MFR, Virtual-PPP, nve,
PRP-channel, HSR-ring, Wlan-GigabitEthernet, vasileft,
vasiright, Ethernet-Internal).

- generated **25** records, 25 distinct paths, 0 deduped
  (exactly the plan's 25 group-arithmetic maximum — every
  remaining train-eligible interface fact)
- by class: interface 25 (storm-control 14, ntp 4, redundancy
  2, backup 1, standby 1, punt-control 1, flowcontrol 1,
  uplink-extension 1)
- splits: train 20 / dev 5 (group-ordered, scaled quota 5 —
  plan §3 deviation, disclosed in the plan before generation)
- yangson drops: n/a — PM facts are pyang-only; no instance was
  arbitrated in this tranche and the scoped library is
  unmodified
- independent verification `verify_v21_pm.py` (facts
  re-derived from a fresh pyang load, overlap + reservation +
  used-path checks against every v1–v20 file and holdout-v21):
  **25 checked, 0 errors** on the first run — no new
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

`gen_corpus_v21.py finalize` assembled the PM part (25
records) into `train_v21_additions.jsonl` (**20**) and
`dev_v21_additions.jsonl` (**5**) and wrote
`manifest_v21_addendum.json`. All additions are path_meaning.

Strict coverage (v3_coverage.py accounting, file set = v20 set +
v21 train/dev additions): **74,907 → 74,932 raw** and **39,596 →
39,596 normalized** (of 154,052 / 68,248 eligible; 74,932 raw =
97.3% of the 77,026-path 50% goal). Raw rises by exactly the
25 new paths; normalized is unchanged because every v21
record is a further concrete list under a normalized path an
earlier tranche already covered — this tranche buys the last
raw-leaf depth, not new normalized breadth, exactly as the
plan's group arithmetic implied.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v21 (gated in-generator; independently verified by
verify_v21_pm.py / verify_v21_holdout.py). Git freeze check:
since the v20 finalize commit c32f545, only v21 files were
created — no v1–v20 corpus file, generator, or the scoped
library was touched (the untracked docs/CLARIFY_BENCHMARK_SCOPE.md
and outputs/ entries predate this build and are unrelated).

Corpus totals after v21: **train 77,297 + 20 = 77,317**;
dev (incl. base) 3,206 + 5 = 3,211; holdouts 250 (v3) + 223
(v4) + 307 (v5) + 162 (v6) + 90 (v7) + 90 (v8) + 90 (v9) + 90
(v10) + 90 (v11) + 90 (v12) + 90 (v13) + 90 (v14) + 90 (v15) +
90 (v16) + 90 (v17) + 90 (v18) + 90 (v19) + 90 (v20) + 90
(v21) = 2,292.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified), VRF_DEF_MUST, NO_RENDERER for PV on the new
families. Remaining breadth for later tranches (recounted after
v21, fresh probe): **PM train breadth is EXHAUSTED** — 0
train-eligible interface facts remain and 0 non-interface facts
sit outside the reserved hash slices. What remains is
holdout-only / depth material: 20,220 interface facts at the
twenty-nine reserved lists (holdout-only; reusing them for
train would break holdout disjointness), the 2,300
non-interface facts in the v5/v6 reserved hash slices (same
caveat), and IV/SR/TE/RS depth for the families PM-covered in
v5–v21 (new yangson probes required per family, plan-first).
Token counts not computed (tokenizer file absent on this VM,
same as v4–v20).
