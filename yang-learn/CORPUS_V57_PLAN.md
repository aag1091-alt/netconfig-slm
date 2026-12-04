# Corpus v57 plan — DEPTH tranche 55 (IV + SR/TE, router OSPF rest-of-tree)

Status: written 2026-12-04 BEFORE any v57 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. This tranche takes the frontier
named in BUILD_V55_LOG §5 / BUILD_V56_LOG: the router-ospf
rest-of-tree probe remainder (the v55 plan §1 side probe measured
166 GO / 172 NO-GO / 141 SR/TE-eligible over 338 candidates; the one
class v4 already gave SR/TE + RS depth — area/default-cost — is
excluded here, leaving the 165 GO / 140 eligible probed below).
RS profiles over this ground are deferred to v58 (the v55→v56
pattern). No Codex gate. Corpus v1–v56 files are FROZEN. All v57
work lands as new files: `gen_corpus_v57.py`,
`corpus/parts_v57/`, `corpus/instances_v57/`,
`corpus/train_v57_additions.jsonl`,
`corpus/dev_v57_additions.jsonl`, `corpus/holdout_v57.jsonl`,
`corpus/BUILD_V57_LOG.md`, `corpus/manifest_v57_addendum.json`,
`verify_v57_holdout.py`, `verify_v57_iv.py`, `verify_v57_srte.py`
(+ `verify_v57_common.py`).

Method is v55's, unchanged: facts ONLY from pyang (wide load via
`gen_corpus_v4.wide_facts`); verdicts ONLY from yangson against
the scoped library (`scoped-library.json`, 64 modules, UNMODIFIED
— blocker B1 stands: BGP/RIP PM-only). States are built by a
generic chain-driven builder (the v49/v53/v55 pattern: each class
carries its pyang schema chain — containers/lists/keys, choice and
case nodes elided in instance JSON exactly as yangson expects —
and states are built by walking the chain, qualifying each node's
JSON key iff its defining module differs from its parent's).
Intended labels yangson disagrees with are DROPPED and reported,
never relabeled. Every batch is verified by fresh independent
checker code (`verify_v57_*.py`). PV is skipped (NO_RENDERER for
OSPF, the v4/v5 precedent).

Subtree choice: `/native/router/router-ospf` rest-of-tree. v4 gave
IV/SR/TE/RS/PV depth to the process-id basics of this tree
(process-id id — must-bearing, so outside this tranche's filter —
router-id, network ip/wildcard/area) plus SR/TE + RS depth on
area/default-cost; the remaining ~338-candidate tree was probed
for depth only as a side measurement in v55 §1 and never built.
The OSPF module (Cisco-IOS-XE-ospf) IS in the scoped library, so
arbitration is possible in principle.

Baseline (verified 2026-12-04 by line count): corpus total
**93,502 train**, dev (incl. base) 4,127, holdouts total 7,481.
Coverage after v56 (strict, v3_coverage.py): **75,047 raw /
39,711 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 75,047 = 97.4% of the goal). This is a DEPTH tranche over
leaves already PM-evidenced (the router-ospf tree was PM-covered
in v4), so coverage is expected to stay ~flat — the gain is
instance-family depth, reported as such.

## 1. Yangson arbitration probes (run pre-generation, 2026-12-04)

Candidate supply: the wide pyang facts under
`/native/router/router-ospf/` (transparent form) with a range or
enumeration type, no must/when, no union — the v53/v55 §1 filter —
excluding the one class v4 already built depth on
(`/native/router/router-ospf/ospf/process-id/area/default-cost`):
**337 candidates** measured. Probed with
`gen_corpus.run_validator` (yangson, scoped library, unmodified),
1,228 instances (per class: both range-boundary bads or the
enumeration bad, plus two valid values), states built by the
chain-driven builder with train-context key dummies (process
id 1, area-id 10.2.2.2). **165 classes arbitrated exactly as
intended** (every bad rejected with an error citing the target
leaf node, every good accepted); **172 NO-GO**, excluded at plan
time (the NO_GO set in `gen_corpus_v57.py`): every NO-GO is a
first-failure arbitration mismatch — 148 SemanticError (sibling
must/when cross-constraints the minimal chain state does not
satisfy, e.g. the whole `process-id-vrf` subtree, whose process
list carries the mutual-exclusion must against `process-id`),
12 RawTypeError, 12 RawMemberError. No class was relabelled and
no state was enriched to rescue a NO-GO class — the v53/v55
discipline. (Cross-check: 337 candidates + the excluded v4-used
class = the 338 candidates / 166 GO / 172 NO-GO / 141 eligible
the v55 §1 side probe reported; the counts reconcile exactly.)

SR/TE eligibility (the v49 §3 filter): the target leaf is a list
key in 18 classes (KEY-TARGET) and a choice/case node appears in
the chain of 7 further classes — those **25 classes are IV-only**
here, disclosed, not padded. The remaining **140 plain classes**
(no key target, no choice/case in chain) are IV + SR/TE eligible.

GO classes (all under `/native/router/router-ospf`; type from
pyang wide facts, leaf must/when-free in every case; "plain" =
IV + SR/TE eligible):

- `/native/router/router-ospf/ospf/process-id/adjacency/stagger/max-adjacencies` — uint32 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/affinity-map/affinity/bit-position` — uint32 range 0..255 — range, bads [-1, 256], valids [0, 255, 127, 1, 254] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/area/filter-list/in-out` — enumeration {in, out} — enumeration, bad ['bogus-value'], valids ['in', 'out'] — KEY-TARGET (IV-only)
- `/native/router/router-ospf/ospf/process-id/area/ipv4-range/range/advertise-not-advertise` — enumeration {advertise, not-advertise} — enumeration, bad ['bogus-value'], valids ['advertise', 'not-advertise'] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/area/ipv4-range/range/cost` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/area/packet-size` — uint32 range 576..10000 — range, bads [575, 10001], valids [576, 10000, 5288, 577, 9999] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/area/sham-link/cost` — uint16 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/area/sham-link/ttl-security/hops` — uint8 range 1..254 — range, bads [0, 255], valids [1, 254, 127, 2, 253] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/area/virtual-link/authentication-key/auth-type` — uint8 range 0..7 — range, bads [-1, 8], valids [0, 7, 3, 1, 6] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/area/virtual-link/dead-interval/dead-interval-value` — uint16 range 1..8192 — range, bads [0, 8193], valids [1, 8192, 4096, 2, 8191] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/area/virtual-link/hello-interval/hello-interval-value` — int16 range 1..8192 — range, bads [0, 8193], valids [1, 8192, 4096, 2, 8191] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/area/virtual-link/message-digest-key/id` — uint8 range 1..255 — range, bads [0, 256], valids [1, 255, 128, 2, 254] — KEY-TARGET (IV-only)
- `/native/router/router-ospf/ospf/process-id/area/virtual-link/message-digest-key/md5/auth-type` — uint8 range 0..7 — range, bads [-1, 8], valids [0, 7, 3, 1, 6] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/area/virtual-link/retransmit-interval/retransmit-interval-value` — uint16 range 1..8192 — range, bads [0, 8193], valids [1, 8192, 4096, 2, 8191] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/area/virtual-link/transmit-delay/transmit-delay-value` — uint16 range 1..8192 — range, bads [0, 8193], valids [1, 8192, 4096, 2, 8191] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/area/virtual-link/ttl-security/hops` — uint8 range 1..254 — range, bads [0, 255], valids [1, 254, 127, 2, 253] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/auto-cost/reference-bandwidth` — uint32 range 1..4294967 — range, bads [0, 4294968], valids [1, 4294967, 2147484, 2, 4294966] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/default-information/originate/metric` — uint32 range 1..16777214 — range, bads [0, 16777215], valids [1, 16777214, 8388607, 2, 16777213] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/default-information/originate/metric-type` — ios-types:ospf-metric-type range 1..2 -> uint32 range 1..2 — range, bads [0, 3], valids [1, 2] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/default-metric` — uint32 range 1..16777214 — range, bads [0, 16777215], valids [1, 16777214, 8388607, 2, 16777213] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/distance/distance` — uint32 range 1..255 — range, bads [0, 256], valids [1, 255, 128, 2, 254] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/distance/distance-ip-wildcard/distance` — uint32 range 1..255 — range, bads [0, 256], valids [1, 255, 128, 2, 254] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/distance/ospf/external` — uint32 range 1..255 — range, bads [0, 256], valids [1, 255, 128, 2, 254] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/distance/ospf/inter-area` — uint32 range 1..255 — range, bads [0, 256], valids [1, 255, 128, 2, 254] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/distance/ospf/intra-area` — uint32 range 1..255 — range, bads [0, 256], valids [1, 255, 128, 2, 254] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/distribute-list/access-list/access-list-in-interface/in` — enumeration {in} — enumeration, bad ['bogus-value'], valids ['in'] — KEY-TARGET (IV-only)
- `/native/router/router-ospf/ospf/process-id/distribute-list/access-list/access-list-out-protocols/ospf/process-id` — uint16 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — KEY-TARGET (IV-only)
- `/native/router/router-ospf/ospf/process-id/distribute-list/access-list/access-list-out-protocols/out` — enumeration {out} — enumeration, bad ['bogus-value'], valids ['out'] — KEY-TARGET (IV-only)
- `/native/router/router-ospf/ospf/process-id/distribute-list/gateway/gateway-in-interface/in` — enumeration {in} — enumeration, bad ['bogus-value'], valids ['in'] — KEY-TARGET (IV-only)
- `/native/router/router-ospf/ospf/process-id/distribute-list/prefix-list/prefix-list-in-interface/in` — enumeration {in} — enumeration, bad ['bogus-value'], valids ['in'] — KEY-TARGET (IV-only)
- `/native/router/router-ospf/ospf/process-id/distribute-list/prefix-list/prefix-list-out-protocols/ospf/process-id` — uint16 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — KEY-TARGET (IV-only)
- `/native/router/router-ospf/ospf/process-id/distribute-list/prefix-list/prefix-list-out-protocols/out` — enumeration {out} — enumeration, bad ['bogus-value'], valids ['out'] — KEY-TARGET (IV-only)
- `/native/router/router-ospf/ospf/process-id/domain-id/type/type-leaf` — enumeration {0005, 0105, 0205, 8005} — enumeration, bad ['bogus-value'], valids ['0005', '0105', '0205', '8005'] — choice/case in chain (IV-only)
- `/native/router/router-ospf/ospf/process-id/domain-tag` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/fast-reroute/per-prefix/enable/area-prefix-priority/prefix-priority` — enumeration {high, low} — enumeration, bad ['bogus-value'], valids ['high', 'low'] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/fast-reroute/per-prefix/enable/prefix-priority` — enumeration {high, low} — enumeration, bad ['bogus-value'], valids ['high', 'low'] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/fast-reroute/per-prefix/remote-lfa/area/maximum-cost` — uint32 range 1..16777214 — range, bads [0, 16777215], valids [1, 16777214, 8388607, 2, 16777213] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/fast-reroute/per-prefix/remote-lfa/area/tunnel` — enumeration {mpls-ldp} — enumeration, bad ['bogus-value'], valids ['mpls-ldp'] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/fast-reroute/per-prefix/remote-lfa/maximum-cost` — uint32 range 1..16777214 — range, bads [0, 16777215], valids [1, 16777214, 8388607, 2, 16777213] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/fast-reroute/per-prefix/remote-lfa/tunnel` — enumeration {mpls-ldp} — enumeration, bad ['bogus-value'], valids ['mpls-ldp'] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/fast-reroute/per-prefix/tie-break/broadcast-interface-disjoint/index` — uint8 range 1..255 — range, bads [0, 256], valids [1, 255, 128, 2, 254] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/fast-reroute/per-prefix/tie-break/downstream/index` — uint8 range 1..255 — range, bads [0, 256], valids [1, 255, 128, 2, 254] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/fast-reroute/per-prefix/tie-break/interface-disjoint/index` — uint8 range 1..255 — range, bads [0, 256], valids [1, 255, 128, 2, 254] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/fast-reroute/per-prefix/tie-break/linecard-disjoint/index` — uint8 range 1..255 — range, bads [0, 256], valids [1, 255, 128, 2, 254] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/fast-reroute/per-prefix/tie-break/lowest-metric/index` — uint8 range 1..255 — range, bads [0, 256], valids [1, 255, 128, 2, 254] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/fast-reroute/per-prefix/tie-break/node-protecting/index` — uint8 range 1..255 — range, bads [0, 256], valids [1, 255, 128, 2, 254] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/fast-reroute/per-prefix/tie-break/primary-path/index` — uint8 range 1..255 — range, bads [0, 256], valids [1, 255, 128, 2, 254] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/fast-reroute/per-prefix/tie-break/secondary-path/index` — uint8 range 1..255 — range, bads [0, 256], valids [1, 255, 128, 2, 254] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/fast-reroute/per-prefix/tie-break/srlg/index` — uint8 range 1..255 — range, bads [0, 256], valids [1, 255, 128, 2, 254] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/flex-algo/metric-type` — enumeration {delay, igp-metric, te-metric} — enumeration, bad ['bogus-value'], valids ['delay', 'igp-metric', 'te-metric'] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/flex-algo/number` — uint32 range 128..255 — range, bads [127, 256], valids [128, 255, 191, 129, 254] — KEY-TARGET (IV-only)
- `/native/router/router-ospf/ospf/process-id/flex-algo/priority` — uint32 range 0..255 — range, bads [-1, 256], valids [0, 255, 127, 1, 254] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/max-lsa/max-lsa-options/ignore-count` — uint32 range 1..65534 — range, bads [0, 65535], valids [1, 65534, 32767, 2, 65533] — choice/case in chain (IV-only)
- `/native/router/router-ospf/ospf/process-id/max-lsa/max-lsa-options/ignore-time` — uint32 range 1..17895 — range, bads [0, 17896], valids [1, 17895, 8948, 2, 17894] — choice/case in chain (IV-only)
- `/native/router/router-ospf/ospf/process-id/max-lsa/max-lsa-options/reset-time` — uint32 range 2..35791 — range, bads [1, 35792], valids [2, 35791, 17896, 3, 35790] — choice/case in chain (IV-only)
- `/native/router/router-ospf/ospf/process-id/max-lsa/number` — uint32 range 1..4294967294 — range, bads [0, 4294967295], valids [1, 4294967294, 2147483647, 2, 4294967293] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/max-lsa/threshold-value` — uint32 range 1..100 — range, bads [0, 101], valids [1, 100, 50, 2, 99] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/max-metric/router-lsa/external-lsa/metric` — uint32 range 1..16777214 — range, bads [0, 16777215], valids [1, 16777214, 8388607, 2, 16777213] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/max-metric/router-lsa/on-startup/time` — uint32 range 5..86400 — range, bads [4, 86401], valids [5, 86400, 43202, 6, 86399] — choice/case in chain (IV-only)
- `/native/router/router-ospf/ospf/process-id/max-metric/router-lsa/summary-lsa/metric` — uint32 range 1..16777214 — range, bads [0, 16777215], valids [1, 16777214, 8388607, 2, 16777213] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/maximum-paths-config/max-paths` — uint32 range 1..32 — range, bads [0, 33], valids [1, 32, 16, 2, 31] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/microloop/avoidance/rib-update-delay` — uint32 range 1..600000 — range, bads [0, 600001], valids [1, 600000, 300000, 2, 599999] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/mpls/traffic-eng/interface/area` — enumeration {0} — enumeration, bad ['bogus-value'], valids ['0'] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/mpls/traffic-eng/mesh-group/id` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — KEY-TARGET (IV-only)
- `/native/router/router-ospf/ospf/process-id/neighbor/cost` — uint32 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/neighbor/poll-interval` — uint32 range 0..65535 — range, bads [-1, 65536], valids [0, 65535, 32767, 1, 65534] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/neighbor/priority` — uint32 range 0..255 — range, bads [-1, 256], valids [0, 255, 127, 1, 254] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/nsf/nsf-ietf/restart-interval` — uint16 range 1..1800 — range, bads [0, 1801], valids [1, 1800, 900, 2, 1799] — choice/case in chain (IV-only)
- `/native/router/router-ospf/ospf/process-id/packet-size` — uint32 range 576..10000 — range, bads [575, 10001], valids [576, 10000, 5288, 577, 9999] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/priority` — uint8 range 0..127 — range, bads [-1, 128], valids [0, 127, 63, 1, 126] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/process-min-time/percent` — uint32 range 1..100 — range, bads [0, 101], valids [1, 100, 50, 2, 99] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/application/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/application/metric-type` — enumeration {1, 2} -> enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/application/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/bgp/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/bgp/metric-type` — enumeration {1, 2} -> enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/bgp/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/connected/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/connected/metric-type` — enumeration {1, 2} -> enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/connected/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/eigrp/as` — uint16 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — KEY-TARGET (IV-only)
- `/native/router/router-ospf/ospf/process-id/redistribute/eigrp/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/eigrp/metric-type` — enumeration {1, 2} -> enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/eigrp/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/lisp/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/lisp/metric-type` — enumeration {1, 2} -> enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/lisp/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/maximum-prefix/maximum-prefix-count` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/maximum-prefix/threshold` — uint8 range 1..100 — range, bads [0, 101], valids [1, 100, 50, 2, 99] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/mobile/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/mobile/metric-type` — enumeration {1, 2} -> enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/mobile/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/nhrp/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/nhrp/metric-type` — enumeration {1, 2} -> enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/nhrp/process-id` — uint16 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — KEY-TARGET (IV-only)
- `/native/router/router-ospf/ospf/process-id/redistribute/nhrp/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/odr/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/odr/metric-type` — enumeration {1, 2} -> enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/odr/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/ospf/match/external-1` — enumeration {1, 2} -> enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/ospf/match/external-2` — enumeration {1, 2} -> enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/ospf/match/nssa-external-1` — enumeration {1, 2} -> enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/ospf/match/nssa-external-2` — enumeration {1, 2} -> enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/ospf/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/ospf/metric-type` — enumeration {1, 2} -> enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/ospf/process-id` — uint16 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — KEY-TARGET (IV-only)
- `/native/router/router-ospf/ospf/process-id/redistribute/ospf/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/ospfv3/match/external-1` — enumeration {1, 2} -> enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/ospfv3/match/external-2` — enumeration {1, 2} -> enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/ospfv3/match/nssa-external-1` — enumeration {1, 2} -> enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/ospfv3/match/nssa-external-2` — enumeration {1, 2} -> enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/ospfv3/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/ospfv3/metric-type` — enumeration {1, 2} -> enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/ospfv3/process-id` — uint16 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — KEY-TARGET (IV-only)
- `/native/router/router-ospf/ospf/process-id/redistribute/ospfv3/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/rip/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/rip/metric-type` — enumeration {1, 2} -> enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/rip/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/static/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/static/metric-type` — enumeration {1, 2} -> enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/static/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/vrf/application/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/vrf/application/metric-type` — enumeration {1, 2} -> enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/vrf/application/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/vrf/bgp/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/vrf/bgp/metric-type` — enumeration {1, 2} -> enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/vrf/bgp/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/vrf/connected/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/vrf/connected/metric-type` — enumeration {1, 2} -> enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/vrf/connected/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/vrf/eigrp/as` — uint16 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — KEY-TARGET (IV-only)
- `/native/router/router-ospf/ospf/process-id/redistribute/vrf/eigrp/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/vrf/eigrp/metric-type` — enumeration {1, 2} -> enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/vrf/eigrp/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/vrf/ospf/match/external-1` — enumeration {1, 2} -> enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/vrf/ospf/match/external-2` — enumeration {1, 2} -> enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/vrf/ospf/match/nssa-external-1` — enumeration {1, 2} -> enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/vrf/ospf/match/nssa-external-2` — enumeration {1, 2} -> enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/vrf/ospf/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/vrf/ospf/metric-type` — enumeration {1, 2} -> enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/vrf/ospf/process-id` — uint16 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — KEY-TARGET (IV-only)
- `/native/router/router-ospf/ospf/process-id/redistribute/vrf/ospf/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/vrf/ospfv3/match/external-1` — enumeration {1, 2} -> enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/vrf/ospfv3/match/external-2` — enumeration {1, 2} -> enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/vrf/ospfv3/match/nssa-external-1` — enumeration {1, 2} -> enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/vrf/ospfv3/match/nssa-external-2` — enumeration {1, 2} -> enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/vrf/ospfv3/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/vrf/ospfv3/metric-type` — enumeration {1, 2} -> enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/vrf/ospfv3/process-id` — uint16 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — KEY-TARGET (IV-only)
- `/native/router/router-ospf/ospf/process-id/redistribute/vrf/ospfv3/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/vrf/static/metric` — uint32 range 0..16777214 — range, bads [-1, 16777215], valids [0, 16777214, 8388607, 1, 16777213] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/vrf/static/metric-type` — enumeration {1, 2} -> enumeration {1, 2} — enumeration, bad ['bogus-value'], valids ['1', '2'] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/redistribute/vrf/static/tag` — uint32 range 0..4294967295 — range, bads [-1, 4294967296], valids [0, 4294967295, 2147483647, 1, 4294967294] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/snmp/context/community/ro-rw` — enumeration {RO, RW} — enumeration, bad ['bogus-value'], valids ['RO', 'RW'] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/summary-address/nssa-only-tag/tag` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — choice/case in chain (IV-only)
- `/native/router/router-ospf/ospf/process-id/timers/lsa/arrival` — uint32 range 0..600000 — range, bads [-1, 600001], valids [0, 600000, 300000, 1, 599999] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/timers/nsf/flush` — uint32 range 1..3600 — range, bads [0, 3601], valids [1, 3600, 1800, 2, 3599] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/timers/nsf/wait` — uint32 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/timers/pacing/flood` — uint32 range 5..100 — range, bads [4, 101], valids [5, 100, 52, 6, 99] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/timers/pacing/lsa-group` — uint32 range 10..1800 — range, bads [9, 1801], valids [10, 1800, 905, 11, 1799] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/timers/pacing/retransmission` — uint32 range 5..200 — range, bads [4, 201], valids [5, 200, 102, 6, 199] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/timers/throttle/lsa/delay` — uint32 range 0..600000 — range, bads [-1, 600001], valids [0, 600000, 300000, 1, 599999] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/timers/throttle/spf/delay` — uint32 range 1..600000 — range, bads [0, 600001], valids [1, 600000, 300000, 2, 599999] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/traffic-share/min` — enumeration {across-interfaces} — enumeration, bad ['bogus-value'], valids ['across-interfaces'] — plain (IV + SR/TE)
- `/native/router/router-ospf/ospf/process-id/ttl-security/all-interfaces/hops` — uint8 range 1..254 — range, bads [0, 255], valids [1, 254, 127, 2, 253] — plain (IV + SR/TE)

## 2. Reservations (fixed BEFORE any train generation)

- **Names / key dummies**: train states use key-dummy context
  process id 1 (round A) / 2 (round B), SR/TE variant process
  ids 1/2/1/3, area-id dummy 10.2.2.2 / 10.2.2.3 (train
  material, in the v4 train spirit). Holdout states use NEW,
  disjoint context: process id 5700, area-id 10.98.0.1 — the
  strings "10.98." and the `"id": 5700` key shape never appear
  in any train/dev record (the generator asserts this on every
  train batch).
- **Value domains**: holdout IV/SR/TE use value pools disjoint
  from the train pools per class (listed in
  `gen_corpus_v57.py`: range holdout bad = lower bound − 2,
  enumeration holdout bad = "not-a-real-value"; holdout valids
  are picked from in-range values outside the train valid set
  where the range admits one). Disjointness is additionally
  enforced by the zero-prompt-overlap gate (prompts embed the
  full state).
- Holdout-v57 = IV + SR/TE on the reserved ids/values only,
  split field `held_out_v57`, verified zero prompt overlap
  against every v1–v56 train/dev file, holdout-v3–v56, bench v1
  and test, in the generator AND by independent checker code,
  before it is committed.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v57** — IV (1 bad + 1 valid per class, all 165
   classes) + SR/TE (1 scenario per eligible class) from
   reserved material (§2).
2. **IV router-OSPF rest-of-tree** — the §1 classes, each with
   matched valid controls over the train domains, two rounds
   (round A process id 1; round B the same bads + remaining
   valids at process id 2, so prompts stay distinct).
3. **SR/TE router-OSPF rest-of-tree** — paired
   state_reconstruction / typed_edit records over the
   transparent-path applier (v4 `apply_edit` as the apply-check):
   set / add / unset scenarios over the 140 §1 plain classes
   (op rotation by class index, 4 variants per class, the
   v53/v55 pattern); the 25 key-target / choice-case classes
   are IV-only here.
4. **Finalize** — additions assembly, manifest_v57_addendum
   with strict coverage before/after, BUILD_V57_LOG completion,
   git freeze check on v1–v56 files.

Every batch: generate → yangson validate (drops reported, never
relabeled) → prompt dedupe against ALL prior splits/parts/
holdouts → independent verification (fresh checker per batch) →
BUILD_V57_LOG.md entry → commit, direct to main. No
"Co-Authored-By: Muse" trailer on any commit. Publishing: push
to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits for
milestones.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: Cisco-IOS-XE-bgp / Cisco-IOS-XE-rip absent
  from the scoped yangson library → no BGP/RIP instance
  arbitration; BGP/RIP stay PM-only. The same absence holds for
  Cisco-IOS-XE-eigrp, Cisco-IOS-XE-nhrp and Cisco-IOS-XE-ip
  (v55 §1) → EIGRP / NHRP / ip-arp / ip-sla stay PM-only for
  instance depth. Library unmodified.
- **VRF_DEF_MUST**: unchanged, out of scope.
- **NO_RENDERER**: no deterministic CLI renderer for the new
  families → PV skipped for them, unchanged.
- Reserved holdout pools (reserved-list interface facts,
  reserved-hash facts) stay holdout-only — never reused for
  train (hard rule).

## 5. After v57

RS profiles over the v57 range classes (v58, the v55→v56
pattern), then cross-family compositions or new arbitrable
ground. Training stays held until Avinash says run it; the
future run's base model is NOT Qwen (US model, "Thinking
Systems Inkling 2 Mini", name as he stated it); $0 spend.
