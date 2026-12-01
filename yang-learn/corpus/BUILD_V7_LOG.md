# Corpus v7 build log — BREADTH tranche 5 (PM-focused, interface-only)

Plan: `yang-learn/CORPUS_V7_PLAN.md` (commit 735f87f, before any
v7 generation). Direction: Avinash, in chat 2026-11-30 — focus
only on generating the dataset, do not wait for Codex's review.
Launched by the hourly self-check 2026-11-30 ~21:25 PT. Method:
pyang facts only; scoped yangson library unmodified (B1 stands,
BGP/RIP PM-only); this tranche is PM-only by scope. $0 spend, no
training, no publishing.

Baseline (line-counted 2026-11-30): train 51,564 (v1 1,047 + v2
371 + v3 2,782 + v4 5,213 + v5 22,419 + v6 19,732); dev additions
966; holdouts 250 (v3) + 223 (v4) + 307 (v5) + 162 (v6).
Coverage after v6: 46,951 raw / 39,596 normalized of 154,052 /
68,248 eligible (60.9% of the 77,026-path 50% goal).

Inventory (measured pre-generation): wide facts 99,491; PM paths
used by v1–v6: 47,752; remaining 51,869 (interface 49,569,
non-interface 2,300 — ALL 2,300 in the v5 mod-17 / v6 mod-23
reserved hash slices, so non-interface train breadth is
exhausted). Interface train-eligible (four prior reserved lists
excluded): 42,460 facts in 1,875 (segment, normalized, type)
groups → at most 3,725 records at 2 new concrete lists per group.

Reservations (plan §2, fixed before generation): holdout
interface lists BDI + Ethernet (fresh — never used in any prior
train/dev/holdout/bench file, verified by PM-path scan and
full-text scan); FiveGigabitEthernet + TwoGigabitEthernet stay
train-excluded (holdout-v5 lists); TwentyFiveGigE + HundredGigE
stay train-excluded (holdout-v6 lists); ambiguous ATM
load-interval path stays excluded.

## Batch 1 — Holdout-v7 (2026-11-30)

Generator: `gen_corpus_v7.py holdout`. PM only, from reserved
material only (plan §2): interface lists BDI + Ethernet (90
records, 1 per (child segment, normalized fact, type) group,
capped at 90 by priority order).

- total **90**: all path_meaning
- zero-overlap gate inside the generator (against all v1–v6
  train/dev files, parts_v4/parts_v5/parts_v6, holdout-v3/v4/v5/v6,
  bench v1) passed before writing: 0 dropped
- independent verification: `verify_v7_holdout.py` (fresh code:
  zero overlap vs all v1–v6 files and v7 parts, PM facts
  re-derived from a fresh pyang wide load, reservation checks on
  every path): **90 checked, 0 errors**

## Batch 2 — PM breadth (2026-11-30)

Generator: `gen_corpus_v7.py pm`. Interface only: up to 2 NEW
concrete lists per (child segment, normalized path, type) group,
v5/v6 preference order, all six reserved lists excluded
(FiveGigabitEthernet, TwoGigabitEthernet, TwentyFiveGigE,
HundredGigE, BDI, Ethernet).

- generated **3,722** records, 3,722 distinct paths, 0 deduped
  (3 below the plan's 3,725 group-arithmetic maximum — three
  groups yielded a single new list after all exclusions)
- by class (largest): interface 3,722 (storm-control 818, ip 510,
  ospfv3 438, ipv6 316, service 200, isis 192, ethernet 112,
  plim 98, switchport-config 98, l2protocol-tunnel 88, vrrp 86,
  authentication 72, standby 64, …)
- splits: train 3,562 / dev 160 (group-ordered, quota 160)
- yangson drops: n/a — PM facts are pyang-only; no instance was
  arbitrated in this tranche and the scoped library is unmodified
- independent verification `verify_v7_pm.py` (facts re-derived
  from a fresh pyang load, overlap + reservation + used-path
  checks against every v1–v6 file and holdout-v7): **3,722
  checked, 0 errors**

## Drops summary (whole build)

- prompt-collision dedupes: 0 (holdout 0, PM 0)
- ambiguous-schema exclusion: the ATM load-interval path stays
  excluded by construction (v5 precedent)
- relabels: 0; padding: none
- PV / IV / SR / TE / RS: not generated in this tranche — PM-only
  scope per plan (no new yangson probes run; NO_RENDERER stands
  for PV on the new families)

## Finalize (2026-11-30)

`gen_corpus_v7.py finalize` assembled the PM part (3,722
records) into `train_v7_additions.jsonl` (**3,562**) and
`dev_v7_additions.jsonl` (**160**) and wrote
`manifest_v7_addendum.json`. All additions are path_meaning.

Strict coverage (v3_coverage.py accounting, file set = v6 set +
v7 train/dev additions): **46,951 → 50,668 raw** and **39,596 →
39,596 normalized** (of 154,052 / 68,248 eligible; 50,668 raw =
65.8% of the 77,026-path 50% goal). Raw rises by 3,717 of the
3,722 new paths (5 were already covered by non-PM evidence in the
base files); normalized is unchanged because every v7 record is
a further concrete list under a normalized path an earlier
tranche already covered — this tranche buys raw-leaf depth, not
new normalized breadth, exactly as the plan's group arithmetic
implied.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v7 (gated in-generator; independently verified by
verify_v7_pm.py / verify_v7_holdout.py). Git freeze check: since
the v5 finalize commit b1ca234, only v6 and v7 files were
created — no v1–v5 corpus file, generator, or the scoped library
was touched (v6's own freeze check covers b1ca234 → v6).

Corpus totals after v7: **train 51,564 + 3,562 = 55,126**;
dev additions 966 + 160 = 1,126; holdouts 250 (v3) + 223 (v4) +
307 (v5) + 162 (v6) + 90 (v7) = 1,032.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified), VRF_DEF_MUST, NO_RENDERER for PV on the new
families. Remaining breadth for later tranches (recounted after
v7): 45,757 interface facts remain unused — 35,929 train-eligible
in 1,841 (segment, normalized, type) groups (next tranche at the
same 2-per-group rate yields ≈3,668), 9,828 at the six reserved
lists (holdout-only), plus the 2,300 non-interface facts in the
v5/v6 reserved hash slices and IV/SR/TE/RS depth for the families
PM-covered in v5–v7. Token counts not computed (tokenizer file
absent on this VM, same as v4/v5/v6).
