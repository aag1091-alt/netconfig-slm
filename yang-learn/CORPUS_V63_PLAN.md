# Corpus v63 plan — DEPTH tranche 61 (IV + SR/TE, l2vpn tree)

Status: written 2026-12-04 BEFORE any v63 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. This tranche takes the
`/native/l2vpn/` tree (Cisco-IOS-XE-l2vpn: EVPN instances / ethernet
segments / profiles, VFI, xconnect, pseudowire, SD-WAN L2VPN), which
has PM breadth only (v5/v6) and never IV/SR/TE/RS depth. It is the
largest of the five future frontiers named in the v61 plan §1 probe
(120 GO of 136 probed there; reproduced exactly by the fresh probe
in §1 below). RS profiles over this ground are deferred to v64
(the v61→v62 pattern). No Codex gate. Corpus v1–v62 files are
FROZEN. All v63 work lands as new files: `gen_corpus_v63.py`,
`corpus/parts_v63/`, `corpus/instances_v63/`,
`corpus/train_v63_additions.jsonl`, `corpus/dev_v63_additions.jsonl`,
`corpus/holdout_v63.jsonl`, `corpus/BUILD_V63_LOG.md`,
`corpus/manifest_v63_addendum.json`, `verify_v63_holdout.py`,
`verify_v63_iv.py`, `verify_v63_srte.py` (+ `verify_v63_common.py`).

Method is v61's, unchanged: facts ONLY from pyang (wide load via
`gen_corpus_v4.wide_facts`); verdicts ONLY from yangson against
the scoped library (`scoped-library.json`, 64 modules, UNMODIFIED
— blocker B1 stands: BGP/RIP PM-only). The Cisco-IOS-XE-l2vpn
module IS in the scoped library, so arbitration is possible in
principle. States are built by a generic chain-driven builder
(the v49/v53/v57/v59/v61 pattern: each class carries its pyang
schema chain — containers/lists/keys, choice and case nodes elided
in instance JSON exactly as yangson expects — and states are built
by walking the chain, qualifying each node's JSON key iff its
defining module differs from its parent's). Intended labels
yangson disagrees with are DROPPED and reported, never relabeled.
Every batch is verified by fresh independent checker code
(`verify_v63_*.py`). PV is skipped (NO_RENDERER).

Baseline (verified 2026-12-04 by line count): corpus total
**100,441 train**, dev (incl. base) 4,373, holdouts total 9,395.
Coverage after v62 (strict, v3_coverage.py): **75,060 raw /
39,724 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 75,060 = 97.4% of the goal). This is a DEPTH tranche over
leaves already PM-evidenced (the l2vpn tree was PM-covered in
v5/v6), so coverage is expected to stay ~flat — the gain is
instance-family depth, reported as such.

## 1. Yangson arbitration probes (run pre-generation, 2026-12-04)

Candidate supply: the wide pyang facts under `/native/l2vpn/`
(transparent form) with a range or enumeration type, no must/when,
no union — the v53/v55/v57/v59/v61 §1 filter: **137 candidates**
measured (77 ranges, 59 enumerations, 1 multi-interval range).
One candidate was excluded BEFORE probing:
`/native/l2vpn/evpn_cont/evpn-ethernet-segment/evpn/ethernet-segment/identifier/type/identifier-type`
(uint8 range `0..None | 3..None` — a two-interval range whose
value derivation is undefined in the established method; disclosed,
not padded). The remaining **136 candidates** were probed with
`gen_corpus_v4.validate4` (yangson, scoped library, unmodified):
477 instances in total (per class: both range-boundary bads or the
enumeration bad, plus two valid values), states built by the
chain-driven builder with train-context key dummies (list name
EXP63A). **120 classes arbitrated exactly as intended** (every bad
rejected with an error citing the target leaf node, every good
accepted); **16 NO-GO**, excluded at plan time (the NO_GO set in
`gen_corpus_v63.py`). All 16 NO-GO classes kept 0 of their probe
cases — their VALID states were rejected by the minimal chain
state: the twelve `/native/l2vpn/sdwan-l2vpn/` classes (the whole
SD-WAN subtree — sibling constraints the minimal chain state does
not satisfy, the v55/v61 NO-GO pattern) and the four EVPN VPWS
`service-instance-id` classes (key leaves under a choice whose
sibling case data the minimal state lacks). No class was
relabelled and no state was enriched to rescue a class — the
v53/v55/v61 discipline. The counts reproduce the v61 plan §1
l2vpn probe (120 GO / 16 NO-GO of 136) exactly.

SR/TE eligibility (the v49 §3 filter): the target leaf is a list
key in 7 classes; a choice/case node appears in the chain of 58
further classes (one class is both) — those **64 classes are
IV-only** here, disclosed, not padded. The remaining **56 plain
classes** (no key target, no choice/case in chain) are IV + SR/TE
eligible.

GO classes (all under `/native/l2vpn`; type from pyang wide
facts, leaf must/when-free in every case; "plain" = IV + SR/TE
eligible):

- `/native/l2vpn/evpn_cont/evpn-ethernet-segment/evpn/ethernet-segment/df-election-new/df-wait-time/msec` — uint16 range 1..999 — range, bads [0, 1000], valids [1, 999, 500, 2, 998] — plain (IV + SR/TE)
- `/native/l2vpn/evpn_cont/evpn-ethernet-segment/evpn/ethernet-segment/df-election-new/df-wait-time/wait-time` — uint8 range 0..10 — range, bads [-1, 11], valids [0, 10, 5, 1, 9] — plain (IV + SR/TE)
- `/native/l2vpn/evpn_cont/evpn-ethernet-segment/evpn/ethernet-segment/df-election-new/preempt-time` — uint16 range 1..3600 — range, bads [0, 3601], valids [1, 3600, 1800, 2, 3599] — plain (IV + SR/TE)
- `/native/l2vpn/evpn_cont/evpn-ethernet-segment/evpn/ethernet-segment/df-election/wait-time` — uint8 range 1..10 — range, bads [0, 11], valids [1, 10, 5, 2, 9] — plain (IV + SR/TE)
- `/native/l2vpn/evpn_cont/evpn-ethernet-segment/evpn/ethernet-segment/es-value` — uint16 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — KEY-TARGET (IV-only)
- `/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/evpn-instance-num` — uint16 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — KEY-TARGET (IV-only)
- `/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/point-to-point/advertise/mac` — enumeration {disable, enable} — enum, bads ['bogus-value'], valids ['disable', 'enable'] — choice/case in chain (IV-only)
- `/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/point-to-point/default-gateway/advertise` — enumeration {disable, enable} — enum, bads ['bogus-value'], valids ['disable', 'enable'] — choice/case in chain (IV-only)
- `/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/point-to-point/encapsulation` — enumeration {vxlan, mpls} — enum, bads ['bogus-value'], valids ['vxlan', 'mpls'] — choice/case in chain (IV-only)
- `/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/point-to-point/multicast/advertise` — enumeration {disable, enable, sync-only} — enum, bads ['bogus-value'], valids ['disable', 'enable', 'sync-only'] — choice/case in chain (IV-only)
- `/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/point-to-point/multihoming/aliasing` — enumeration {disable, enable} — enum, bads ['bogus-value'], valids ['disable', 'enable'] — choice/case in chain (IV-only)
- `/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/point-to-point/vpws/context/service/source` — uint32 range 1..16777215 — range, bads [0, 16777216], valids [1, 16777215, 8388608, 2, 16777214] — choice/case in chain (IV-only)
- `/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/point-to-point/vpws/context/service/target` — uint32 range 1..16777215 — range, bads [0, 16777216], valids [1, 16777215, 8388608, 2, 16777214] — choice/case in chain (IV-only)
- `/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/vlan-aware/advertise/mac` — enumeration {disable, enable} — enum, bads ['bogus-value'], valids ['disable', 'enable'] — choice/case in chain (IV-only)
- `/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/vlan-aware/default-gateway/advertise` — enumeration {disable, enable} — enum, bads ['bogus-value'], valids ['disable', 'enable'] — choice/case in chain (IV-only)
- `/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/vlan-aware/encapsulation` — enumeration {vxlan, mpls} — enum, bads ['bogus-value'], valids ['vxlan', 'mpls'] — choice/case in chain (IV-only)
- `/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/vlan-aware/multicast/advertise` — enumeration {disable, enable, sync-only} — enum, bads ['bogus-value'], valids ['disable', 'enable', 'sync-only'] — choice/case in chain (IV-only)
- `/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/vlan-aware/multihoming/aliasing` — enumeration {disable, enable} — enum, bads ['bogus-value'], valids ['disable', 'enable'] — choice/case in chain (IV-only)
- `/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/vlan-aware/vpws/context/service/source` — uint32 range 1..16777215 — range, bads [0, 16777216], valids [1, 16777215, 8388608, 2, 16777214] — choice/case in chain (IV-only)
- `/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/vlan-aware/vpws/context/service/target` — uint32 range 1..16777215 — range, bads [0, 16777216], valids [1, 16777215, 8388608, 2, 16777214] — choice/case in chain (IV-only)
- `/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/vlan-based/advertise/mac` — enumeration {disable, enable} — enum, bads ['bogus-value'], valids ['disable', 'enable'] — choice/case in chain (IV-only)
- `/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/vlan-based/default-gateway/advertise` — enumeration {disable, enable} — enum, bads ['bogus-value'], valids ['disable', 'enable'] — choice/case in chain (IV-only)
- `/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/vlan-based/encapsulation` — enumeration {vxlan, mpls} — enum, bads ['bogus-value'], valids ['vxlan', 'mpls'] — choice/case in chain (IV-only)
- `/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/vlan-based/multicast/advertise` — enumeration {disable, enable, sync-only} — enum, bads ['bogus-value'], valids ['disable', 'enable', 'sync-only'] — choice/case in chain (IV-only)
- `/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/vlan-based/multihoming/aliasing` — enumeration {disable, enable} — enum, bads ['bogus-value'], valids ['disable', 'enable'] — choice/case in chain (IV-only)
- `/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/vlan-based/vpws/context/service/source` — uint32 range 1..16777215 — range, bads [0, 16777216], valids [1, 16777215, 8388608, 2, 16777214] — choice/case in chain (IV-only)
- `/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/vlan-based/vpws/context/service/target` — uint32 range 1..16777215 — range, bads [0, 16777216], valids [1, 16777215, 8388608, 2, 16777214] — choice/case in chain (IV-only)
- `/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/vlan-bundle/advertise/mac` — enumeration {disable, enable} — enum, bads ['bogus-value'], valids ['disable', 'enable'] — choice/case in chain (IV-only)
- `/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/vlan-bundle/default-gateway/advertise` — enumeration {disable, enable} — enum, bads ['bogus-value'], valids ['disable', 'enable'] — choice/case in chain (IV-only)
- `/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/vlan-bundle/encapsulation` — enumeration {vxlan, mpls} — enum, bads ['bogus-value'], valids ['vxlan', 'mpls'] — choice/case in chain (IV-only)
- `/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/vlan-bundle/multicast/advertise` — enumeration {disable, enable, sync-only} — enum, bads ['bogus-value'], valids ['disable', 'enable', 'sync-only'] — choice/case in chain (IV-only)
- `/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/vlan-bundle/multihoming/aliasing` — enumeration {disable, enable} — enum, bads ['bogus-value'], valids ['disable', 'enable'] — choice/case in chain (IV-only)
- `/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/vlan-bundle/vpws/context/service/source` — uint32 range 1..16777215 — range, bads [0, 16777216], valids [1, 16777215, 8388608, 2, 16777214] — choice/case in chain (IV-only)
- `/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/vlan-bundle/vpws/context/service/target` — uint32 range 1..16777215 — range, bads [0, 16777216], valids [1, 16777215, 8388608, 2, 16777214] — choice/case in chain (IV-only)
- `/native/l2vpn/evpn_cont/evpn/ip/duplication/limit` — uint16 range 2..1000 — range, bads [1, 1001], valids [2, 1000, 501, 3, 999] — plain (IV + SR/TE)
- `/native/l2vpn/evpn_cont/evpn/ip/duplication/time` — uint32 range 10..36000 — range, bads [9, 36001], valids [10, 36000, 18005, 11, 35999] — plain (IV + SR/TE)
- `/native/l2vpn/evpn_cont/evpn/ip/local-learning/limit/per-mac/ipv4` — uint32 range 0..32000 — range, bads [-1, 32001], valids [0, 32000, 16000, 1, 31999] — plain (IV + SR/TE)
- `/native/l2vpn/evpn_cont/evpn/ip/local-learning/limit/per-mac/ipv6` — uint32 range 0..32000 — range, bads [-1, 32001], valids [0, 32000, 16000, 1, 31999] — plain (IV + SR/TE)
- `/native/l2vpn/evpn_cont/evpn/ip/local-learning/time/down` — uint32 range 1..1440 — range, bads [0, 1441], valids [1, 1440, 720, 2, 1439] — plain (IV + SR/TE)
- `/native/l2vpn/evpn_cont/evpn/ip/local-learning/time/poll` — uint32 range 1..1440 — range, bads [0, 1441], valids [1, 1440, 720, 2, 1439] — plain (IV + SR/TE)
- `/native/l2vpn/evpn_cont/evpn/ip/local-learning/time/reachable` — uint32 range 1..1440 — range, bads [0, 1441], valids [1, 1440, 720, 2, 1439] — plain (IV + SR/TE)
- `/native/l2vpn/evpn_cont/evpn/ip/local-learning/time/stale` — uint32 range 1..1440 — range, bads [0, 1441], valids [1, 1440, 720, 2, 1439] — plain (IV + SR/TE)
- `/native/l2vpn/evpn_cont/evpn/mac/duplication/limit` — uint16 range 2..1000 — range, bads [1, 1001], valids [2, 1000, 501, 3, 999] — plain (IV + SR/TE)
- `/native/l2vpn/evpn_cont/evpn/mac/duplication/time` — uint32 range 10..36000 — range, bads [9, 36001], valids [10, 36000, 18005, 11, 35999] — plain (IV + SR/TE)
- `/native/l2vpn/evpn_cont/evpn/multihoming/ethernet-segment/auto/id-range/end` — uint16 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — plain (IV + SR/TE)
- `/native/l2vpn/evpn_cont/evpn/multihoming/ethernet-segment/auto/id-range/start` — uint16 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — plain (IV + SR/TE)
- `/native/l2vpn/evpn_cont/evpn/multihoming/ethernet-segment/bringup/interface-count` — uint16 range 1..48 — range, bads [0, 49], valids [1, 48, 24, 2, 47] — plain (IV + SR/TE)
- `/native/l2vpn/evpn_cont/evpn/multihoming/ethernet-segment/bringup/interval` — uint16 range 1..3600 — range, bads [0, 3601], valids [1, 3600, 1800, 2, 3599] — plain (IV + SR/TE)
- `/native/l2vpn/evpn_cont/evpn/multihoming/ethernet-segment/delay/seconds` — uint16 range 1..3600 — range, bads [0, 3601], valids [1, 3600, 1800, 2, 3599] — plain (IV + SR/TE)
- `/native/l2vpn/evpn_cont/evpn/multihoming/irb-interface/bringup/interface-count` — uint16 range 1..200 — range, bads [0, 201], valids [1, 200, 100, 2, 199] — plain (IV + SR/TE)
- `/native/l2vpn/evpn_cont/evpn/multihoming/irb-interface/bringup/interval` — uint16 range 1..3600 — range, bads [0, 3601], valids [1, 3600, 1800, 2, 3599] — plain (IV + SR/TE)
- `/native/l2vpn/evpn_cont/evpn/multihoming/irb-interface/delay/seconds` — uint16 range 1..3600 — range, bads [0, 3601], valids [1, 3600, 1800, 2, 3599] — plain (IV + SR/TE)
- `/native/l2vpn/evpn_cont/evpn/multihoming/peering/adjacent-new/bootup-delay` — uint16 range 0..3600 — range, bads [-1, 3601], valids [0, 3600, 1800, 1, 3599] — plain (IV + SR/TE)
- `/native/l2vpn/evpn_cont/evpn/router-id/interface/CEM-ACR` — uint8 range 0..255 — range, bads [-1, 256], valids [0, 255, 127, 1, 254] — choice/case in chain (IV-only)
- `/native/l2vpn/evpn_cont/evpn/router-id/interface/Loopback` — uint32 range 0..2147483647 — range, bads [-1, 2147483648], valids [0, 2147483647, 1073741823, 1, 2147483646] — choice/case in chain (IV-only)
- `/native/l2vpn/evpn_cont/evpn/router-id/interface/MFR` — uint32 range 0..2147483647 — range, bads [-1, 2147483648], valids [0, 2147483647, 1073741823, 1, 2147483646] — choice/case in chain (IV-only)
- `/native/l2vpn/evpn_cont/evpn/telemetry/enable/statistics/flush-timer` — uint16 range 1..3600 — range, bads [0, 3601], valids [1, 3600, 1800, 2, 3599] — plain (IV + SR/TE)
- `/native/l2vpn/evpn_cont/l2-profile-service-type/evpn/profile/profile-name-list/vlan-aware/advertise/mac` — enumeration {disable, enable} — enum, bads ['bogus-value'], valids ['disable', 'enable'] — choice/case in chain (IV-only)
- `/native/l2vpn/evpn_cont/l2-profile-service-type/evpn/profile/profile-name-list/vlan-aware/default-gateway/advertise` — enumeration {disable, enable} — enum, bads ['bogus-value'], valids ['disable', 'enable'] — choice/case in chain (IV-only)
- `/native/l2vpn/evpn_cont/l2-profile-service-type/evpn/profile/profile-name-list/vlan-aware/encapsulation` — enumeration {vxlan, mpls} — enum, bads ['bogus-value'], valids ['vxlan', 'mpls'] — choice/case in chain (IV-only)
- `/native/l2vpn/evpn_cont/l2-profile-service-type/evpn/profile/profile-name-list/vlan-aware/ethernet-tag` — enumeration {auto-vni, auto-vlan} — enum, bads ['bogus-value'], valids ['auto-vni', 'auto-vlan'] — choice/case in chain (IV-only)
- `/native/l2vpn/evpn_cont/l2-profile-service-type/evpn/profile/profile-name-list/vlan-aware/evi-base` — uint16 range 0..65535 — range, bads [-1, 65536], valids [0, 65535, 32767, 1, 65534] — choice/case in chain (IV-only)
- `/native/l2vpn/evpn_cont/l2-profile-service-type/evpn/profile/profile-name-list/vlan-aware/evi-id` — uint16 range 0..65535 — range, bads [-1, 65536], valids [0, 65535, 32767, 1, 65534] — choice/case in chain (IV-only)
- `/native/l2vpn/evpn_cont/l2-profile-service-type/evpn/profile/profile-name-list/vlan-aware/flooding-suppression/address-resolution` — enumeration {disable, enable} — enum, bads ['bogus-value'], valids ['disable', 'enable'] — choice/case in chain (IV-only)
- `/native/l2vpn/evpn_cont/l2-profile-service-type/evpn/profile/profile-name-list/vlan-aware/ip/local-learning` — enumeration {disable, enable} — enum, bads ['bogus-value'], valids ['disable', 'enable'] — choice/case in chain (IV-only)
- `/native/l2vpn/evpn_cont/l2-profile-service-type/evpn/profile/profile-name-list/vlan-aware/l2vni-base` — uint32 range 4096..16777215 — range, bads [4095, 16777216], valids [4096, 16777215, 8390655, 4097, 16777214] — choice/case in chain (IV-only)
- `/native/l2vpn/evpn_cont/l2-profile-service-type/evpn/profile/profile-name-list/vlan-aware/local-routing` — enumeration {disable, enable} — enum, bads ['bogus-value'], valids ['disable', 'enable'] — choice/case in chain (IV-only)
- `/native/l2vpn/evpn_cont/l2-profile-service-type/evpn/profile/profile-name-list/vlan-aware/multicast/advertise` — enumeration {disable, enable, sync-only} — enum, bads ['bogus-value'], valids ['disable', 'enable', 'sync-only'] — choice/case in chain (IV-only)
- `/native/l2vpn/evpn_cont/l2-profile-service-type/evpn/profile/profile-name-list/vlan-aware/multihoming/aliasing` — enumeration {disable, enable} — enum, bads ['bogus-value'], valids ['disable', 'enable'] — choice/case in chain (IV-only)
- `/native/l2vpn/evpn_cont/l2-profile-service-type/evpn/profile/profile-name-list/vlan-aware/replication-type/ingress-replication` — enumeration {ingress} — enum, bads ['bogus-value'], valids ['ingress'] — choice/case in chain (IV-only)
- `/native/l2vpn/evpn_cont/l2-profile/evpn/profile/default/advertise/mac` — enumeration {disable, enable} — enum, bads ['bogus-value'], valids ['disable', 'enable'] — plain (IV + SR/TE)
- `/native/l2vpn/evpn_cont/l2-profile/evpn/profile/default/default-gateway/advertise` — enumeration {disable, enable} — enum, bads ['bogus-value'], valids ['disable', 'enable'] — plain (IV + SR/TE)
- `/native/l2vpn/evpn_cont/l2-profile/evpn/profile/default/encapsulation` — enumeration {vxlan, mpls} — enum, bads ['bogus-value'], valids ['vxlan', 'mpls'] — plain (IV + SR/TE)
- `/native/l2vpn/evpn_cont/l2-profile/evpn/profile/default/ethernet-tag` — enumeration {auto-vni, auto-vlan} — enum, bads ['bogus-value'], valids ['auto-vni', 'auto-vlan'] — plain (IV + SR/TE)
- `/native/l2vpn/evpn_cont/l2-profile/evpn/profile/default/evi-base` — uint16 range 0..65535 — range, bads [-1, 65536], valids [0, 65535, 32767, 1, 65534] — plain (IV + SR/TE)
- `/native/l2vpn/evpn_cont/l2-profile/evpn/profile/default/evi-id` — uint16 range 0..65535 — range, bads [-1, 65536], valids [0, 65535, 32767, 1, 65534] — plain (IV + SR/TE)
- `/native/l2vpn/evpn_cont/l2-profile/evpn/profile/default/flooding-suppression/address-resolution` — enumeration {disable, enable} — enum, bads ['bogus-value'], valids ['disable', 'enable'] — plain (IV + SR/TE)
- `/native/l2vpn/evpn_cont/l2-profile/evpn/profile/default/ip/local-learning` — enumeration {disable, enable} — enum, bads ['bogus-value'], valids ['disable', 'enable'] — plain (IV + SR/TE)
- `/native/l2vpn/evpn_cont/l2-profile/evpn/profile/default/l2vni-base` — uint32 range 4096..16777215 — range, bads [4095, 16777216], valids [4096, 16777215, 8390655, 4097, 16777214] — plain (IV + SR/TE)
- `/native/l2vpn/evpn_cont/l2-profile/evpn/profile/default/local-routing` — enumeration {disable, enable} — enum, bads ['bogus-value'], valids ['disable', 'enable'] — plain (IV + SR/TE)
- `/native/l2vpn/evpn_cont/l2-profile/evpn/profile/default/multicast/advertise` — enumeration {disable, enable, sync-only} — enum, bads ['bogus-value'], valids ['disable', 'enable', 'sync-only'] — plain (IV + SR/TE)
- `/native/l2vpn/evpn_cont/l2-profile/evpn/profile/default/multihoming/aliasing` — enumeration {disable, enable} — enum, bads ['bogus-value'], valids ['disable', 'enable'] — plain (IV + SR/TE)
- `/native/l2vpn/evpn_cont/l2-profile/evpn/profile/default/replication-type/ingress-replication` — enumeration {ingress} — enum, bads ['bogus-value'], valids ['ingress'] — choice/case in chain (IV-only)
- `/native/l2vpn/evpn_cont/l2-profile/evpn/profile/profile-name-list/advertise/mac` — enumeration {disable, enable} — enum, bads ['bogus-value'], valids ['disable', 'enable'] — plain (IV + SR/TE)
- `/native/l2vpn/evpn_cont/l2-profile/evpn/profile/profile-name-list/default-gateway/advertise` — enumeration {disable, enable} — enum, bads ['bogus-value'], valids ['disable', 'enable'] — plain (IV + SR/TE)
- `/native/l2vpn/evpn_cont/l2-profile/evpn/profile/profile-name-list/encapsulation` — enumeration {vxlan, mpls} — enum, bads ['bogus-value'], valids ['vxlan', 'mpls'] — plain (IV + SR/TE)
- `/native/l2vpn/evpn_cont/l2-profile/evpn/profile/profile-name-list/ethernet-tag` — enumeration {auto-vni, auto-vlan} — enum, bads ['bogus-value'], valids ['auto-vni', 'auto-vlan'] — plain (IV + SR/TE)
- `/native/l2vpn/evpn_cont/l2-profile/evpn/profile/profile-name-list/evi-base` — uint16 range 0..65535 — range, bads [-1, 65536], valids [0, 65535, 32767, 1, 65534] — plain (IV + SR/TE)
- `/native/l2vpn/evpn_cont/l2-profile/evpn/profile/profile-name-list/evi-id` — uint16 range 0..65535 — range, bads [-1, 65536], valids [0, 65535, 32767, 1, 65534] — plain (IV + SR/TE)
- `/native/l2vpn/evpn_cont/l2-profile/evpn/profile/profile-name-list/flooding-suppression/address-resolution` — enumeration {disable, enable} — enum, bads ['bogus-value'], valids ['disable', 'enable'] — plain (IV + SR/TE)
- `/native/l2vpn/evpn_cont/l2-profile/evpn/profile/profile-name-list/ip/local-learning` — enumeration {disable, enable} — enum, bads ['bogus-value'], valids ['disable', 'enable'] — plain (IV + SR/TE)
- `/native/l2vpn/evpn_cont/l2-profile/evpn/profile/profile-name-list/l2vni-base` — uint32 range 4096..16777215 — range, bads [4095, 16777216], valids [4096, 16777215, 8390655, 4097, 16777214] — plain (IV + SR/TE)
- `/native/l2vpn/evpn_cont/l2-profile/evpn/profile/profile-name-list/local-routing` — enumeration {disable, enable} — enum, bads ['bogus-value'], valids ['disable', 'enable'] — plain (IV + SR/TE)
- `/native/l2vpn/evpn_cont/l2-profile/evpn/profile/profile-name-list/multicast/advertise` — enumeration {disable, enable, sync-only} — enum, bads ['bogus-value'], valids ['disable', 'enable', 'sync-only'] — plain (IV + SR/TE)
- `/native/l2vpn/evpn_cont/l2-profile/evpn/profile/profile-name-list/multihoming/aliasing` — enumeration {disable, enable} — enum, bads ['bogus-value'], valids ['disable', 'enable'] — plain (IV + SR/TE)
- `/native/l2vpn/evpn_cont/l2-profile/evpn/profile/profile-name-list/replication-type/ingress-replication` — enumeration {ingress} — enum, bads ['bogus-value'], valids ['ingress'] — choice/case in chain (IV-only)
- `/native/l2vpn/pseudowire/static-oam/class/timeout/refresh/send/interval` — uint32 range 1..4095 — range, bads [0, 4096], valids [1, 4095, 2048, 2, 4094] — plain (IV + SR/TE)
- `/native/l2vpn/pseudowire/static-oam/class/ttl` — uint8 range 1..255 — range, bads [0, 256], valids [1, 255, 128, 2, 254] — plain (IV + SR/TE)
- `/native/l2vpn/vfi/context/evpn/ethernet-segment/es-value` — uint16 range 1..65535 — range, bads [0, 65536], valids [1, 65535, 32768, 2, 65534] — plain (IV + SR/TE)
- `/native/l2vpn/vfi/context/member/ipv4/config-mem-vcid/encapsulation` — enumeration {mpls} — enum, bads ['bogus-value'], valids ['mpls'] — choice/case in chain (IV-only)
- `/native/l2vpn/vfi/context/member/ipv4/config-mem-vcid/mem-vcid` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — KEY-TARGET (IV-only)
- `/native/l2vpn/vfi/context/member/ipv4/encapsulation` — enumeration {mpls} — enum, bads ['bogus-value'], valids ['mpls'] — choice/case in chain (IV-only)
- `/native/l2vpn/vfi/context/member/pseudowire/encapsulation` — enumeration {mpls} — enum, bads ['bogus-value'], valids ['mpls'] — choice/case in chain (IV-only)
- `/native/l2vpn/vfi/context/member/pseudowire/mem-vcid` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/l2vpn/vfi/context/member/pseudowire/pseudowire-number` — uint32 range 1..100000 — range, bads [0, 100001], valids [1, 100000, 50000, 2, 99999] — KEY-TARGET (IV-only)
- `/native/l2vpn/vfi/context/mtu` — uint16 range 1500..9180 — range, bads [1499, 9181], valids [1500, 9180, 5340, 1501, 9179] — plain (IV + SR/TE)
- `/native/l2vpn/vfi/context/vpn/id` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — plain (IV + SR/TE)
- `/native/l2vpn/xconnect/context/xc-Mode-config-xconnect/member/interface/priority` — uint8 range 0..16 — range, bads [-1, 17], valids [0, 16, 8, 1, 15] — choice/case in chain (IV-only)
- `/native/l2vpn/xconnect/context/xc-Mode-config-xconnect/member/interface/service-instance-config/circuit-type/priority` — uint8 range 0..16 — range, bads [-1, 17], valids [0, 16, 8, 1, 15] — choice/case in chain (IV-only)
- `/native/l2vpn/xconnect/context/xc-Mode-config-xconnect/member/interface/service-instance-config/priority` — uint8 range 0..16 — range, bads [-1, 17], valids [0, 16, 8, 1, 15] — choice/case in chain (IV-only)
- `/native/l2vpn/xconnect/context/xc-Mode-config-xconnect/member/interface/service-instance-config/service-instance-id` — uint16 range 1..8000 — range, bads [0, 8001], valids [1, 8000, 4000, 2, 7999] — KEY-TARGET + choice/case in chain (IV-only)
- `/native/l2vpn/xconnect/context/xc-Mode-config-xconnect/member/ipv4/config-ipv4/encapsulation` — enumeration {mpls} — enum, bads ['bogus-value'], valids ['mpls'] — choice/case in chain (IV-only)
- `/native/l2vpn/xconnect/context/xc-Mode-config-xconnect/member/ipv4/config-ipv4/mem-vcid` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — KEY-TARGET (IV-only)
- `/native/l2vpn/xconnect/context/xc-Mode-config-xconnect/member/ipv4/config-ipv4/priority` — uint8 range 0..16 — range, bads [-1, 17], valids [0, 16, 8, 1, 15] — plain (IV + SR/TE)
- `/native/l2vpn/xconnect/context/xc-Mode-config-xconnect/member/pseudowire/ipv4/encapsulation` — enumeration {mpls} — enum, bads ['bogus-value'], valids ['mpls'] — choice/case in chain (IV-only)
- `/native/l2vpn/xconnect/context/xc-Mode-config-xconnect/member/pseudowire/ipv4/mem-vcid` — uint32 range 1..4294967295 — range, bads [0, 4294967296], valids [1, 4294967295, 2147483648, 2, 4294967294] — choice/case in chain (IV-only)
- `/native/l2vpn/xconnect/context/xc-Mode-config-xconnect/member/pseudowire/ipv4/priority` — uint8 range 0..16 — range, bads [-1, 17], valids [0, 16, 8, 1, 15] — choice/case in chain (IV-only)
- `/native/l2vpn/xconnect/context/xc-Mode-config-xconnect/member/pseudowire/pseudowire-group-priority/priority` — uint8 range 0..16 — range, bads [-1, 17], valids [0, 16, 8, 1, 15] — choice/case in chain (IV-only)
- `/native/l2vpn/xconnect/context/xc-Mode-config-xconnect/member/pseudowire/pseudowire-number` — uint32 range 1..100000 — range, bads [0, 100001], valids [1, 100000, 50000, 2, 99999] — KEY-TARGET (IV-only)
- `/native/l2vpn/xconnect/context/xc-Mode-config-xconnect/remote/circuit/id-config` — uint16 range 1..4095 — range, bads [0, 4096], valids [1, 4095, 2048, 2, 4094] — plain (IV + SR/TE)

NO-GO classes (excluded at plan time; every one kept 0 probe
cases — valid states rejected, see above):

- `/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/point-to-point/vpws/context/member/interface/service-instance-config/service-instance-id` — uint16 range 1..16384
- `/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/vlan-aware/vpws/context/member/interface/service-instance-config/service-instance-id` — uint16 range 1..16384
- `/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/vlan-based/vpws/context/member/interface/service-instance-config/service-instance-id` — uint16 range 1..16384
- `/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/vlan-bundle/vpws/context/member/interface/service-instance-config/service-instance-id` — uint16 range 1..16384
- `/native/l2vpn/sdwan-l2vpn/sdwan-instance/sdwan/instance/multipoint/active-election/wait-time` — uint32 range 1..3600
- `/native/l2vpn/sdwan-l2vpn/sdwan-instance/sdwan/instance/multipoint/flooding-suppression` — enumeration {enable, disable}
- `/native/l2vpn/sdwan-l2vpn/sdwan-instance/sdwan/instance/multipoint/ip/local-learning` — enumeration {enable, disable}
- `/native/l2vpn/sdwan-l2vpn/sdwan-instance/sdwan/instance/multipoint/l2protocol/forward/protocol` — enumeration {R4, R5, R6, R8, R9, RA, RB, RC, RD, RF, cdp, dtp, elmi, esmc, lacp, lldp, pagp, ptppd, stp, udld, vtp, dot1x}
- `/native/l2vpn/sdwan-l2vpn/sdwan-instance/sdwan/instance/point-to-point/active-election/wait-time` — uint32 range 1..3600
- `/native/l2vpn/sdwan-l2vpn/sdwan-instance/sdwan/instance/point-to-point/l2protocol/peer/protocol` — enumeration {R4, R5, R6, R8, R9, RA, RB, RC, RD, RF, cdp, dtp, elmi, esmc, lacp, lldp, pagp, ptppd, stp, udld, vtp, dot1x}
- `/native/l2vpn/sdwan-l2vpn/sdwan/ip/local-learning/limit/per-mac/ipv4` — uint32 range 0..32000
- `/native/l2vpn/sdwan-l2vpn/sdwan/ip/local-learning/limit/per-mac/ipv6` — uint32 range 0..32000
- `/native/l2vpn/sdwan-l2vpn/sdwan/ip/local-learning/time/down` — uint32 range 1..1440
- `/native/l2vpn/sdwan-l2vpn/sdwan/ip/local-learning/time/poll` — uint32 range 1..1440
- `/native/l2vpn/sdwan-l2vpn/sdwan/ip/local-learning/time/reachable` — uint32 range 1..1440
- `/native/l2vpn/sdwan-l2vpn/sdwan/ip/local-learning/time/stale` — uint32 range 1..1440
- `/native/l2vpn/evpn_cont/evpn-ethernet-segment/evpn/ethernet-segment/identifier/type/identifier-type` — uint8 range 0..None | 3..None (pre-probe exclusion: multi-interval range, value derivation undefined)

## 2. Reservations (holdout first)

Train key-dummy contexts: names EXP63A / EXP63B / EXP63C,
process-id dummy 1–3, ip 10.2.2.2 / 10.2.2.3 (the generic
`_dummy_for`/`_key_dummies` logic fills each list key from its
pyang type). Holdout-v63 is generated BEFORE any train part, from
NEW reservation material only: name HOLD63VPN, pid 6300, ip
10.99.0.1, plus the disjoint holdout value pools of the v61
`_values_for` pattern (range classes: bad a−2, valids drawn from
the reserved interior points; enumeration classes: bad
"not-a-real-value", first member as valid). 84 of the 120 GO
classes have a list ancestor, but only 58 classes' states
actually differ between the train and holdout contexts: 62
classes (36 with no list ancestor + 26 whose list keys are
context-invariant enumeration/numeric dummies) carry no
distinguishing context dummy in either split — for those, and
only those, disjointness rests on the disjoint value pools plus
the zero-prompt-overlap gate (gated in-generator: any holdout
prompt colliding with a prior file aborts the build;
independently verified). Reserved holdout pools from earlier
tranches (the 20,220 reserved-list interface facts, the 2,300
reserved-hash non-interface facts) stay holdout-only and are NOT
used here — holdout-v63 reservations are fresh v63 material.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v63** — IV + SR/TE from the §2 reservations only,
   split `held_out_v63`, zero prompt overlap against every
   v1–v62 file, gated in-generator.
2. **IV l2vpn** — the §1 classes, each with matched train-context
   cases (range: both boundary bads + valids split across two
   contexts; enumeration: bad + all members).
3. **SR/TE l2vpn** — paired state_reconstruction / typed_edit over
   the 56 eligible classes, op rotation set/add/unset by class
   index, 4 variants each.
4. **Finalize** — additions assembly, manifest_v63_addendum with
   strict coverage before/after, BUILD_V63_LOG completion, git
   freeze check on v1–v62 files.

Every batch: generate → yangson arbitration (validate4, drops
reported never relabeled) → prompt dedupe → independent
verification (fresh checker per batch) → BUILD_V63_LOG.md entry →
commit, direct to main. No "Co-Authored-By: Muse" trailer.
Publishing: push to origin + coverage Pages refresh is authorized
(Avinash, 2026-12-02); the slm.aag1091.com public-log clone is NOT
touched in this tranche. Hugging Face publishing still waits.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for EIGRP, NHRP,
  Cisco-IOS-XE-ip and Cisco-IOS-XE-umbrella. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v63

With v63 the l2vpn tree has IV/SR/TE depth over all 120
yangson-arbitrable classes probed in §1. Next: RS profiles over
the v63 range classes (v64, the v61→v62 pattern), then the other
subtrees probed in v61 plan §1 (mpls 106 GO, segment-routing 76
GO, cts 32 GO, object-group 43 GO) or cross-family compositions.
Training stays held until Avinash says run it; the future run's
base model is NOT Qwen (US model, "Thinking Systems Inkling 2
Mini", name as he stated it).
