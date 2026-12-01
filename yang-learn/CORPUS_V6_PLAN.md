# Corpus v6 plan — BREADTH tranche 4 (PM-focused)

Status: written 2026-11-30 BEFORE any v6 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
2026-11-30 direction: focus only on generating the dataset, do not
wait for Codex's review, keep working. No Codex gate, no training,
no publishing, $0 spend. Corpus v1–v5 files are FROZEN: no earlier
corpus file, part, manifest, holdout or combined train file is
modified. All v6 work lands as new files: `gen_corpus_v6.py`,
`corpus/parts_v6/`, `corpus/train_v6_additions.jsonl`,
`corpus/dev_v6_additions.jsonl`, `corpus/holdout_v6.jsonl`,
`corpus/BUILD_V6_LOG.md`, `corpus/manifest_v6_addendum.json`,
`verify_v6_pm.py`, `verify_v6_holdout.py`.

Method is v3/v4/v5's, unchanged: facts ONLY from pyang (wide load
via `gen_corpus_v4.wide_facts`); the scoped yangson library
(`yang-learn/scoped-library.json`, 64 modules) stays UNMODIFIED —
blocker B1 stands: Cisco-IOS-XE-bgp/-rip are absent, so BGP/RIP
stay PM-only. This tranche is PM-only by scope: PM needs no yangson
arbitration, and no new IV/SR/TE classes are probed in this tranche
(those remain for later tranches; PV stays NO_RENDERER for the new
families). Every batch is verified by fresh independent checker
code (`verify_v6_*.py`), not the generator's own logic.

Baseline (re-verified 2026-11-30 by line count): corpus total
**31,832 train** (v1 1,047 + v2 371 + v3 2,782 + v4 5,213 + v5
22,419), dev additions 806, holdout-v3 250, holdout-v4 223,
holdout-v5 307. Coverage after v5 (strict, v3_coverage.py):
**27,063 raw / 23,593 normalized** of 154,052 / 68,248 eligible
(goal 77,026 raw = 50%).

## 1. Inventory (measured 2026-11-30, pre-generation, .venv pyang)

Wide-load constrained leaf facts: 99,491 total. Distinct PM paths
already used by v1–v5 (train/dev/holdouts): 27,697. Remaining:
**72,205** — interface 53,821, non-interface 18,384. Largest
remaining non-interface buckets (facts remaining):

| bucket | remaining |
|---|---|
| router/bgp (PM-only, B1) | 9,264 |
| policy | 1,378 |
| router/nhrp | 1,197 |
| router/lisp + lisp-list | 2,023 |
| router/router-eigrp | 997 |
| crypto | 624 |
| template | 612 |
| router/isis + isis-container | 852 |
| voice | 459 |
| long tail (l2vpn, controller, radius, flow, ip/sla, mpls, …) | ~1,100 |

Interface remaining is mostly the 3rd-and-later concrete lists for
normalized facts already sampled at up to 2 lists in v4 and 2 more
in v5, plus lists the earlier train-list preference rarely picked.
v5's caps are the binding constraint on the non-interface side
(bgp_other 700 of ~9,970, policy 400, nhrp/eigrp/lisp/isis 300
each, crypto 250, template 250, voice 200, tail 150/bucket) — v6
lifts those caps (see §4).

## 2. Reservations (fixed BEFORE any train generation)

Holdout-v6 is generated FIRST (batch 1), from reserved material
only; train generation mechanically excludes it:

- **Interface lists**: TwentyFiveGigE + HundredGigE are
  holdout-v6-only (they were excluded from all v5 train; 8 used
  paths each from pre-v5 corpora stay frozen and are excluded by
  the used-path gate). FiveGigabitEthernet + TwoGigabitEthernet
  stay excluded from train (holdout-v5 lists, NOT reused for
  holdout-v6). Train therefore uses none of the four lists.
- **Non-interface PM facts**: facts whose sha256(path) mod 23 == 0
  AND sha256(path) mod 17 != 0 are holdout-v6-reserved (a fresh
  slice, disjoint from the v5 mod-17 reservation). Train PM
  excludes both slices; holdout PM is drawn only from the mod-23
  slice.
- The ambiguous-schema path excluded in v5 stays excluded:
  `/native/interface/ATM-subinterface/ATM/load-interval` (two
  conflicting leaf definitions).
- Holdout-v6 is PM-only, sized like v5's PM holdout component
  (interface: 1 new concrete path per (child segment, normalized
  fact, type) group, capped at 90 by priority order; non-interface:
  up to 6 per class from the reserved slice, capped at 72).
- Holdout-v6 is verified zero prompt overlap against every v1–v6
  train/dev file, holdout-v3/v4/v5, bench v1 and test, in the
  generator AND by independent checker code, before it is
  committed.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v6** — PM from reserved lists/slice only (§2).
2. **PM breadth** — the tranche:
   - Non-interface: ALL remaining train-eligible facts (v5's
     `class5` scoping, caps lifted to uncapped), priority order
     within class unchanged (when/must → pattern → union →
     range/enumeration → other). ip/route, ip/access-list and
     ip/dhcp stay out of scope (complete in earlier tranches,
     class5 returns None — unchanged).
   - Interface: grouped by (child segment, normalized transparent
     path, type); up to **2 NEW concrete lists** per group (paths
     used by v1–v5 excluded, all four reserved lists excluded),
     same preference order as v5 (train lists first, then hash
     rotation filler).
   - Expected ≈25,000–35,000 records (estimate only; the build log
     reports the counted result).
3. **Finalize** — additions assembly, manifest_v6_addendum with
   strict coverage before/after (same file-set convention as v5
   finalize, extended with v6 train+dev additions),
   BUILD_V6_LOG completion, git freeze check on v1–v5 files.

Every batch: generate → prompt dedupe against ALL prior
splits/parts/holdouts → independent verification (fresh checker
per batch) → BUILD_V6_LOG.md entry → commit, direct to main. No
"Co-Authored-By: Muse" trailer on any commit.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: Cisco-IOS-XE-bgp / Cisco-IOS-XE-rip absent from
  the scoped yangson library → no BGP/RIP instance arbitration;
  BGP/RIP proceed PM-only. Library extension NOT done (requires
  re-validating all prior verdicts — a parent/Avinash decision).
- **VRF_DEF_MUST**: VRF static routes need a full /native/vrf
  definition subtree in-state; out of scope, unchanged.
- **NO_RENDERER**: no deterministic CLI renderer for the new
  families → PV skipped for them, unchanged.
- Subtrees whose shapes fail during generation get a reason code
  in BUILD_V6_LOG.md and are skipped, never stalled on.
