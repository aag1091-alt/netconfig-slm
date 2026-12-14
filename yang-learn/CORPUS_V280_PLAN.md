# Corpus v280 plan — DEPTH tranche 277 (IV + SR/TE, /native/interface/Port-channel-subinterface, all subtrees) — COMPANION-STATE METHODOLOGY EXTENSION

Status: written 2026-12-14 BEFORE any v280 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v279 completed the
ATM-ACRsubinterface tree and named the remaining frontier:
cross-family compositions, or a planned companion-state methodology
extension for the Port-channel-subinterface /
L2LISP-subinterface / MFR-subinterface ground. This tranche is that
planned extension, scoped to Port-channel-subinterface ONLY (the
largest remaining non-reserved interface ground, 340 candidate
classes probed in v235). RS profiles are deferred to v281
(the v278→v279 pattern).

Reservation check (PASSED, re-verified 2026-12-14):
Port-channel-subinterface is NOT one of the twenty-nine reserved
holdout lists (NO_TRAIN_LISTS21 in gen_corpus_v21.py — the set is
AppNav-Compress, AppNav-UnCompress, Async, BD-VIF, BDI, Bundle,
Embedded-Service-Engine, Ethernet, Ethernet-Internal,
FiveGigabitEthernet, GMPLS, Group-Async, HSR-ring, HundredGigE,
L2LISP, LORAWAN, MFR, PRP-channel, SM, Service-Engine,
TwentyFiveGigE, TwoGigabitEthernet, Virtual-PPP, Virtual-WPAN,
WPAN, Wlan-GigabitEthernet, nve, vasileft, vasiright), and neither
is its companion parent list Port-channel. No reserved pool is
touched; reservations below are fresh names/values only.

Port-channel-subinterface is a CONTAINER (module
Cisco-IOS-XE-interfaces); the nested list is `Port-channel` inside
it, keyed by `name`, a string whose pattern is
`[1-9][0-9]*\.[1-9][0-9]*` (e.g. "1.1") — v235 plan, re-verified
from the pyang wide load by the §1 probe derivation.

Baseline (counted on disk 2026-12-14, manifest accounting):
train 197,995 / dev 12,718 / holdouts 39,067; coverage strict
75,189 raw / 39,775 normalized (97.6% of the 77,026 goal).

## 1. Companion-state probe (fresh, run pre-generation 2026-12-14)

The v235 probe (chain-only states) found 0 GO / 340 NO-GO and
diagnosed the blocker exactly (hidden_files/v235probe/
DIAGNOSIS.md): the subinterface list's KEY leaf `name` carries a
cross-tree must — "To create a Port-channel subinterface, the
Port-channel interface needs to be created 1st" — referencing the
sibling parent list /native/interface/Port-channel, and the
identical instance plus a companion parent entry
`/native/interface/Port-channel/Port-channel[name=1]` validates
Valid (must_companion_test.json).

This tranche's probe (`probe_v280.py` in the goal's
hidden_files/v280probe/ — the v235 probe adapted ONLY by the
companion-state construction in build_state and the output
names; one valid + one bad instance per class, yangson verdicts
only, scoped library UNMODIFIED):

- **340 candidates** (transp-distinct, range/enumeration, no
  must/when on the TARGET leaf, no union, defining module in the
  scoped library), **0 PRE_EXCLUDED**, 680 instances.
- Arbitration with companion states: **285 GO / 55 NO-GO**.
  GO: 238 range / 47 enumeration; by subtree (segment under the
  nested Port-channel list): ospfv3 103, isis 42, ip 35,
  plim 33, switchport-config 16, l2protocol-tunnel 14, ipv6 12,
  carrier-delay 6, mpls 4, srr-queue 4, backup 3, loopback 3,
  port-settings 3, uplink-extension 3, energywise 2, eapol 1,
  mac 1. Of the 285 GO classes, 190 are probe-eligible (not
  key-target, no choice/case ancestor) and **187 are SR/TE-eligible
  under the generator rule** (the generator additionally excludes
  the 3 single-member enumerations eapol/eth-type,
  ospfv3/database-filter/all and plim/qos/input/map/cos/cos-range/
  range-val). The class derivation is re-run pre-generation in
  this tranche (derive_v280.py in hidden_files/v280probe/:
  exactly 285 classes, 187 eligible, 0 PRE_EXCLUDED, identical to
  the probe GO set).
- NO-GO (55): isis 21, ipv6 10, ip 7, ospfv3 4, pppoe-session 3,
  datalink 2, mpls 2, channel-protocol 1, clns 1, duplex 1,
  port-settings 1, pppoe 1, pppoe-client 1 — recorded in the
  generator's NO_GO set for provenance and excluded at plan time.
  (Drops in the probe: verdict 51, node-mismatch 25, class 20
  across the 110 NO-GO instances — the same rejection classes as
  earlier NO-GO slices; these classes keep their PM breadth only.)

**Scope of this tranche: all 285 GO classes** (IV over all 285;
SR/TE over the 187 eligible):

- `/native/interface/Port-channel-subinterface/Port-channel/backup/interface/CEM-ACR` — uint8 range 0..255
- `/native/interface/Port-channel-subinterface/Port-channel/backup/interface/Loopback` — uint32 range 0..2147483647
- `/native/interface/Port-channel-subinterface/Port-channel/backup/interface/MFR` — uint32 range 0..2147483647
- `/native/interface/Port-channel-subinterface/Port-channel/carrier-delay/down/msec` — uint16 range 0..1000
- `/native/interface/Port-channel-subinterface/Port-channel/carrier-delay/down/seconds` — uint8 range 0..60
- `/native/interface/Port-channel-subinterface/Port-channel/carrier-delay/msec` — uint16 range 0..1000
- `/native/interface/Port-channel-subinterface/Port-channel/carrier-delay/seconds` — uint8 range 0..60
- `/native/interface/Port-channel-subinterface/Port-channel/carrier-delay/up/msec` — uint16 range 0..1000
- `/native/interface/Port-channel-subinterface/Port-channel/carrier-delay/up/seconds` — uint8 range 0..60
- `/native/interface/Port-channel-subinterface/Port-channel/eapol/eth-type` — enumeration {876F}
- `/native/interface/Port-channel-subinterface/Port-channel/energywise/level/range` — uint8 range 0..10
- `/native/interface/Port-channel-subinterface/Port-channel/energywise/level/recurrence/importance/range` — uint16 range 1..100
- `/native/interface/Port-channel-subinterface/Port-channel/ip/igmp/helper-address/udl/CEM-ACR` — uint8 range 0..255
- `/native/interface/Port-channel-subinterface/Port-channel/ip/igmp/helper-address/udl/Loopback` — uint32 range 0..2147483647
- `/native/interface/Port-channel-subinterface/Port-channel/ip/igmp/helper-address/udl/MFR` — uint32 range 0..2147483647
- `/native/interface/Port-channel-subinterface/Port-channel/ip/igmp/last-member-query-count` — uint8 range 1..7
- `/native/interface/Port-channel-subinterface/Port-channel/ip/igmp/last-member-query-interval` — uint16 range 100..25500
- `/native/interface/Port-channel-subinterface/Port-channel/ip/igmp/limit-container/limit` — uint16 range 1..64000
- `/native/interface/Port-channel-subinterface/Port-channel/ip/igmp/mroute-proxy/CEM-ACR` — uint8 range 0..255
- `/native/interface/Port-channel-subinterface/Port-channel/ip/igmp/mroute-proxy/Loopback` — uint32 range 0..2147483647
- `/native/interface/Port-channel-subinterface/Port-channel/ip/igmp/mroute-proxy/MFR` — uint32 range 0..2147483647
- `/native/interface/Port-channel-subinterface/Port-channel/ip/igmp/proxy-report-interval` — uint16 range 1..18000
- `/native/interface/Port-channel-subinterface/Port-channel/ip/igmp/querier-timeout` — uint16 range 60..300
- `/native/interface/Port-channel-subinterface/Port-channel/ip/igmp/query-interval` — uint16 range 1..18000
- `/native/interface/Port-channel-subinterface/Port-channel/ip/igmp/query-max-response-time` — uint16 range 1..25
- `/native/interface/Port-channel-subinterface/Port-channel/ip/igmp/robustness-variable` — uint8 range 1..7
- `/native/interface/Port-channel-subinterface/Port-channel/ip/igmp/tcn/query/count` — uint16 range 1..10
- `/native/interface/Port-channel-subinterface/Port-channel/ip/igmp/tcn/query/interval` — uint16 range 1..255
- `/native/interface/Port-channel-subinterface/Port-channel/ip/igmp/v3-query-max-response-time` — uint16 range 1..3175
- `/native/interface/Port-channel-subinterface/Port-channel/ip/igmp/version` — uint8 range 1..3
- `/native/interface/Port-channel-subinterface/Port-channel/ip/router-ospf/ospf/authentication-key/auth-type` — uint8 range 0..7
- `/native/interface/Port-channel-subinterface/Port-channel/ip/router-ospf/ospf/cost` — uint16 range 1..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ip/router-ospf/ospf/dead-interval` — uint16 range 1..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ip/router-ospf/ospf/delay/normalize/interval` — uint32 range 1..16777215
- `/native/interface/Port-channel-subinterface/Port-channel/ip/router-ospf/ospf/delay/normalize/offset` — uint32 range 0..16777215
- `/native/interface/Port-channel-subinterface/Port-channel/ip/router-ospf/ospf/hello-interval` — uint32 range 1..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ip/router-ospf/ospf/message-digest-key/id` — uint8 range 1..255
- `/native/interface/Port-channel-subinterface/Port-channel/ip/router-ospf/ospf/message-digest-key/md5/auth-type` — uint8 range 0..7
- `/native/interface/Port-channel-subinterface/Port-channel/ip/router-ospf/ospf/multi-area/multi-area-id-cost/cost` — uint32 range 1..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ip/router-ospf/ospf/multi-area/multi-area-id-delay/delay/normalize/interval` — uint32 range 1..16777215
- `/native/interface/Port-channel-subinterface/Port-channel/ip/router-ospf/ospf/multi-area/multi-area-id-delay/delay/normalize/offset` — uint32 range 0..16777215
- `/native/interface/Port-channel-subinterface/Port-channel/ip/router-ospf/ospf/packet-size` — uint32 range 576..10000
- `/native/interface/Port-channel-subinterface/Port-channel/ip/router-ospf/ospf/priority` — uint8 range 0..255
- `/native/interface/Port-channel-subinterface/Port-channel/ip/router-ospf/ospf/resync-timeout` — uint32 range 1..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ip/router-ospf/ospf/retransmit-interval` — uint32 range 1..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ip/router-ospf/ospf/transmit-delay` — uint32 range 1..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ip/router-ospf/ospf/ttl-security/hops` — uint8 range 1..254
- `/native/interface/Port-channel-subinterface/Port-channel/ipv6/nd/ra/interval/interval_sec` — uint16 range 4..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ipv6/nd/ra/specific-route/lifetime` — uint32 range 0..4294967295
- `/native/interface/Port-channel-subinterface/Port-channel/ipv6/nd/ra/specific-route/preference` — enumeration {High, Medium, Low}
- `/native/interface/Port-channel-subinterface/Port-channel/ipv6/ospf/cost` — uint16 range 1..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ipv6/ospf/database-filter/all` — enumeration {out}
- `/native/interface/Port-channel-subinterface/Port-channel/ipv6/ospf/dead-interval` — uint16 range 1..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ipv6/ospf/hello-interval` — uint32 range 1..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ipv6/ospf/packet-size` — uint32 range 576..10000
- `/native/interface/Port-channel-subinterface/Port-channel/ipv6/ospf/priority` — uint8 range 0..255
- `/native/interface/Port-channel-subinterface/Port-channel/ipv6/ospf/process/instance` — uint8 range 0..31
- `/native/interface/Port-channel-subinterface/Port-channel/ipv6/ospf/retransmit-interval` — uint32 range 1..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ipv6/ospf/transmit-delay` — uint32 range 1..65535
- `/native/interface/Port-channel-subinterface/Port-channel/isis/circuit-type/levels` — enumeration {level-1, level-1-2, level-2-only}
- `/native/interface/Port-channel-subinterface/Port-channel/isis/csnp-interval/csnp-interval-list/levels` — enumeration {level-1, level-2}
- `/native/interface/Port-channel-subinterface/Port-channel/isis/delay/normalize/interval` — uint32 range 1..16777215
- `/native/interface/Port-channel-subinterface/Port-channel/isis/delay/normalize/offset` — uint32 range 1..16777215
- `/native/interface/Port-channel-subinterface/Port-channel/isis/fast-reroute/candidate/fast-reroute-candidate-list/levels` — enumeration {level-1, level-2} -> enumeration {level-1, level-2}
- `/native/interface/Port-channel-subinterface/Port-channel/isis/fast-reroute/exclude/fast-reroute-exclude-list/levels` — enumeration {level-1, level-2} -> enumeration {level-1, level-2}
- `/native/interface/Port-channel-subinterface/Port-channel/isis/fast-reroute/protection/fast-reroute-protection-list/levels` — enumeration {level-1, level-2} -> enumeration {level-1, level-2}
- `/native/interface/Port-channel-subinterface/Port-channel/isis/fast-reroute/remote-lfa/protection/fast-reroute-remote-lfa-list/levels` — enumeration {level-1, level-2}
- `/native/interface/Port-channel-subinterface/Port-channel/isis/fast-reroute/ti-lfa/protection/fast-reroute-tilfa-list/levels` — enumeration {level-1, level-2} -> enumeration {level-1, level-2}
- `/native/interface/Port-channel-subinterface/Port-channel/isis/fast-reroute/ti-lfa/protection/fast-reroute-tilfa-list/maximum-metric` — uint32 range 1..4294967295
- `/native/interface/Port-channel-subinterface/Port-channel/isis/fast-reroute/ti-lfa/protection/fast-reroute-tilfa-list/ti-lfa-maximum-metric` — uint32 range 1..4294967295
- `/native/interface/Port-channel-subinterface/Port-channel/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/levels` — enumeration {level-1, level-2} -> enumeration {level-1, level-2}
- `/native/interface/Port-channel-subinterface/Port-channel/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/downstream` — uint16 range 1..255
- `/native/interface/Port-channel-subinterface/Port-channel/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/linecard-disjoint` — uint16 range 1..255
- `/native/interface/Port-channel-subinterface/Port-channel/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/lowest-backup-path-metric` — uint16 range 1..255
- `/native/interface/Port-channel-subinterface/Port-channel/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/node-protecting` — uint16 range 1..255
- `/native/interface/Port-channel-subinterface/Port-channel/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/primary-path` — uint16 range 1..255
- `/native/interface/Port-channel-subinterface/Port-channel/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/secondary-path` — uint16 range 1..255
- `/native/interface/Port-channel-subinterface/Port-channel/isis/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/srlg-disjoint` — uint16 range 1..255
- `/native/interface/Port-channel-subinterface/Port-channel/isis/ipv6/fast-reroute/candidate/fast-reroute-candidate-list/levels` — enumeration {level-1, level-2} -> enumeration {level-1, level-2}
- `/native/interface/Port-channel-subinterface/Port-channel/isis/ipv6/fast-reroute/exclude/fast-reroute-exclude-list/levels` — enumeration {level-1, level-2} -> enumeration {level-1, level-2}
- `/native/interface/Port-channel-subinterface/Port-channel/isis/ipv6/fast-reroute/protection/fast-reroute-protection-list/levels` — enumeration {level-1, level-2} -> enumeration {level-1, level-2}
- `/native/interface/Port-channel-subinterface/Port-channel/isis/ipv6/fast-reroute/ti-lfa/protection/fast-reroute-tilfa-list/levels` — enumeration {level-1, level-2} -> enumeration {level-1, level-2}
- `/native/interface/Port-channel-subinterface/Port-channel/isis/ipv6/fast-reroute/ti-lfa/protection/fast-reroute-tilfa-list/maximum-metric` — uint32 range 1..4294967295
- `/native/interface/Port-channel-subinterface/Port-channel/isis/ipv6/fast-reroute/ti-lfa/protection/fast-reroute-tilfa-list/ti-lfa-maximum-metric` — uint32 range 1..4294967295
- `/native/interface/Port-channel-subinterface/Port-channel/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/levels` — enumeration {level-1, level-2} -> enumeration {level-1, level-2}
- `/native/interface/Port-channel-subinterface/Port-channel/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/downstream` — uint16 range 1..255
- `/native/interface/Port-channel-subinterface/Port-channel/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/linecard-disjoint` — uint16 range 1..255
- `/native/interface/Port-channel-subinterface/Port-channel/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/lowest-backup-path-metric` — uint16 range 1..255
- `/native/interface/Port-channel-subinterface/Port-channel/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/node-protecting` — uint16 range 1..255
- `/native/interface/Port-channel-subinterface/Port-channel/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/primary-path` — uint16 range 1..255
- `/native/interface/Port-channel-subinterface/Port-channel/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/secondary-path` — uint16 range 1..255
- `/native/interface/Port-channel-subinterface/Port-channel/isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/srlg-disjoint` — uint16 range 1..255
- `/native/interface/Port-channel-subinterface/Port-channel/isis/ipv6/tag` — uint32 range 1..4294967295
- `/native/interface/Port-channel-subinterface/Port-channel/isis/isis-lan/authentication-lan/authentication/key-chain/levels` — enumeration {level-1, level-2}
- `/native/interface/Port-channel-subinterface/Port-channel/isis/isis-lan/authentication-lan/authentication/mode/options` — enumeration {md5, text}
- `/native/interface/Port-channel-subinterface/Port-channel/isis/isis-lan/hello-interval-lan/hello-interval/levels` — enumeration {level-1, level-2}
- `/native/interface/Port-channel-subinterface/Port-channel/isis/isis-lan/hello-multiplier-lan/hello-multiplier/levels` — enumeration {level-1, level-2}
- `/native/interface/Port-channel-subinterface/Port-channel/isis/isis-lan/hello-multiplier-lan/hello-multiplier/value` — uint16 range 3..1000
- `/native/interface/Port-channel-subinterface/Port-channel/isis/priority/priority-list/levels` — enumeration {level-1, level-2}
- `/native/interface/Port-channel-subinterface/Port-channel/isis/priority/priority-list/value` — uint8 range 0..127
- `/native/interface/Port-channel-subinterface/Port-channel/isis/remote-psnp-delay/number` — uint32 range 1..10000
- `/native/interface/Port-channel-subinterface/Port-channel/l2protocol-tunnel/drop-threshold/cdp/pps_num` — uint16 range 1..4096
- `/native/interface/Port-channel-subinterface/Port-channel/l2protocol-tunnel/drop-threshold/lldp/pps_num` — uint16 range 1..4096
- `/native/interface/Port-channel-subinterface/Port-channel/l2protocol-tunnel/drop-threshold/point-to-point/lacp/pps_num` — uint16 range 1..4096
- `/native/interface/Port-channel-subinterface/Port-channel/l2protocol-tunnel/drop-threshold/point-to-point/pagp/pps_num` — uint16 range 1..4096
- `/native/interface/Port-channel-subinterface/Port-channel/l2protocol-tunnel/drop-threshold/point-to-point/udld/pps_num` — uint16 range 1..4096
- `/native/interface/Port-channel-subinterface/Port-channel/l2protocol-tunnel/drop-threshold/stp/pps_num` — uint16 range 1..4096
- `/native/interface/Port-channel-subinterface/Port-channel/l2protocol-tunnel/drop-threshold/vtp/pps_num` — uint16 range 1..4096
- `/native/interface/Port-channel-subinterface/Port-channel/l2protocol-tunnel/shutdown-threshold/cdp/pps_num` — uint16 range 1..4096
- `/native/interface/Port-channel-subinterface/Port-channel/l2protocol-tunnel/shutdown-threshold/lldp/pps_num` — uint16 range 1..4096
- `/native/interface/Port-channel-subinterface/Port-channel/l2protocol-tunnel/shutdown-threshold/point-to-point/lacp/pps_num` — uint16 range 1..4096
- `/native/interface/Port-channel-subinterface/Port-channel/l2protocol-tunnel/shutdown-threshold/point-to-point/pagp/pps_num` — uint16 range 1..4096
- `/native/interface/Port-channel-subinterface/Port-channel/l2protocol-tunnel/shutdown-threshold/point-to-point/udld/pps_num` — uint16 range 1..4096
- `/native/interface/Port-channel-subinterface/Port-channel/l2protocol-tunnel/shutdown-threshold/stp/pps_num` — uint16 range 1..4096
- `/native/interface/Port-channel-subinterface/Port-channel/l2protocol-tunnel/shutdown-threshold/vtp/pps_num` — uint16 range 1..4096
- `/native/interface/Port-channel-subinterface/Port-channel/loopback/phy/external` — enumeration {deep, shallow}
- `/native/interface/Port-channel-subinterface/Port-channel/loopback/phy/internal` — enumeration {deep, shallow}
- `/native/interface/Port-channel-subinterface/Port-channel/loopback/xpt` — enumeration {External, Internal}
- `/native/interface/Port-channel-subinterface/Port-channel/mac/access-group/direction` — enumeration {in, out}
- `/native/interface/Port-channel-subinterface/Port-channel/mpls/label/protocol` — enumeration {both, ldp, tdp}
- `/native/interface/Port-channel-subinterface/Port-channel/mpls/ldp/igp/sync/delay` — uint8 range 5..60
- `/native/interface/Port-channel-subinterface/Port-channel/mpls/traffic-eng/administrative-weight` — uint32 range 0..4294967295
- `/native/interface/Port-channel-subinterface/Port-channel/mpls/traffic-eng/backup-path/Tunnel/name` — uint32 range 0..2147483647
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/cost-config/dynamic/default` — uint32 range 0..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/cost-config/dynamic/hysteresis/percent` — uint8 range 1..100
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/cost-config/dynamic/hysteresis/threshold` — uint32 range 0..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/cost-config/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/cost-config/dynamic/weight/latency/value` — uint8 range 0..100
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/cost-config/dynamic/weight/resources/value` — uint8 range 0..100
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/cost-config/dynamic/weight/throughput/value` — uint8 range 0..100
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/cost-config/value` — uint32 range 1..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/cost/dynamic/default` — uint32 range 0..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/cost/dynamic/hysteresis/percent` — uint8 range 1..100
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/cost/dynamic/hysteresis/threshold` — uint32 range 0..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/cost/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/cost/dynamic/weight/latency/value` — uint8 range 0..100
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/cost/dynamic/weight/resources/value` — uint8 range 0..100
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/cost/dynamic/weight/throughput/value` — uint8 range 0..100
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/cost/value` — uint32 range 1..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/database-filter/all` — enumeration {out}
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/dead-interval` — uint16 range 1..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/hello-interval` — uint32 range 1..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/manet/peering/link-metrics-config/link-metrics-value` — uint32 range 0..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/multi-area-config/multi-area-id-cost/cost` — uint32 range 1..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/multi-area/cost` — uint32 range 1..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/priority` — uint8 range 0..255
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/cost-config/dynamic/default` — uint32 range 0..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/cost-config/dynamic/hysteresis/percent` — uint8 range 1..100
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/cost-config/dynamic/hysteresis/threshold` — uint32 range 0..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/cost-config/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/cost-config/dynamic/weight/latency/value` — uint8 range 0..100
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/cost-config/dynamic/weight/resources/value` — uint8 range 0..100
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/cost-config/dynamic/weight/throughput/value` — uint8 range 0..100
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/cost-config/value` — uint32 range 1..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/cost/dynamic/default` — uint32 range 0..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/cost/dynamic/hysteresis/percent` — uint8 range 1..100
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/cost/dynamic/hysteresis/threshold` — uint32 range 0..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/cost/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/cost/dynamic/weight/latency/value` — uint8 range 0..100
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/cost/dynamic/weight/resources/value` — uint8 range 0..100
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/cost/dynamic/weight/throughput/value` — uint8 range 0..100
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/cost/value` — uint32 range 1..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/database-filter/all` — enumeration {out}
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/dead-interval` — uint16 range 1..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/hello-interval` — uint32 range 1..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/ipv4/cost-config/dynamic/default` — uint32 range 0..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/ipv4/cost-config/dynamic/hysteresis/percent` — uint8 range 1..100
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/ipv4/cost-config/dynamic/hysteresis/threshold` — uint32 range 0..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/ipv4/cost-config/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/ipv4/cost-config/dynamic/weight/latency/value` — uint8 range 0..100
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/ipv4/cost-config/dynamic/weight/resources/value` — uint8 range 0..100
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/ipv4/cost-config/dynamic/weight/throughput/value` — uint8 range 0..100
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/ipv4/cost-config/value` — uint32 range 1..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/ipv4/cost/dynamic/default` — uint32 range 0..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/ipv4/cost/dynamic/hysteresis/percent` — uint8 range 1..100
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/ipv4/cost/dynamic/hysteresis/threshold` — uint32 range 0..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/ipv4/cost/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/ipv4/cost/dynamic/weight/latency/value` — uint8 range 0..100
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/ipv4/cost/dynamic/weight/resources/value` — uint8 range 0..100
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/ipv4/cost/dynamic/weight/throughput/value` — uint8 range 0..100
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/ipv4/cost/value` — uint32 range 1..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/ipv4/database-filter/all` — enumeration {out}
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/ipv4/dead-interval` — uint16 range 1..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/ipv4/hello-interval` — uint32 range 1..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/ipv4/manet/peering/link-metrics-config/link-metrics-value` — uint32 range 0..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/ipv4/multi-area-config/multi-area-id-cost/cost` — uint32 range 1..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/ipv4/multi-area/cost` — uint32 range 1..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/ipv4/packet-size` — uint32 range 576..10000
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/ipv4/priority` — uint8 range 0..255
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/ipv4/retransmit-interval` — uint32 range 1..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/ipv4/transmit-delay` — uint32 range 1..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/ipv6/cost-config/dynamic/default` — uint32 range 0..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/ipv6/cost-config/dynamic/hysteresis/percent` — uint8 range 1..100
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/ipv6/cost-config/dynamic/hysteresis/threshold` — uint32 range 0..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/ipv6/cost-config/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/ipv6/cost-config/dynamic/weight/latency/value` — uint8 range 0..100
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/ipv6/cost-config/dynamic/weight/resources/value` — uint8 range 0..100
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/ipv6/cost-config/dynamic/weight/throughput/value` — uint8 range 0..100
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/ipv6/cost-config/value` — uint32 range 1..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/ipv6/cost/dynamic/default` — uint32 range 0..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/ipv6/cost/dynamic/hysteresis/percent` — uint8 range 1..100
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/ipv6/cost/dynamic/hysteresis/threshold` — uint32 range 0..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/ipv6/cost/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/ipv6/cost/dynamic/weight/latency/value` — uint8 range 0..100
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/ipv6/cost/dynamic/weight/resources/value` — uint8 range 0..100
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/ipv6/cost/dynamic/weight/throughput/value` — uint8 range 0..100
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/ipv6/cost/value` — uint32 range 1..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/ipv6/database-filter/all` — enumeration {out}
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/ipv6/dead-interval` — uint16 range 1..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/ipv6/hello-interval` — uint32 range 1..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/ipv6/manet/peering/link-metrics-config/link-metrics-value` — uint32 range 0..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/ipv6/multi-area-config/multi-area-id-cost/cost` — uint32 range 1..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/ipv6/multi-area/cost` — uint32 range 1..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/ipv6/packet-size` — uint32 range 576..10000
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/ipv6/priority` — uint8 range 0..255
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/ipv6/retransmit-interval` — uint32 range 1..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/ipv6/transmit-delay` — uint32 range 1..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/manet/peering/link-metrics-config/link-metrics-value` — uint32 range 0..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/multi-area-config/multi-area-id-cost/cost` — uint32 range 1..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/multi-area/cost` — uint32 range 1..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/packet-size` — uint32 range 576..10000
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/priority` — uint8 range 0..255
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/retransmit-interval` — uint32 range 1..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/process-id/transmit-delay` — uint32 range 1..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/retransmit-interval` — uint32 range 1..65535
- `/native/interface/Port-channel-subinterface/Port-channel/ospfv3/transmit-delay` — uint32 range 1..65535
- `/native/interface/Port-channel-subinterface/Port-channel/plim/qos/input/map/cos/cos-list/cos-value1` — ios-types:cos-type range 0..7 -> uint8 range 0..7
- `/native/interface/Port-channel-subinterface/Port-channel/plim/qos/input/map/cos/cos-list/cos-value2` — ios-types:cos-type range 0..7 -> uint8 range 0..7
- `/native/interface/Port-channel-subinterface/Port-channel/plim/qos/input/map/cos/cos-list/cos-value3` — ios-types:cos-type range 0..7 -> uint8 range 0..7
- `/native/interface/Port-channel-subinterface/Port-channel/plim/qos/input/map/cos/cos-list/cos-value4` — ios-types:cos-type range 0..7 -> uint8 range 0..7
- `/native/interface/Port-channel-subinterface/Port-channel/plim/qos/input/map/cos/cos-list/cos-value5` — ios-types:cos-type range 0..7 -> uint8 range 0..7
- `/native/interface/Port-channel-subinterface/Port-channel/plim/qos/input/map/cos/cos-list/cos-value6` — ios-types:cos-type range 0..7 -> uint8 range 0..7
- `/native/interface/Port-channel-subinterface/Port-channel/plim/qos/input/map/cos/cos-list/cos-value7` — ios-types:cos-type range 0..7 -> uint8 range 0..7
- `/native/interface/Port-channel-subinterface/Port-channel/plim/qos/input/map/cos/cos-list/cos-value8` — ios-types:cos-type range 0..7 -> uint8 range 0..7
- `/native/interface/Port-channel-subinterface/Port-channel/plim/qos/input/map/cos/cos-list/queue` — enumeration {0, low-priority, strict-priority}
- `/native/interface/Port-channel-subinterface/Port-channel/plim/qos/input/map/cos/cos-range/end-range-val` — ios-types:cos-type range 0..7 -> uint8 range 0..7
- `/native/interface/Port-channel-subinterface/Port-channel/plim/qos/input/map/cos/cos-range/queue` — enumeration {0, low-priority, strict-priority}
- `/native/interface/Port-channel-subinterface/Port-channel/plim/qos/input/map/cos/cos-range/range-val` — enumeration {-}
- `/native/interface/Port-channel-subinterface/Port-channel/plim/qos/input/map/cos/cos-range/start-range-val` — ios-types:cos-type range 0..7 -> uint8 range 0..7
- `/native/interface/Port-channel-subinterface/Port-channel/plim/qos/input/map/ip/all/queue` — enumeration {0, low-priority, strict-priority}
- `/native/interface/Port-channel-subinterface/Port-channel/plim/qos/input/map/ip/dscp/queue` — enumeration {low-latency, strict-priority, 0}
- `/native/interface/Port-channel-subinterface/Port-channel/plim/qos/input/map/ip/precedence/precedence-value1` — uint8 range 0..7
- `/native/interface/Port-channel-subinterface/Port-channel/plim/qos/input/map/ip/precedence/precedence-value2` — uint8 range 0..7
- `/native/interface/Port-channel-subinterface/Port-channel/plim/qos/input/map/ip/precedence/precedence-value3` — uint8 range 0..7
- `/native/interface/Port-channel-subinterface/Port-channel/plim/qos/input/map/ip/precedence/precedence-value4` — uint8 range 0..7
- `/native/interface/Port-channel-subinterface/Port-channel/plim/qos/input/map/ip/precedence/precedence-value5` — uint8 range 0..7
- `/native/interface/Port-channel-subinterface/Port-channel/plim/qos/input/map/ip/precedence/precedence-value6` — uint8 range 0..7
- `/native/interface/Port-channel-subinterface/Port-channel/plim/qos/input/map/ip/precedence/precedence-value7` — uint8 range 0..7
- `/native/interface/Port-channel-subinterface/Port-channel/plim/qos/input/map/ip/precedence/precedence-value8` — uint8 range 0..7
- `/native/interface/Port-channel-subinterface/Port-channel/plim/qos/input/map/ip/precedence/queue` — enumeration {0, low-priority, strict-priority}
- `/native/interface/Port-channel-subinterface/Port-channel/plim/qos/input/map/ipv4v6/qos-value/queue` — enumeration {low-latency, strict-priority, 0}
- `/native/interface/Port-channel-subinterface/Port-channel/plim/qos/input/map/ipv6/all/queue` — enumeration {0, low-priority, strict-priority}
- `/native/interface/Port-channel-subinterface/Port-channel/plim/qos/input/map/mpls/all/queue` — enumeration {0, low-priority, strict-priority}
- `/native/interface/Port-channel-subinterface/Port-channel/plim/qos/input/map/mpls/exp/exp` — ios-types:exp-type range 0..7 -> uint8 range 0..7
- `/native/interface/Port-channel-subinterface/Port-channel/plim/qos/input/map/mpls/exp/queue` — enumeration {0, low-priority, strict-priority}
- `/native/interface/Port-channel-subinterface/Port-channel/plim/qos/input/policer/bandwidth/bandwidth-value` — uint32 range 150000..100000000
- `/native/interface/Port-channel-subinterface/Port-channel/plim/qos/input/queue_new/strict-priority/pause/threshold` — uint8 range 0..99
- `/native/interface/Port-channel-subinterface/Port-channel/plim/qos/input/queue_new/zero/pause/threshold` — uint8 range 0..99
- `/native/interface/Port-channel-subinterface/Port-channel/plim/qos/input/weight` — uint16 range 40..10000
- `/native/interface/Port-channel-subinterface/Port-channel/port-settings/auto-negotiation` — enumeration {enable, disable}
- `/native/interface/Port-channel-subinterface/Port-channel/port-settings/duplex` — enumeration {auto, full, half}
- `/native/interface/Port-channel-subinterface/Port-channel/port-settings/speed/speed-value` — enumeration {auto, auto-10-high-ipg, auto-100-high-ipg, auto-1000-high-ipg, 10, 100, 1000, 2500, 5000, 10000, 25000, 40000, 50000, 100000, 10-high-ipg, 100-high-ipg, 1000-high-ipg}
- `/native/interface/Port-channel-subinterface/Port-channel/srr-queue/bandwidth/share/weight1` — uint8 range 1..255
- `/native/interface/Port-channel-subinterface/Port-channel/srr-queue/bandwidth/share/weight2` — uint8 range 1..255
- `/native/interface/Port-channel-subinterface/Port-channel/srr-queue/bandwidth/share/weight3` — uint8 range 1..255
- `/native/interface/Port-channel-subinterface/Port-channel/srr-queue/bandwidth/share/weight4` — uint8 range 1..255
- `/native/interface/Port-channel-subinterface/Port-channel/switchport-config/switchport/mode/dynamic` — enumeration {auto, desirable}
- `/native/interface/Port-channel-subinterface/Port-channel/switchport-config/switchport/mode/private-vlan/trunk/trunk-config` — enumeration {promiscuous, secondary}
- `/native/interface/Port-channel-subinterface/Port-channel/switchport-config/switchport/port-security-config/port-security/aging/time` — uint16 range 1..1440
- `/native/interface/Port-channel-subinterface/Port-channel/switchport-config/switchport/port-security-config/port-security/aging/type` — enumeration {absolute, inactivity}
- `/native/interface/Port-channel-subinterface/Port-channel/switchport-config/switchport/port-security-config/port-security/maxcount/max-addresses` — uint16 range 1..4097
- `/native/interface/Port-channel-subinterface/Port-channel/switchport-config/switchport/port-security-config/port-security/maximum-address-config/maximum/maximum` — uint16 range 1..4096
- `/native/interface/Port-channel-subinterface/Port-channel/switchport-config/switchport/priority/extend/cos` — uint8 range 0..7
- `/native/interface/Port-channel-subinterface/Port-channel/switchport-config/switchport/private-vlan/association/host/primary-range` — uint16 range 2..1001 | 1006..4094
- `/native/interface/Port-channel-subinterface/Port-channel/switchport-config/switchport/private-vlan/association/host/secondary-range` — uint16 range 2..1001 | 1006..4094
- `/native/interface/Port-channel-subinterface/Port-channel/switchport-config/switchport/private-vlan/association/mapping/primary-range` — uint16 range 2..1001 | 1006..4094
- `/native/interface/Port-channel-subinterface/Port-channel/switchport-config/switchport/private-vlan/host-association/primary-range` — uint16 range 2..1001 | 1006..4094
- `/native/interface/Port-channel-subinterface/Port-channel/switchport-config/switchport/private-vlan/host-association/secondary-range` — uint16 range 2..1001 | 1006..4094
- `/native/interface/Port-channel-subinterface/Port-channel/switchport-config/switchport/private-vlan/mapping/primary-range` — uint16 range 2..1001 | 1006..4094
- `/native/interface/Port-channel-subinterface/Port-channel/switchport-config/switchport/private-vlan/trunk/native/vlan/vlans` — uint16 range 1..4094
- `/native/interface/Port-channel-subinterface/Port-channel/switchport-config/switchport/trunk/encapsulation` — enumeration {dot1q, isl, negotiate}
- `/native/interface/Port-channel-subinterface/Port-channel/switchport-config/switchport/trunk/native/vlan/vlan-id` — uint16 range 1..4094
- `/native/interface/Port-channel-subinterface/Port-channel/uplink-extension/interface/CEM-ACR` — uint8 range 0..255
- `/native/interface/Port-channel-subinterface/Port-channel/uplink-extension/interface/Loopback` — uint32 range 0..2147483647
- `/native/interface/Port-channel-subinterface/Port-channel/uplink-extension/interface/MFR` — uint32 range 0..2147483647

No subtree is deferred: the DEFERRED_SUBTREES tuple
(ospfv3/isis/ip/ipv6, carried unchanged) is matched against
transp segment [4], which for every Port-channel-subinterface
class is the nested list name `Port-channel`, so no GO class is
deferred here. The 55 NO-GO classes are excluded at plan time in
the generator (NO_GO set). Scoped library UNMODIFIED (B1 stands).

## 2. The companion-state extension (the methodology change, stated exactly)

Every state this tranche builds — IV instances, SR/TE
before/after states, holdout instances — is the established
chain-only state PLUS one companion member: under `interface`,
alongside the `Port-channel-subinterface` container, the member
`"Port-channel": [{"name": <parent>}]` where <parent> is the
integer prefix of the subinterface name ("1.1" → 1, "2.1" → 2,
"3.1" → 3, "9.9" → 9). This is exactly the shape the v235
must_companion_test.json validated. Rules of the extension:

- The companion entry is FIXED context, never an edit target:
  SR/TE edits name only the subinterface target leaf; the
  companion leaf (/native/interface/Port-channel/Port-channel/
  name) appears in SR preserved_paths via the standard _leaf_map
  accounting, unchanged in before and after.
- Verdicts remain yangson-only against the scoped library,
  unmodified; intended labels yangson disagrees with are DROPPED,
  never relabeled. Independent verifiers re-validate the on-disk
  instance files (companion included) exactly as before.
- The extension applies ONLY to Port-channel-subinterface in
  this tranche. L2LISP-subinterface and MFR-subinterface carry
  the same key-must mechanism but stay blocked: their companion
  parents (L2LISP, MFR) are themselves reserved holdout lists,
  so companion entries would write reserved-list entries into
  train states — the holdout-only rule forbids that without
  Avinash's word (not sought here; the ground is also far
  smaller). PCS_PARENT_MUST therefore remains in force for
  those two types only.

## 3. Reservations (holdout first)

The nested Port-channel list key is the interface name, a string
with pattern `[1-9][0-9]*\.[1-9][0-9]*` (§1). Train contexts:
Port-channel names **"1.1", "2.1", "3.1"** (VARIANT_CTXS rotation;
pid/ip dummy fields carried for non-name list keys). Holdout
context: name **"9.9"** ONLY — never in any train record
(asserted in-generator by the `"name": "9.9"` marker check; the
quoted form, so no train name is a substring match), with holdout
IP 10.99.80.1 (new for v280) and the disjoint holdout value pools
of the _values_for derivation. Holdout is generated BEFORE the
train parts; zero prompt overlap with any prior file is gated
in-generator and independently verified. Reserved holdout pools
stay holdout-only and are NOT used here — reservations are fresh
names/values only. Note: every prompt carries the
Port-channel-subinterface container and the full
Port-channel-subinterface path, so no prompt can collide with a
v93–v279 record (gated by the dedupe check against every earlier
file, as always).

## 4. Generation (the v278 method + §2 extension)

- IV over all 285 in-scope classes (train: per class the
  _iv_cases_train rotation over 2 contexts; holdout: holdout
  pools, 1 bad + 1 valid).
- SR/TE over the 187 eligible classes only.
- Verdicts ONLY from yangson against the scoped library;
  SR/TE additionally apply-checked (v4 transparent applier —
  it walks the edited path only, so the companion member is
  preserved untouched).

Batch order:

0. This plan (commit before generating).
1. **Holdout-v280** — IV from the 285 in-scope classes + SR/TE
   from the 187 eligible classes, split `held_out_v280`, zero
   prompt overlap against every v1–v279 file, gated in-generator.
2. **IV Port-channel-subinterface** — part `iv_pcsub`.
3. **SR/TE Port-channel-subinterface** — part `srte_pcsub`.
4. Independent verification of every batch (fresh
   verify_v280_* checkers), then finalize: additions files,
   manifest addendum, BUILD_V280_LOG.md, coverage refresh,
   push. RS profiles deferred to v281.

Split quota: interface IV/SR/TE tranches use the whole-group
quota of the v93 lineage (quota 26, as in v272–v278); carried
unchanged.

Corpus v1–v279 files are FROZEN. All v280 work lands as new
files: `gen_corpus_v280.py`, `corpus/parts_v280/`,
`corpus/instances_v280/`, `corpus/holdout_v280.jsonl`,
`corpus/train_v280_additions.jsonl`,
`corpus/dev_v280_additions.jsonl`, `corpus/BUILD_V280_LOG.md`,
`corpus/manifest_v280_addendum.json`, `verify_v280_iv.py`,
`verify_v280_srte.py`, `verify_v280_holdout.py`,
`verify_v280_common.py`. This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots.

Generator: `gen_corpus_v280.py` (adapted from
`gen_corpus_v278.py`; disclosed adaptations: scope
ATM-ACRsubinterface/ATM-ACR → Port-channel-subinterface/
Port-channel throughout, version v278 → v280 throughout,
previous version v277 → v279, part names iv_atmacrsub/
srte_atmacrsub → iv_pcsub/srte_pcsub, NO_GO set replaced
wholesale with the 55 Port-channel-subinterface NO-GO paths of
the §1 companion probe, context names "1.1/1/1/1"/"2.1/1/1/1"/
"3.1/1/1/1"/"9.9/9/9/9" → "1.1"/"2.1"/"3.1"/"9.9" (the nested
Port-channel list key pattern `[1-9][0-9]*\.[1-9][0-9]*`, §3),
holdout IP 10.99.78.1 → 10.99.80.1, tranche 275 → 277, RS
deferral v279 → v281, class-count assertions 24/12 → 285/187,
finalize base-file set extended through v279, coverage dir
v278cov → v280cov, the finalize blocker text updated for the
companion-state extension (PCS_PARENT_MUST resolved for
Port-channel-subinterface by this tranche's §2 construction;
L2LISP-subinterface / MFR-subinterface remain blocked), AND the
one functional change: build_state injects the §2 companion
parent entry into every state). The adapted generator is diffed
against gen_corpus_v278.py (normalizing the renamed tokens)
before any generation; the only differences beyond the intended
version/scope changes are the NO_GO set, the assertions and the
companion injection in build_state.
Verifiers: `verify_v280_common.py`, `verify_v280_holdout.py`,
`verify_v280_iv.py`, `verify_v280_srte.py` (adapted from the
v278 verifiers, same token changes; part names updated;
holdout/train markers updated to the string names of §3; the
verifiers need NO companion-specific change — they re-validate
the on-disk instance files, companion included, with yangson).

## 5. Blockers

- **B1 (library)**: BGP/RIP absent from the scoped yangson
  library → PM-only; the same absence holds for the classes
  documented in earlier plans and the 55 NO-GO classes of the
  §1 probe. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST** (v235): RESOLVED for
  Port-channel-subinterface by the §2 companion-state extension
  (285 of 340 classes arbitrated GO). Remains in force for
  L2LISP-subinterface and MFR-subinterface, whose companion
  parents are reserved holdout lists (§2).
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 6. After v280

With v280 the Port-channel-subinterface tree has IV/SR/TE depth
over its 285 GO classes — the twenty-ninth interface type with
depth and the first built under the companion-state extension.
RS profiles over the GO range classes follow in v281. What
remains after that: cross-family compositions, or the
L2LISP-subinterface / MFR-subinterface ground (blocked per §2,
Avinash's word required). This tranche launches NO training;
v280 records land in later snapshots.
