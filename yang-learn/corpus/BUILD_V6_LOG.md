# Corpus v6 build log — BREADTH tranche 4 (PM-focused)

Plan: `yang-learn/CORPUS_V6_PLAN.md` (commit 6f591df, before any
v6 generation). Direction: Avinash, in chat 2026-11-30 — focus
only on generating the dataset, do not wait for Codex's review.
Launched by the hourly self-check 2026-11-30 ~20:25 PT. Method:
pyang facts only; scoped yangson library unmodified (B1 stands,
BGP/RIP PM-only); this tranche is PM-only by scope. $0 spend, no
training, no publishing.

Baseline (line-counted 2026-11-30): train 31,832 (v1 1,047 + v2
371 + v3 2,782 + v4 5,213 + v5 22,419); dev additions 806;
holdouts 250 (v3) + 223 (v4) + 307 (v5). Coverage after v5:
27,063 raw / 23,593 normalized of 154,052 / 68,248 eligible
(35.1% of the 77,026-path 50% goal).

Inventory (measured pre-generation): wide facts 99,491; PM paths
used by v1–v5: 27,697; remaining 72,205 (interface 53,821,
non-interface 18,384 — largest: router/bgp 9,264, policy 1,378,
router/nhrp 1,197, router/lisp+lisp-list 2,023,
router/router-eigrp 997, crypto 624, template 612,
router/isis+isis-container 852, voice 459).

Reservations (plan §2, fixed before generation): holdout
interface lists TwentyFiveGigE + HundredGigE (fresh for v6);
FiveGigabitEthernet + TwoGigabitEthernet stay train-excluded
(holdout-v5 lists); non-interface holdout slice sha256 mod 23 == 0
and mod 17 != 0 (disjoint from v5's mod-17 slice); train excludes
both slices; ambiguous ATM load-interval path stays excluded.

## Batch 1 — Holdout-v6 (2026-11-30)

Generator: `gen_corpus_v6.py holdout`. PM only, from reserved
material only (plan §2): interface lists TwentyFiveGigE +
HundredGigE (90 records, 1 per (child segment, normalized fact,
type) group) + non-interface mod-23 slice (72 records, up to 6
per class).

- total **162**: all path_meaning
- zero-overlap gate inside the generator (against all v1–v5
  train/dev files, parts_v4/parts_v5, holdout-v3/v4/v5, bench v1)
  passed before writing: 0 dropped
- independent verification: `verify_v6_holdout.py` (fresh code:
  zero overlap vs all v1–v5 files and v6 parts, PM facts
  re-derived from a fresh pyang wide load, reservation checks on
  every path): **162 checked, 0 errors**

## Batch 2 — PM breadth (2026-11-30)

Generator: `gen_corpus_v6.py pm`. Non-interface: ALL remaining
train-eligible facts under v5's `class5` scoping with v5's caps
lifted (priority order within class unchanged). Interface: up to
2 NEW concrete lists per (child segment, normalized path, type)
group, v5 preference order, all four reserved lists excluded.

- generated **19,892** records, 19,892 distinct paths, 0 deduped
  (below the plan's 25,000–35,000 estimate: the interface side has
  ~1,945 (segment, normalized, type) groups, so 2 per group =
  3,889; the other ~49,900 remaining interface facts are further
  concrete lists for those same groups, available to later
  tranches at the same 2-per-group-per-tranche rate)
- by class (largest): bgp_other 8,354 (PM-only, B1), lisp 1,822,
  policy 1,215, router_nhrp 1,063, router_router_eigrp 901,
  router_isis 751, crypto 558, template 520, voice 402, tail
  classes 417, interface 3,889 (storm-control 818, ip 510,
  ospfv3 438, ipv6 316, service 200, isis 196, …)
- splits: train 19,732 / dev 160 (group-ordered, quota 160)
- yangson drops: n/a — PM facts are pyang-only; no instance was
  arbitrated in this tranche and the scoped library is unmodified
- independent verification `verify_v6_pm.py` (facts re-derived
  from a fresh pyang load, overlap + reservation + used-path
  checks against every v1–v5 file and holdout-v6): **19,892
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

`gen_corpus_v6.py finalize` assembled the PM part (19,892
records) into `train_v6_additions.jsonl` (**19,732**) and
`dev_v6_additions.jsonl` (**160**) and wrote
`manifest_v6_addendum.json`. All additions are path_meaning.

Strict coverage (v3_coverage.py accounting, file set = v5 set +
v6 train/dev additions): **27,063 → 46,951 raw** and
**23,593 → 39,596 normalized** (of 154,052 / 68,248 eligible;
46,951 raw = 60.9% of the 77,026-path 50% goal).

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v6 (gated in-generator; independently verified by
verify_v6_pm.py / verify_v6_holdout.py). Git freeze check: since
the v5 finalize commit b1ca234, only v6 files were created — no
v1–v5 corpus file, generator, or the scoped library was touched.

Corpus totals after v6: **train 31,832 + 19,732 = 51,564**;
dev additions 806 + 160 = 966; holdouts 250 (v3) + 223 (v4) +
307 (v5) + 162 (v6) = 942.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified), VRF_DEF_MUST, NO_RENDERER for PV on the new
families. Remaining breadth for later tranches: ~49,900 interface
facts (further concrete lists per group), plus IV/SR/TE/RS depth
for the families PM-covered here and in v5. Token counts not
computed (tokenizer file absent on this VM, same as v4/v5).
