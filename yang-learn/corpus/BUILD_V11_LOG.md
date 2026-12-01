# Corpus v11 build log — BREADTH tranche 9 (PM-focused, interface-only)

Plan: `yang-learn/CORPUS_V11_PLAN.md` (commit d5717b5, before any
v11 generation). Direction: Avinash, in chat 2026-11-30 — focus
only on generating the dataset, do not wait for Codex's review.
Launched by the hourly self-check 2026-12-01 ~02:25 PT. Method:
pyang facts only; scoped yangson library unmodified (B1 stands,
BGP/RIP PM-only); this tranche is PM-only by scope. $0 spend, no
training, no publishing.

Baseline (line-counted 2026-12-01): train 64,750 (v1 1,047 + v2
371 + v3 2,782 + v4 5,213 + v5 22,419 + v6 19,732 + v7 3,562 +
v8 3,508 + v9 3,283 + v10 2,833); dev (incl. base) 1,606;
holdouts 250 (v3) + 223 (v4) + 307 (v5) + 162 (v6) + 90 (v7) +
90 (v8) + 90 (v9) + 90 (v10).
Coverage after v10: 60,760 raw / 39,596 normalized of 154,052 /
68,248 eligible (78.9% of the 77,026-path 50% goal).

Inventory (measured pre-generation): wide facts 99,491; PM paths
used by v1–v10: 61,938; remaining 37,683 (interface 35,383,
non-interface 2,300 — ALL 2,300 in the v5 mod-17 / v6 mod-23
reserved hash slices, so non-interface train breadth remains
exhausted). Interface train-eligible (eleven reserved lists
excluded): 21,957 facts in 1,324 (segment, normalized, type)
groups → at most 2,477 records at 2 new concrete lists per group.

Reservations (plan §2, fixed before generation): holdout
interface lists Virtual-WPAN + AppNav-Compress (least-used lists
remaining — 8 and 9 prior PM paths respectively; NO completely
fresh list remains, recorded in the plan); FiveGigabitEthernet +
TwoGigabitEthernet stay train-excluded (holdout-v5 lists);
TwentyFiveGigE + HundredGigE stay train-excluded (holdout-v6
lists); BDI stays train-excluded (holdout-v7 list); BD-VIF +
Ethernet stay train-excluded (holdout-v8 lists); Bundle + WPAN
stay train-excluded (holdout-v9 lists); Embedded-Service-Engine
+ Service-Engine stay train-excluded (holdout-v10 lists);
ambiguous ATM load-interval path stays excluded. Holdout-v11
sizing: 45 per reserved list (plan §2, so both lists are
represented).

## Batch 1 — Holdout-v11 (2026-12-01)

Generator: `gen_corpus_v11.py holdout`. PM only, from reserved
material only (plan §2): interface lists Virtual-WPAN +
AppNav-Compress (45 records per list, 1 per (child segment,
normalized fact, type) group, capped by priority order).

- total **90**: all path_meaning (AppNav-Compress 45,
  Virtual-WPAN 45)
- zero-overlap gate inside the generator (against all v1–v10
  train/dev files, parts_v4–parts_v10, holdout-v3–v10, bench v1)
  passed before writing: 0 dropped
- independent verification: `verify_v11_holdout.py` (fresh code:
  zero overlap vs all v1–v10 files and v11 parts, PM facts
  re-derived from a fresh pyang wide load, reservation checks on
  every path): **90 checked, 0 errors**

## Batch 2 — PM breadth (2026-12-01)

Generator: `gen_corpus_v11.py pm`. Interface only: up to 2 NEW
concrete lists per (child segment, normalized path, type) group,
v5–v10 preference order, all thirteen reserved lists excluded
(FiveGigabitEthernet, TwoGigabitEthernet, TwentyFiveGigE,
HundredGigE, BDI, Ethernet, BD-VIF, Bundle, WPAN,
Embedded-Service-Engine, Service-Engine, Virtual-WPAN,
AppNav-Compress).

- generated **2,477** records, 2,477 distinct paths, 0 deduped
  (exactly the plan's 2,477 group-arithmetic maximum)
- by class (largest): interface 2,477 (storm-control 818, ip
  332, ospfv3 438, ipv6 164, isis 82, service 91, plim 98,
  standby 64, l2protocol-tunnel 60, …)
- splits: train 2,317 / dev 160 (group-ordered, quota 160)
- yangson drops: n/a — PM facts are pyang-only; no instance was
  arbitrated in this tranche and the scoped library is unmodified
- independent verification `verify_v11_pm.py` (facts re-derived
  from a fresh pyang load, overlap + reservation + used-path
  checks against every v1–v10 file and holdout-v11): **2,477
  checked, 0 errors**

## Drops summary (whole build)

- prompt-collision dedupes: 0 (holdout 0, PM 0)
- ambiguous-schema exclusion: the ATM load-interval path stays
  excluded by construction (v5 precedent)
- relabels: 0; padding: none
- PV / IV / SR / TE / RS: not generated in this tranche — PM-only
  scope per plan (no new yangson probes run; NO_RENDERER stands
  for PV on the new families)

## Finalize (2026-12-01)

`gen_corpus_v11.py finalize` assembled the PM part (2,477
records) into `train_v11_additions.jsonl` (**2,317**) and
`dev_v11_additions.jsonl` (**160**) and wrote
`manifest_v11_addendum.json`. All additions are path_meaning.

Strict coverage (v3_coverage.py accounting, file set = v10 set +
v11 train/dev additions): **60,760 → 63,237 raw** and **39,596 →
39,596 normalized** (of 154,052 / 68,248 eligible; 63,237 raw =
82.1% of the 77,026-path 50% goal). Raw rises by exactly the
2,477 new paths; normalized is unchanged because every v11
record is a further concrete list under a normalized path an
earlier tranche already covered — this tranche buys raw-leaf
depth, not new normalized breadth, exactly as the plan's group
arithmetic implied.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v11 (gated in-generator; independently verified by
verify_v11_pm.py / verify_v11_holdout.py). Git freeze check:
since the v10 finalize commit 331885e, only v11 files were
created — no v1–v10 corpus file, generator, or the scoped
library was touched (the untracked docs/CLARIFY_BENCHMARK_SCOPE.md
and outputs/ entries predate this build and are unrelated).

Corpus totals after v11: **train 64,750 + 2,317 = 67,067**;
dev (incl. base) 1,606 + 160 = 1,766; holdouts 250 (v3) + 223
(v4) + 307 (v5) + 162 (v6) + 90 (v7) + 90 (v8) + 90 (v9) + 90
(v10) + 90 (v11) = 1,392.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified), VRF_DEF_MUST, NO_RENDERER for PV on the new
families. Remaining breadth for later tranches (recounted after
v11): 32,816 interface facts remain unused — 18,137
train-eligible in 1,040 (segment, normalized, type) groups (next
tranche at the same 2-per-group rate yields ≈1,786), 14,679 at
the thirteen reserved lists (holdout-only), plus the 2,300
non-interface facts in the v5/v6 reserved hash slices and
IV/SR/TE/RS depth for the families PM-covered in v5–v11. Token
counts not computed (tokenizer file absent on this VM, same as
v4–v10).
