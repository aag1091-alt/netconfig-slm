# Corpus v55 plan — DEPTH tranche 53 (IV + SR/TE, OSPFv3 rest-of-tree)

Status: written 2026-12-04 BEFORE any v55 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. All probed maps named in
BUILD_V54_LOG are exhausted (policy v49–v52, LISP v53/v54, plus the
earlier IS-IS, crypto, SNMP, AAA full depth), so this tranche opens
NEW arbitrable ground per the v54 log's remaining-frontiers note:
fresh yangson probes into un-probed subtrees of other families.
RS profiles over this ground are deferred to v56 (the v53→v54
pattern). No Codex gate. Corpus v1–v54 files are FROZEN. All v55
work lands as new files: `gen_corpus_v55.py`,
`corpus/parts_v55/`, `corpus/instances_v55/`,
`corpus/train_v55_additions.jsonl`,
`corpus/dev_v55_additions.jsonl`, `corpus/holdout_v55.jsonl`,
`corpus/BUILD_V55_LOG.md`, `corpus/manifest_v55_addendum.json`,
`verify_v55_holdout.py`, `verify_v55_iv.py`, `verify_v55_srte.py`
(+ `verify_v55_common.py`).

Method is v53's, unchanged: facts ONLY from pyang (wide load via
`gen_corpus_v4.wide_facts`); verdicts ONLY from yangson against
the scoped library (`scoped-library.json`, 64 modules, UNMODIFIED
— blocker B1 stands: BGP/RIP PM-only). States are built by a
generic chain-driven builder (the v49/v53 pattern, generalized in
the probe to qualify each node's JSON key iff its defining module
differs from its parent's — the rule the v32 AAA note and the v5
OSPFv3 shapes both follow): each class carries its pyang schema
chain (containers/lists/keys, choice and case nodes elided in
instance JSON exactly as yangson expects), and states are built
by walking the chain. Intended labels yangson disagrees with are
DROPPED and reported, never relabeled. Every batch is verified by
fresh independent checker code (`verify_v55_*.py`). PV is skipped
(NO_RENDERER for OSPFv3, the v5 precedent).

Subtree choice: `/native/router/ospfv3` rest-of-tree. v5 gave
IV/SR/TE depth to exactly four classes of this tree (process id,
area-id union, area default-cost, area packet-size) plus RS
P23–P28; the remaining ~960-fact tree was never probed for depth.
The OSPFv3 module (Cisco-IOS-XE-ospfv3, + deviation) IS in the
scoped library, so arbitration is possible in principle.
Alternatives probed and rejected at plan time (§1): EIGRP
(`/native/router/router-eigrp`) and NHRP (`/native/router/nhrp`)
have NO module in the scoped library (Cisco-IOS-XE-eigrp /
Cisco-IOS-XE-nhrp absent — the B1 situation, PM-only by the same
rule as BGP/RIP); `/native/ip/arp` (9 candidates) and
`/native/ip/sla` (774 candidates) probed 0 GO — every valid state
rejected with RawMemberError at `Cisco-IOS-XE-ip:ip`, a module
likewise absent from the scoped library. `/native/router/
router-ospf` rest-of-tree probed 166 GO / 172 NO-GO (141 SR/TE
eligible) and remains available as a future frontier; OSPFv3 was
chosen first because it is the larger arbitrable remainder and
its process/area shapes already have v5 precedent in this corpus.

Baseline (verified 2026-12-04 by line count): corpus total
**89,983 train**, dev (incl. base) 4,049, holdouts total 6,517.
Coverage after v54 (strict, v3_coverage.py): **75,034 raw /
39,698 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 75,034 = 97.4% of the goal). This is a DEPTH tranche over
leaves already PM-evidenced (the ospfv3 tree was PM-covered in
v4/v5), so coverage is expected to stay ~flat — the gain is
instance-family depth, reported as such.

## 1. Yangson arbitration probes (run pre-generation, 2026-12-04)

Candidate supply: the wide pyang facts under
`/native/router/ospfv3/` (transparent form) with a range or
enumeration type, no must/when, no union — the v53 §1 filter —
excluding the four classes v5 used (process id, area-config
area-id / default-cost / packet-size): **589 candidates**
measured. Probed with `gen_corpus.run_validator` (yangson,
scoped library, unmodified), ~2,356 instances (per class: both
range-boundary bads or the enumeration bad, plus two valid
values), states built by the chain-driven builder with
train-context key dummies (process id 1, area-id 10.2.2.2).
**222 classes arbitrated exactly as intended** (every bad
rejected with an error citing the target leaf node, every good
accepted); **367 NO-GO**, excluded at plan time: every NO-GO is
a valid-state rejection — 259 SemanticError (sibling must/when
cross-constraints the minimal chain state does not satisfy, e.g.
filter-list / distribute-list companions), 60 SchemaError, 36
RawMemberError, 12 RawTypeError, concentrated in the deeper
address-family subtrees (363 of 367 under `address-family/`).
No class was relabelled and no state was enriched to rescue a
NO-GO class — the v53 discipline.

SR/TE eligibility (the v49 §3 filter): the target leaf is a list
key in 5 classes (KEY-TARGET) and a choice/case node appears in
the chain of 17 further classes — those **22 classes are
IV-only** here, disclosed, not padded. The remaining **200 plain
classes** (no key target, no choice/case in chain) are IV +
SR/TE eligible.

GO classes (all under `/native/router/ospfv3`, the ospfv3 list
itself present as `Cisco-IOS-XE-ospfv3:ospfv3`; type from pyang
wide facts, leaf must/when-free in every case; "plain" = IV +
SR/TE eligible):

- `/native/router/ospfv3/address-family/ipv4/unicast/area-config/packet-size` — uint32 range 576..10000 — range, bads [575, 10001], valids [576, 10000, 5288, 577, 9999] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/area-config/range/cost` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/authentication/mode` — enumeration {deployment, normal, strict} — enumeration, bad ['bogus-value'], valids ['deployment', 'normal', 'strict'] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/auto-cost/reference-bandwidth` — uint32 range 1..4294967 — range, bads [0, 4294968], valids [1, 4294967, 2147484, 2, 4294966] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/default-information/originate/metric` — uint32 range 1..16777214 — range, bads [0, 16777215], valids [1, 16777214, 8388607, 2, 16777213] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/default-information/originate/metric-type` — ios-types:ospf-metric-type range 1..2 -> uint32 range 1..2 — range, bads [0, 3], valids [1, 2] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/default-metric` — uint32 range 1..16777214 — range, bads [0, 16777215], valids [1, 16777214, 8388607, 2, 16777213] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/distance-ipv4/distance` — uint32 range 1..255 — range, bads [0, 256], valids [1, 255, 128, 2, 254] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/distance-ipv4/ospf/external` — uint32 range 1..254 — range, bads [0, 255], valids [1, 254, 127, 2, 253] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/distance-ipv4/ospf/inter-area` — uint32 range 1..254 — range, bads [0, 255], valids [1, 254, 127, 2, 253] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/distance-ipv4/ospf/intra-area` — uint32 range 1..254 — range, bads [0, 255], valids [1, 254, 127, 2, 253] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/event-log/size` — uint32 range 1..65534 — range, bads [0, 65535], valids [1, 65534, 32767, 2, 65533] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/graceful-restart/restart-interval` — uint16 range 1..1800 — range, bads [0, 1801], valids [1, 1800, 900, 2, 1799] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/manet/hello` — enumeration {unicast, multicast} — enumeration, bad ['bogus-value'], valids ['unicast', 'multicast'] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/manet/peering/selective/redundancy` — uint8 range 0..10 — range, bads [-1, 11], valids [0, 10, 5, 1, 9] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/manet/willingness` — uint8 range 0..255 — range, bads [-1, 256], valids [0, 255, 127, 1, 254] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/max-metric/router-lsa-config/external-lsa/metric` — uint32 range 1..16777215 — range, bads [0, 16777216], valids [1, 16777215, 8388608, 2, 16777214] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/max-metric/router-lsa-config/inter-area-lsas/metric` — uint32 range 1..16777215 — range, bads [0, 16777216], valids [1, 16777215, 8388608, 2, 16777214] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/max-metric/router-lsa-config/on-startup/time` — uint32 range 5..86400 — range, bads [4, 86401], valids [5, 86400, 43202, 6, 86399] — choice/case in chain (IV-only)
- `/native/router/ospfv3/address-family/ipv4/unicast/maximum-paths` — uint32 range 1..32 — range, bads [0, 33], valids [1, 32, 16, 2, 31] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/maximum-paths-config/max-paths` — uint32 range 1..32 — range, bads [0, 33], valids [1, 32, 16, 2, 31] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/application/redist-options/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/application/redist-options/metric-type` — enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/application/redist-options/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/bgp/redist-options/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/bgp/redist-options/metric-type` — enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/bgp/redist-options/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/connected/redist-options/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/connected/redist-options/metric-type` — enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/connected/redist-options/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/eigrp-config/as-number` — uint32 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — KEY-TARGET (IV-only)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/eigrp-config/redist-options/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/eigrp-config/redist-options/metric-type` — enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/eigrp-config/redist-options/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/isis/isis-area/isis-level-routes` — enumeration {level-1, level-2, level-1-2} — enumeration, bad ['bogus-value'], valids ['level-1', 'level-2', 'level-1-2'] — choice/case in chain (IV-only)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/isis/isis-area/redist-options/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — choice/case in chain (IV-only)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/isis/isis-area/redist-options/metric-type` — enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — choice/case in chain (IV-only)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/isis/isis-area/redist-options/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — choice/case in chain (IV-only)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/isis/isis-level-routes` — enumeration {level-1, level-2, level-1-2} — enumeration, bad ['bogus-value'], valids ['level-1', 'level-2', 'level-1-2'] — choice/case in chain (IV-only)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/isis/redist-options/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/isis/redist-options/metric-type` — enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/isis/redist-options/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/iso-igrp/iso-igrp-container/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/iso-igrp/iso-igrp-container/metric-type` — enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/iso-igrp/iso-igrp-container/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/lisp-config/redist-options/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/lisp-config/redist-options/metric-type` — enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/lisp-config/redist-options/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/maximum-prefix/threshold-warning-only-container/threshold` — uint32 range 1..100 — range, bads [0, 101], valids [1, 100, 50, 2, 99] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/mobile/redist-options/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/mobile/redist-options/metric-type` — enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/mobile/redist-options/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/odr/redist-options/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/odr/redist-options/metric-type` — enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/odr/redist-options/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/omp/redist-options/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/omp/redist-options/metric-type` — enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/omp/redist-options/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/ospf/id` — uint32 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — KEY-TARGET (IV-only)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/ospf/match/external/external-routes` — enumeration {1, 2} -> enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/ospf/match/external/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/ospf/match/external/metric-type` — enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/ospf/match/external/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/ospf/match/internal/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/ospf/match/internal/metric-type` — enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/ospf/match/internal/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/ospf/match/nssa-external/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/ospf/match/nssa-external/metric-type` — enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/ospf/match/nssa-external/nssa-external-routes` — enumeration {1, 2} -> enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/ospf/match/nssa-external/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/ospf/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/ospf/metric-type` — enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/ospf/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/ospfv3/id` — uint32 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — KEY-TARGET (IV-only)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/ospfv3/match/external/external-routes` — enumeration {1, 2} -> enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/ospfv3/match/external/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/ospfv3/match/external/metric-type` — enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/ospfv3/match/external/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/ospfv3/match/internal/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/ospfv3/match/internal/metric-type` — enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/ospfv3/match/internal/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/ospfv3/match/nssa-external/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/ospfv3/match/nssa-external/metric-type` — enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/ospfv3/match/nssa-external/nssa-external-routes` — enumeration {1, 2} -> enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/ospfv3/match/nssa-external/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/ospfv3/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/ospfv3/metric-type` — enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/ospfv3/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/rip-config/redist-options/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/rip-config/redist-options/metric-type` — enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/rip-config/redist-options/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/static/redist-options/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/static/redist-options/metric-type` — enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/static/redist-options/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/summary-prefix/tag` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — choice/case in chain (IV-only)
- `/native/router/ospfv3/address-family/ipv4/unicast/timers/lsa/arrival` — uint32 range 0..600000 — range, bads [-1, 600001], valids [0, 600000, 300000, 1, 599999] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/timers/manet/ackwait` — uint32 range 0..10000 — range, bads [-1, 10001], valids [0, 10000, 5000, 1, 9999] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/timers/manet/peering` — uint32 range 0..10000 — range, bads [-1, 10001], valids [0, 10000, 5000, 1, 9999] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/timers/manet/pushback` — uint32 range 0..60000 — range, bads [-1, 60001], valids [0, 60000, 30000, 1, 59999] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/timers/pacing/flood` — uint32 range 5..100 — range, bads [4, 101], valids [5, 100, 52, 6, 99] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/timers/pacing/lsa-group` — uint32 range 10..1800 — range, bads [9, 1801], valids [10, 1800, 905, 11, 1799] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/timers/pacing/retransmission` — uint32 range 5..200 — range, bads [4, 201], valids [5, 200, 102, 6, 199] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/timers/throttle/lsa/all/delay` — uint32 range 0..600000 — range, bads [-1, 600001], valids [0, 600000, 300000, 1, 599999] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/timers/throttle/lsa/all/max-delay` — uint32 range 1..600000 — range, bads [0, 600001], valids [1, 600000, 300000, 2, 599999] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/timers/throttle/lsa/all/min-delay` — uint32 range 1..600000 — range, bads [0, 600001], valids [1, 600000, 300000, 2, 599999] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/timers/throttle/spf/delay` — uint32 range 1..600000 — range, bads [0, 600001], valids [1, 600000, 300000, 2, 599999] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/timers/throttle/spf/max-delay` — uint32 range 1..600000 — range, bads [0, 600001], valids [1, 600000, 300000, 2, 599999] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv4/unicast/timers/throttle/spf/min-delay` — uint32 range 1..600000 — range, bads [0, 600001], valids [1, 600000, 300000, 2, 599999] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/area-config/packet-size` — uint32 range 576..10000 — range, bads [575, 10001], valids [576, 10000, 5288, 577, 9999] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/area-config/range/cost` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/authentication/mode` — enumeration {deployment, normal, strict} — enumeration, bad ['bogus-value'], valids ['deployment', 'normal', 'strict'] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/auto-cost/reference-bandwidth` — uint32 range 1..4294967 — range, bads [0, 4294968], valids [1, 4294967, 2147484, 2, 4294966] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/default-information/originate/metric` — uint32 range 1..16777214 — range, bads [0, 16777215], valids [1, 16777214, 8388607, 2, 16777213] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/default-information/originate/metric-type` — ios-types:ospf-metric-type range 1..2 -> uint32 range 1..2 — range, bads [0, 3], valids [1, 2] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/default-metric` — uint32 range 1..16777214 — range, bads [0, 16777215], valids [1, 16777214, 8388607, 2, 16777213] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/distance-ipv6/distance` — uint32 range 1..254 — range, bads [0, 255], valids [1, 254, 127, 2, 253] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/distance-ipv6/ospf/external` — uint32 range 1..254 — range, bads [0, 255], valids [1, 254, 127, 2, 253] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/distance-ipv6/ospf/inter-area` — uint32 range 1..254 — range, bads [0, 255], valids [1, 254, 127, 2, 253] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/distance-ipv6/ospf/intra-area` — uint32 range 1..254 — range, bads [0, 255], valids [1, 254, 127, 2, 253] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/event-log/size` — uint32 range 1..65534 — range, bads [0, 65535], valids [1, 65534, 32767, 2, 65533] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/graceful-restart/restart-interval` — uint16 range 1..1800 — range, bads [0, 1801], valids [1, 1800, 900, 2, 1799] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/manet/hello` — enumeration {unicast, multicast} — enumeration, bad ['bogus-value'], valids ['unicast', 'multicast'] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/manet/peering/selective/redundancy` — uint8 range 0..10 — range, bads [-1, 11], valids [0, 10, 5, 1, 9] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/manet/willingness` — uint8 range 0..255 — range, bads [-1, 256], valids [0, 255, 127, 1, 254] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/max-metric/router-lsa-config/external-lsa/metric` — uint32 range 1..16777215 — range, bads [0, 16777216], valids [1, 16777215, 8388608, 2, 16777214] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/max-metric/router-lsa-config/inter-area-lsas/metric` — uint32 range 1..16777215 — range, bads [0, 16777216], valids [1, 16777215, 8388608, 2, 16777214] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/max-metric/router-lsa-config/on-startup/time` — uint32 range 5..86400 — range, bads [4, 86401], valids [5, 86400, 43202, 6, 86399] — choice/case in chain (IV-only)
- `/native/router/ospfv3/address-family/ipv6/unicast/maximum-paths` — uint32 range 1..32 — range, bads [0, 33], valids [1, 32, 16, 2, 31] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/maximum-paths-config/max-paths` — uint32 range 1..32 — range, bads [0, 33], valids [1, 32, 16, 2, 31] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/application-config/redist-options/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/application-config/redist-options/metric-type` — enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/application-config/redist-options/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/bgp/redist-options/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/bgp/redist-options/metric-type` — enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/bgp/redist-options/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/connected/redist-options/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/connected/redist-options/metric-type` — enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/connected/redist-options/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/eigrp-config/as-number` — uint32 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — KEY-TARGET (IV-only)
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/eigrp-config/redist-options/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/eigrp-config/redist-options/metric-type` — enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/eigrp-config/redist-options/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/isis/isis-area/isis-level-routes` — enumeration {level-1, level-2, level-1-2} — enumeration, bad ['bogus-value'], valids ['level-1', 'level-2', 'level-1-2'] — choice/case in chain (IV-only)
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/isis/isis-area/redist-options/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — choice/case in chain (IV-only)
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/isis/isis-area/redist-options/metric-type` — enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — choice/case in chain (IV-only)
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/isis/isis-area/redist-options/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — choice/case in chain (IV-only)
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/isis/isis-level-routes` — enumeration {level-1, level-2, level-1-2} — enumeration, bad ['bogus-value'], valids ['level-1', 'level-2', 'level-1-2'] — choice/case in chain (IV-only)
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/isis/redist-options/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/isis/redist-options/metric-type` — enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/isis/redist-options/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/lisp-config/redist-options/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/lisp-config/redist-options/metric-type` — enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/lisp-config/redist-options/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/maximum-prefix/number` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/maximum-prefix/threshold-warning-only-container/threshold` — uint32 range 1..100 — range, bads [0, 101], valids [1, 100, 50, 2, 99] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/nd/redist-options/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/nd/redist-options/metric-type` — enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/nd/redist-options/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/omp/redist-options/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/omp/redist-options/metric-type` — enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/omp/redist-options/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/ospf/id` — uint32 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — KEY-TARGET (IV-only)
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/ospf/match/external/external-routes` — enumeration {1, 2} -> enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/ospf/match/external/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/ospf/match/external/metric-type` — enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/ospf/match/external/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/ospf/match/internal/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/ospf/match/internal/metric-type` — enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/ospf/match/internal/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/ospf/match/nssa-external/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/ospf/match/nssa-external/metric-type` — enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/ospf/match/nssa-external/nssa-external-routes` — enumeration {1, 2} -> enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/ospf/match/nssa-external/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/ospf/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/ospf/metric-type` — enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/ospf/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/rip/redist-options/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/rip/redist-options/metric-type` — enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/rip/redist-options/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/static/redist-options/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/static/redist-options/metric-type` — enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/static/redist-options/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/summary-prefix/tag` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — choice/case in chain (IV-only)
- `/native/router/ospfv3/address-family/ipv6/unicast/timers/lsa/arrival` — uint32 range 0..600000 — range, bads [-1, 600001], valids [0, 600000, 300000, 1, 599999] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/timers/manet/ackwait` — uint32 range 0..10000 — range, bads [-1, 10001], valids [0, 10000, 5000, 1, 9999] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/timers/manet/peering` — uint32 range 0..10000 — range, bads [-1, 10001], valids [0, 10000, 5000, 1, 9999] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/timers/manet/pushback` — uint32 range 0..60000 — range, bads [-1, 60001], valids [0, 60000, 30000, 1, 59999] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/timers/pacing/flood` — uint32 range 5..100 — range, bads [4, 101], valids [5, 100, 52, 6, 99] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/timers/pacing/lsa-group` — uint32 range 10..1800 — range, bads [9, 1801], valids [10, 1800, 905, 11, 1799] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/timers/pacing/retransmission` — uint32 range 5..200 — range, bads [4, 201], valids [5, 200, 102, 6, 199] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/timers/throttle/lsa/all/delay` — uint32 range 0..600000 — range, bads [-1, 600001], valids [0, 600000, 300000, 1, 599999] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/timers/throttle/lsa/all/max-delay` — uint32 range 1..600000 — range, bads [0, 600001], valids [1, 600000, 300000, 2, 599999] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/timers/throttle/lsa/all/min-delay` — uint32 range 1..600000 — range, bads [0, 600001], valids [1, 600000, 300000, 2, 599999] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/timers/throttle/spf/delay` — uint32 range 1..600000 — range, bads [0, 600001], valids [1, 600000, 300000, 2, 599999] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/timers/throttle/spf/max-delay` — uint32 range 1..600000 — range, bads [0, 600001], valids [1, 600000, 300000, 2, 599999] — plain (IV + SR/TE)
- `/native/router/ospfv3/address-family/ipv6/unicast/timers/throttle/spf/min-delay` — uint32 range 1..600000 — range, bads [0, 600001], valids [1, 600000, 300000, 2, 599999] — plain (IV + SR/TE)
- `/native/router/ospfv3/area-config/authentication/ipsec/md5/encrypt-type` — enumeration {0, 7, 6} — enumeration, bad ['bogus-value'], valids ['0', '7', '6'] — choice/case in chain (IV-only)
- `/native/router/ospfv3/area-config/authentication/ipsec/sha1/encrypt-type` — enumeration {0, 7, 6} — enumeration, bad ['bogus-value'], valids ['0', '7', '6'] — choice/case in chain (IV-only)
- `/native/router/ospfv3/authentication/mode` — enumeration {deployment, strict} — enumeration, bad ['bogus-value'], valids ['deployment', 'strict'] — plain (IV + SR/TE)
- `/native/router/ospfv3/auto-cost/reference-bandwidth` — uint32 range 1..4294967 — range, bads [0, 4294968], valids [1, 4294967, 2147484, 2, 4294966] — plain (IV + SR/TE)
- `/native/router/ospfv3/event-log/size` — uint32 range 1..65534 — range, bads [0, 65535], valids [1, 65534, 32767, 2, 65533] — plain (IV + SR/TE)
- `/native/router/ospfv3/graceful-restart/restart-interval` — uint16 range 1..1800 — range, bads [0, 1801], valids [1, 1800, 900, 2, 1799] — plain (IV + SR/TE)
- `/native/router/ospfv3/manet/hello` — enumeration {unicast} — enumeration, bad ['bogus-value'], valids ['unicast'] — plain (IV + SR/TE)
- `/native/router/ospfv3/manet/peering/selective/redundancy` — uint8 range 0..10 — range, bads [-1, 11], valids [0, 10, 5, 1, 9] — plain (IV + SR/TE)
- `/native/router/ospfv3/manet/willingness` — uint8 range 0..255 — range, bads [-1, 256], valids [0, 255, 127, 1, 254] — plain (IV + SR/TE)
- `/native/router/ospfv3/max-metric/router-lsa-config/external-lsa/metric` — uint32 range 1..16777215 — range, bads [0, 16777216], valids [1, 16777215, 8388608, 2, 16777214] — plain (IV + SR/TE)
- `/native/router/ospfv3/max-metric/router-lsa-config/inter-area-lsas/metric` — uint32 range 1..16777215 — range, bads [0, 16777216], valids [1, 16777215, 8388608, 2, 16777214] — plain (IV + SR/TE)
- `/native/router/ospfv3/max-metric/router-lsa-config/on-startup/time` — uint32 range 5..86400 — range, bads [4, 86401], valids [5, 86400, 43202, 6, 86399] — choice/case in chain (IV-only)
- `/native/router/ospfv3/packet-size` — uint32 range 576..10000 — range, bads [575, 10001], valids [576, 10000, 5288, 577, 9999] — plain (IV + SR/TE)
- `/native/router/ospfv3/timers/lsa/arrival` — uint32 range 0..600000 — range, bads [-1, 600001], valids [0, 600000, 300000, 1, 599999] — plain (IV + SR/TE)
- `/native/router/ospfv3/timers/manet/ackwait` — uint32 range 0..10000 — range, bads [-1, 10001], valids [0, 10000, 5000, 1, 9999] — plain (IV + SR/TE)
- `/native/router/ospfv3/timers/manet/peering` — uint32 range 0..10000 — range, bads [-1, 10001], valids [0, 10000, 5000, 1, 9999] — plain (IV + SR/TE)
- `/native/router/ospfv3/timers/manet/pushback` — uint32 range 0..60000 — range, bads [-1, 60001], valids [0, 60000, 30000, 1, 59999] — plain (IV + SR/TE)
- `/native/router/ospfv3/timers/pacing/flood` — uint32 range 5..100 — range, bads [4, 101], valids [5, 100, 52, 6, 99] — plain (IV + SR/TE)
- `/native/router/ospfv3/timers/pacing/lsa-group` — uint32 range 10..1800 — range, bads [9, 1801], valids [10, 1800, 905, 11, 1799] — plain (IV + SR/TE)
- `/native/router/ospfv3/timers/pacing/retransmission` — uint32 range 5..200 — range, bads [4, 201], valids [5, 200, 102, 6, 199] — plain (IV + SR/TE)
- `/native/router/ospfv3/timers/throttle/lsa/all/delay` — uint32 range 0..600000 — range, bads [-1, 600001], valids [0, 600000, 300000, 1, 599999] — plain (IV + SR/TE)
- `/native/router/ospfv3/timers/throttle/lsa/all/max-delay` — uint32 range 1..600000 — range, bads [0, 600001], valids [1, 600000, 300000, 2, 599999] — plain (IV + SR/TE)
- `/native/router/ospfv3/timers/throttle/lsa/all/min-delay` — uint32 range 1..600000 — range, bads [0, 600001], valids [1, 600000, 300000, 2, 599999] — plain (IV + SR/TE)
- `/native/router/ospfv3/timers/throttle/spf/delay` — uint32 range 1..600000 — range, bads [0, 600001], valids [1, 600000, 300000, 2, 599999] — plain (IV + SR/TE)
- `/native/router/ospfv3/timers/throttle/spf/max-delay` — uint32 range 1..600000 — range, bads [0, 600001], valids [1, 600000, 300000, 2, 599999] — plain (IV + SR/TE)
- `/native/router/ospfv3/timers/throttle/spf/min-delay` — uint32 range 1..600000 — range, bads [0, 600001], valids [1, 600000, 300000, 2, 599999] — plain (IV + SR/TE)

## 2. Reservations (fixed BEFORE any train generation)

Holdout-v55 is generated FIRST (batch 1), from reserved material
only; train generation mechanically excludes it:

- **Names / key dummies**: train states use key-dummy context
  process id 1 (round A) / 2 (round B), SR/TE variant process
  ids 1/2/1/3, area-id dummy 10.2.2.2 / 10.2.2.3 (train
  material, in the v5 train spirit). Holdout states use NEW,
  disjoint context: process id 5500, area-id 10.97.0.1 — the
  strings "10.97." and the `"id": 5500` key shape never appear
  in any train/dev record (the generator asserts this on every
  train batch).
- **Value domains**: holdout IV/SR/TE use value pools disjoint
  from the train pools per class (listed in
  `gen_corpus_v55.py`: range holdout bad = lower bound − 2,
  enumeration holdout bad = "not-a-real-value"; holdout valids
  are picked from in-range values outside the train valid set
  where the range admits one). Disjointness is additionally
  enforced by the zero-prompt-overlap gate (prompts embed the
  full state).
- Holdout-v55 = IV + SR/TE on the reserved ids/values only,
  split field `held_out_v55`, verified zero prompt overlap
  against every v1–v54 train/dev file, holdout-v3–v54, bench v1
  and test, in the generator AND by independent checker code,
  before it is committed.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v55** — IV (1 bad + 1 valid per class, all 222
   classes) + SR/TE (1 scenario per eligible class) from
   reserved material (§2).
2. **IV OSPFv3 rest-of-tree** — the §1 classes, each with
   matched valid controls over the train domains, two rounds
   (round A process id 1; round B the same bads + remaining
   valids at process id 2, so prompts stay distinct).
3. **SR/TE OSPFv3 rest-of-tree** — paired state_reconstruction
   / typed_edit records over the transparent-path applier (v4
   `apply_edit` as the apply-check): set / add / unset
   scenarios over the 200 §1 plain classes (op rotation by
   class index, 4 variants per class, the v53 pattern); the 22
   key-target / choice-case classes are IV-only here.
4. **Finalize** — additions assembly, manifest_v55_addendum
   with strict coverage before/after, BUILD_V55_LOG completion,
   git freeze check on v1–v54 files.

Every batch: generate → yangson validate (drops reported, never
relabeled) → prompt dedupe against ALL prior splits/parts/
holdouts → independent verification (fresh checker per batch) →
BUILD_V55_LOG.md entry → commit, direct to main. No
"Co-Authored-By: Muse" trailer on any commit. Publishing: push
to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits for
milestones.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: Cisco-IOS-XE-bgp / Cisco-IOS-XE-rip absent
  from the scoped yangson library → no BGP/RIP instance
  arbitration; BGP/RIP stay PM-only. The same absence now
  documented for Cisco-IOS-XE-eigrp, Cisco-IOS-XE-nhrp and
  Cisco-IOS-XE-ip (§1) → EIGRP / NHRP / ip-arp / ip-sla stay
  PM-only for instance depth. Library unmodified.
- **VRF_DEF_MUST**: unchanged, out of scope.
- **NO_RENDERER**: no deterministic CLI renderer for the new
  families → PV skipped for them, unchanged.
- Reserved holdout pools (reserved-list interface facts,
  reserved-hash facts) stay holdout-only — never reused for
  train (hard rule).

## 5. After v55

RS profiles over the v55 range classes (v56, the v53→v54
pattern), then the router-ospf rest-of-tree probe remainder
(166 GO classes, §1) or cross-family compositions. Training
stays held until Avinash says run it; $0 spend.
