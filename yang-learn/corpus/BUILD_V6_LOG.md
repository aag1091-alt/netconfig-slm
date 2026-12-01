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
