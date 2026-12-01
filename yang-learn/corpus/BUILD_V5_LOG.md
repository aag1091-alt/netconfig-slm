# Corpus v5 build log — BREADTH tranche 3

Plan: `yang-learn/CORPUS_V5_PLAN.md`. Corpora v1–v4 are frozen;
nothing below modifies an earlier file. Accounting by
`v3_coverage.py` (baseline after v4: 4,874 raw / 4,053 normalized
of 154,052 / 68,248 eligible; goal 77,026 raw; re-verified
2026-11-30 before this build).

## Batch 0 — plan, inventory, probes (2026-11-30)

No records generated. Inventory (pyang wide load, eligible
constrained facts): 99,210 total, 94,284 unused by v1–v4 PM.
Largest remaining: interface storm-control 21,677 facts (409
normalized), BGP 9,970 (PM-only, B1), interface ip/ipv6 at lists
beyond v4's two-per-fact ≈11,204, interface ospfv3 4,818,
/native/ip other ≈2,234, policy 1,784, router nhrp/eigrp/lisp
≈5,100, ip/sla 887, crypto 880, template 862. Full table in
CORPUS_V5_PLAN.md §1.

Yangson probes (scoped library, unmodified): Cisco-IOS-XE-ospfv3
IS in the library. OSPFv3 router is a list keyed by `id`
(qualified container required); id 0 → YangTypeError at /id};
area "0.0.0.300" → RawTypeError (union) at /area-id};
default-cost 16777215 → YangTypeError at /default-cost};
packet-size 100 → YangTypeError at /packet-size}; default-cost
under area 0 → SchemaError member-not-allowed (when-gated to
stub/nssa areas) — class AREA0_COST_WHEN. GO for OSPFv3 IV/SR/TE.

Reservations fixed before generation (plan §3): holdout
interface lists FiveGigabitEthernet + TwoGigabitEthernet (all
segments); non-interface PM reservation hash sha256(path) mod 17
== 0; OSPFv3 holdout pid 65000, areas 50 / 0.0.0.50; RS train
P23–P28, holdout P29–P30.

Development fixes during batch 1 (labels corrected at the source,
never relabeled after the fact): RS question builders now carry a
per-question scenario index (v4-style context variation) after
intra-file duplicate prompts were caught by the overlap gate
(22 → 0); two duplicated (rising, falling) pairs in P30 were
replaced; SR/TE OSPFv3 edits now carry keys for every list on the
edit path (the v4 applier selects nested lists from `keys`;
set-cost/set-packet-size initially failed apply-check without
the area-config key and were fixed in the generator).

## Batch 1 — holdout-v5 (generated FIRST, 2026-11-30)

Generator: `gen_corpus_v5.py holdout`. Built ONLY from plan §3
reservations: PM at FiveGigabitEthernet + TwoGigabitEthernet
across all interface child segments (90) + reserved-hash
non-interface facts (72); OSPFv3 IV (17) + SR/TE (8) on pid
65000 / areas 50 + 0.0.0.50; RS profiles P29/P30 (120).

- total **307**: PM 162, RS 120, IV 17, SR 4, TE 4
- yangson drops: 0 (IV and SR/TE all arbitrated, apply-checks
  passed)
- zero-overlap gate inside the generator (against all v1–v5
  train/dev files, holdout-v3, holdout-v4, bench v1) passed
  before writing
- independent verification: `verify_v5_holdout.py` (fresh code:
  zero overlap vs all v1–v5 files, PM facts re-derived from a
  fresh pyang wide load, IV/SR/TE re-validated with raw yangson
  via the stored instances, SR/TE re-applied with the independent
  applier from verify_v4_srte, RS verdicts re-evaluated from the
  prompt text): **307 checked, 0 errors**

## Batch 2 — PM breadth (2026-11-30)

Generator: `gen_corpus_v5.py pm`. Interface facts grouped by
(child segment, normalized path, type), up to 2 NEW concrete
lists per normalized fact at train lists only; non-interface
classes per plan §2 caps (bgp_other 700 PM-only under B1, policy
400, nhrp/eigrp/lisp/isis 300 each, crypto/template 250, voice
200, dial-peer 300, ip_other uncapped, ospfv3_router 570 after
reserved-hash exclusion, ipv6_top 617, aaa 379, ~200 long-tail
buckets all-or-150).

- generated **22,199** records, 22,199 distinct paths, 0 deduped
  (plan estimate was 6,500–8,000; the excess is the long tail —
  ~200 small buckets taken whole — plus interface child-segment
  diversity: storm-control 818, Port-channel subtree 1,598,
  ATM 839, LISP/L2LISP ~1,380, MFR 685, Serial 717)
- independent verification `verify_v5_pm.py` (facts re-derived
  from a fresh pyang load, overlap + reservation + used-path
  checks): 1 error — `/native/interface/ATM-subinterface/ATM/
  load-interval` has TWO conflicting leaf definitions in the
  schema (Cisco-IOS-XE-interfaces: uint16 30..600, default 300;
  Cisco-IOS-XE-atm: uint32, no default). A full ambiguity scan
  over all 22,199 PM paths found this is the ONLY ambiguous one.
  The record (V5-PM-3048) was DROPPED, the generator now excludes
  the path, and the re-run reports **22,198 checked, 0 errors**.
  Final PM part: **22,198** records.

## Batch 3 — OSPFv3 IV (2026-11-30)

Generator: `gen_corpus_v5.py iv_o6`. The five probed classes
(id range, area-id union, default-cost range, packet-size range,
area-0 when-gate) with valid controls, two rounds over train
pids {1, 10, 100, 200} and train areas.

- generated 40, yangson drops 0, 4 cross-round prompt collisions
  deduped → **36 final** (22 valid / 14 invalid)
- independent verification `verify_v5_iv.py` (raw yangson
  re-validation of every stored instance + train-domain checks):
  **36 checked, 0 errors**

## Batch 4 — OSPFv3 SR/TE (2026-11-30)

Generator: `gen_corpus_v5.py srte_o6`. Templates set-cost,
add-area, remove-area, set-packet-size × 4 variants, SR+TE pairs;
edits carry keys for every list on the edit path.

- generated **32** (SR 16, TE 16), yangson drops 0, apply-checks
  all passed
- independent verification `verify_v5_srte.py` (yangson
  re-validation of before/after states, independent applier,
  changed/preserved accounting recomputed): **32 checked,
  0 errors**

## Batch 5 — revised-schema profiles P23–P28 (2026-11-30)

Generator: `gen_corpus_v5.py rs`. P23 OSPFv3 design, P24
storm-control, P25 IP SLA, P26 NAT/route-map, P27 VRRP/line,
P28 IPv6 plan; 4 rules × 15 questions each.

- generated **360**, 0 deduped (228 allowed / 132 not allowed)
- independent verification `verify_v5_rs.py` (rule text and
  tested values parsed out of each prompt, verdicts
  re-evaluated with fresh predicates): **360 checked, 0 errors**

## Drops summary (whole build so far)

- yangson validation drops: 0 in every batch
- prompt-collision dedupes: IV 4 (cross-round), all other parts 0
- ambiguous-schema drop: 1 PM record (see batch 2)
- relabels: 0; padding: none
- PV: not generated for the new families — no renderer exists
  for them (reason NO_RENDERER, v4 precedent for OSPF)

## Finalize (2026-11-30)

`gen_corpus_v5.py finalize` assembled the parts (22,626 records)
into `train_v5_additions.jsonl` (**22,419**) and
`dev_v5_additions.jsonl` (**207**) and wrote
`manifest_v5_addendum.json`. Train by family: path_meaning
22,038, revised_schema 335, instance_validity 22,
state_reconstruction 12, typed_edit 12. Dev by family:
path_meaning 160, revised_schema 25, instance_validity 14,
state_reconstruction 4, typed_edit 4.

Strict coverage (v3_coverage.py accounting, file set = v4 set +
v5 train/dev additions): **4,874 → 27,063 raw** and
**4,053 → 23,593 normalized** (of 154,052 / 68,248 eligible;
27,063 raw = 35.1% of the 77,026-path 50% goal).

Final cross-checks: additions' id set equals the union of the
four part files; additions contain 0 internal duplicate prompts
and 0 prompts shared with any earlier file or with holdout-v5.
Git freeze check: since the plan commit, only v5 files were
created or changed — no v1–v4 corpus file, generator, or the
scoped library was touched.

Corpus totals after v5: **train 9,413 + 22,419 = 31,832**;
dev additions 599 + 207 = 806; holdouts 250 (v3) + 223 (v4) +
307 (v5) = 780.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified), VRF_DEF_MUST, NO_RENDERER for PV on the new
families. Token counts not computed (tokenizer file absent on
this VM, same as v4).
