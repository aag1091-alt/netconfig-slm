# Corpus v4 plan — BREADTH tranches (tranche 2)

Status: written 2026-11-28 BEFORE any v4 generation, per the mission
(board #125: move from depth to BREADTH toward 50% direct-evidence
coverage of the pinned /native inventory). Corpus v3 is a FROZEN
CHECKPOINT: no v3 corpus file, part, manifest, or the combined train
file is modified. All v4 work lands as new files: `gen_corpus_v4.py`,
`corpus/parts_v4/`, `corpus/train_v4_additions.jsonl`,
`corpus/dev_v4_additions.jsonl`, `corpus/holdout_v4.jsonl`,
`corpus/BUILD_V4_LOG.md`, `corpus/manifest_v4_addendum.json`.
Data only: no training, no eval runs, no publishing.

Platform pin unchanged: YangModels/yang `9c23db9`, IOS XE 26.2.1, cat9k
set, bundle `bundles/xe-2621`. Facts ONLY from pyang (wide load, the
`coverage/generate_coverage.load_schema` route — the closure load
cannot see augment-only modules such as Cisco-IOS-XE-bgp). Verdicts
ONLY from yangson against the scoped library
(`yang-learn/scoped-library.json`, 64 modules) — the library is NOT
extended by this build (see blockers).

Accounting: `v3_coverage.py` rules unchanged (a leaf is evidenced only
by a record that states/validates/edits it). Baseline (v3 combined):
**305 raw / 183 normalized** of 154,052 eligible (goal 77,026 raw =
50%).

## 1. Inventory (eligible leaves, from the calibrated coverage cache)

| subtree | raw | normalized | notes |
|---|---|---|---|
| interface/*/\u2026/ip | 16,186 | 965 | ~90 interface lists share the shape |
| interface/*/ipv6 | 9,614 | 517 | |
| interface/* direct children | 728 | 42 | description, duplex, … |
| ip/route (static) | 192 | 192 | + vrf/topology variants |
| router/router-ospf | 1,102 | 1,102 | process-id 580 + process-id-vrf 522 |
| router/ospfv3 | 1,358 | 1,358 | stretch |
| router/bgp | 10,270 | 10,270 | PM only — see blocker B1 |
| ip/access-list | 514 | 514 | extended 237, standard 25, role-based 137, fqdn 105 |
| ntp / snmp-server / aaa / vrf / route-map / line | 216 / 979 / 1,176 / 202 / 452 / 682 | same | stretch families |

PM-factable supply (constrained leaf facts, pyang wide load, eligible
only; measured 2026-11-28 pre-generation; a fact = type carries
range/enumeration/pattern/union/length, or a default, or a when/must,
or is a leaf-list):

| subtree | raw facts | normalized facts |
|---|---|---|
| interface/*/ip | 7,804 | 447 |
| interface/*/ipv6 | 5,105 | 273 |
| interface/* direct children | 531 | 33 |
| ip/route | 95 | 95 |
| router/router-ospf | 809 | 809 |
| router/ospfv3 | 963 | 963 |
| router/bgp | 10,270 | 10,270 (all carry an ancestor when/must; type-form only) |
| ip/access-list | 287 | 287 |
| ntp / snmp-server / aaa / vrf / route-map / line / ip/dhcp / ipv6 top / other ip | 94 / 165 / 604 / 122 / 296 / 290 / 91 / 850 / 2,234 | same |

Total constrained facts in the pinned tree: 99,491. PM batch 1 emits
type-form records: every normalized interface fact at 2 train lists,
every in-scope non-interface fact at its concrete path (BGP capped to
the basics subtrees — bgp/neighbor/timers/peer-group; AAA and ip-other
capped), targeting ≈3,800–4,200 records ≈ +3,800 raw / +3,700
normalized evidenced leaves if dedupe losses stay small.

## 2. Yangson arbitration probes (all run pre-generation, 2026-11-28)

Verdicts below are yangson's, against the scoped library:

- **Static routes** (`/native/ip/route`): unqualified JSON validates;
  bad prefix rejected (YangTypeError, pattern) at the expected node.
  VRF variant + `interface-next-hop` inside `fwd-list` validate. **GO**
  for IV/SR/TE/RS/PV/PM.
- **Interface IPv4** (`/native/interface/<List>/ip`): validates ONLY
  with `switchport-conf/switchport = false` in the entry (schema
  `must`: "To configure ip address, set switchport to false 1st").
  Primary + secondary + unnumbered shapes validate; address+unnumbered
  together rejected (SchemaError, choice); switchport=true + address
  rejected (SemanticError, must — v4's validator accepts SemanticError
  as a rejection class when the detail cites the expected node; the
  arbiter is still yangson, never the generator). **GO**.
- **OSPF** (`/native/router/router-ospf`): validates when the
  container is qualified `Cisco-IOS-XE-ospf:router-ospf` (unqualified
  fails RawMemberError); process/network/area shapes validate; area-id
  accepts both uint32 and dotted-quad forms; bad router-id rejected.
  **GO**.
- **ACL** (`/native/ip/access-list`): validates when the lists are
  qualified `Cisco-IOS-XE-acl:extended` / `:standard`; `sequence` is
  uint64 → JSON string; range ports are leaf pairs
  (`dst-range1/dst-range2`); bad port rejected (RawTypeError, union) at
  the expected node; bad protocol name rejected. **GO**.
- **BGP** (`/native/router/bgp`): RawMemberError even qualified —
  Cisco-IOS-XE-bgp is absent from the scoped library (augment-only
  module, not in the native+deviations closure). **BLOCKED for all
  instance families** (blocker B1). PM proceeds (pyang facts only, the
  v1–v3 PM precedent: PM records carry no instance and need no
  yangson verdict).

## 3. Task-family support per subtree

| subtree | PM | IV | SR | TE | RS | PV |
|---|---|---|---|---|---|---|
| interface ip (+ipv6 facts) | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ (address lines) |
| ip/route | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ (ip route lines) |
| router-ospf (+ospfv3 PM) | ✓ | ✓ | ✓ | ✓ | ✓ | — (no renderer; skip) |
| bgp | ✓ | ✗ B1 | ✗ B1 | ✗ B1 | ✗ B1 | ✗ B1 |
| access-list | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ (access-list lines) |
| stretch (ntp/snmp/aaa/vrf/route-map/line) | ✓ | probe-gated | probe-gated | probe-gated | ✓ | — |

## 4. Reservations (fixed BEFORE any train generation)

Holdout-v4 is built only from reserved material; train generation
mechanically excludes it:

- **Interface lists**: FiveGigabitEthernet + TwoGigabitEthernet are
  holdout-only for all interface families. TwentyFiveGigE +
  HundredGigE stay excluded from ALL v4 train (holdout-v3 PM probes).
- **Value domains**: holdout uses TEST-NET-2/3 (198.51.100.0/24,
  203.0.113.0/24) and 2001:db8:… addressing exclusively; train uses
  10/8, 172.16/12, 192.168/16 pools only.
- **OSPF**: holdout process-id 65100, areas 51 / 0.0.0.51; train pids
  {1, 10, 100, 110}, areas {0, 1, 2, 3, 0.0.0.1}.
- **Static routes**: holdout VRF `HO-VRF` + topology `holdout-topo`;
  train VRFs {BLUE, RED, MGMT}.
- **ACL**: holdout names {HOLDOUT-ACL, EVAL-EDGE}; train names
  {EDGE-IN, EDGE-OUT, MGMT-ACCESS, WEB-FILTER, BLOCK-LIST, GUEST-IN}.
- **RS profiles**: train P15–P20; holdout P21–P22 (P1–P6 bench/v1,
  P7–P12 v3 train, P13/P14 holdout-v3 — none reused).
- Holdout-v4 assembles incrementally per batch family and is verified
  zero prompt overlap against v1+v2+v3 train/dev, holdout-v3, bench v1
  prompts, and all v4 train/dev parts before each commit that adds to
  it.

## 5. Batch order

0. This plan + inventory probe (commit before generating).
1. **PM breadth** — constrained facts across iface-ip, iface-ipv6,
   ip/route, router-ospf, ospfv3, bgp, acl + stretch scouting. One
   record per concrete path, up to 2–3 paths per normalized fact
   (breadth first), collision-driven variant shifting as in v3.
2. **IV iface-ip** — pattern/range/must/choice classes from probed
   shapes (primary/secondary address+mask patterns, mtu range,
   helper-address pattern, switchport must, address-choice).
3. **IV routing + ACL** — prefix/mask/fwd patterns, metric ranges;
   OSPF pid/area/router-id/network classes; ACL sequence/action/
   protocol/port/mask classes incl. choice traps.
4. **SR/TE iface-ip + static routes** — routed-port states, address
   set/change/remove edits; route add/change/remove.
5. **SR/TE OSPF + ACL** — process/network/area edits; ACE
   add/change/remove edits.
6. **RS P15–P20** — declarative profiles over the new subtrees
   (static next-hop presence, OSPF area membership, ACL
   action/protocol/port properties, routed-port properties).
7. **PV** — CLI↔JSON paired views for iface-ip address lines, static
   route lines, ACL entries (deterministic renderer +
   ciscoconfparse2 round-trip gate, fresh parser per family).
8. **Holdout-v4** assembly + verification.
9. **Stretch** (supply permitting): interface admin (description /
   shutdown-adjacent leaves), NTP/SNMP/AAA PM + probe-gated IV/SR.
10. Finalize: additions assembly, manifest_v4_addendum, coverage
    summary, final report.

Every batch: generate → yangson validate (intended labels yangson
disagrees with are DROPPED and reported, never relabeled) → prompt
dedupe against ALL prior splits/parts/holdouts → INDEPENDENT
verification (fresh checker code per batch, not the generator's own
logic) → BUILD_V4_LOG.md entry (counts + newly evidenced raw/normalized
paths + running total vs 77,026) → commit + push.

## 6. Blockers

- **B1 (library)**: Cisco-IOS-XE-bgp (and Cisco-IOS-XE-rip) are absent
  from the scoped yangson library, so no BGP/RIP instance can be
  arbitrated. Extending the library requires re-validating every prior
  verdict (v1–v3) against the new library — NOT done unilaterally.
  BGP proceeds PM-only in v4. Flagged for a parent/Avinash decision.
- Subtrees whose shapes fail probing during generation get a reason
  code in BUILD_V4_LOG.md and are skipped, never stalled on.
