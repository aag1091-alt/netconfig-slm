# Corpus v355 plan — LANE B staging (RS, Vlan interface-native v216 ground residue + ospfv3-under-Vlan v218 ground residue, TWO supplies combined, FULL-SUPPLY pass under the CURRENT selection rule)

Status: written 2026-12-16 BEFORE any v355 generation, lane B
parallel-lane STAGING mode: all outputs land in the staging dir
`hidden_files/continuous-gen/staging/lane-b/v355/`; nothing is
written to `yang-learn/corpus/` and no git commit/push is made —
the coordinator copies the staged files in, re-runs the overlap
checker against the full on-disk corpus, and commits in version
order. Method: pyang facts only; yangson 1.7.9 verdicts only vs
the scoped library UNMODIFIED (RS records carry
`validation: {tool: none}` per the v23–v349 RS precedent — no
yangson arbitration applies to profile rules; base ranges are
pyang facts); fresh reserved holdout generated FIRST with zero
prompt overlap vs every earlier split/holdout/benchmark and vs
the v355 RS records, gated in-generator AND by an independent
fresh checker on the staged files; independent verification
per batch, 0 errors required; drops reported honestly, never
relabeled/padded. $0 spend. NO training, NO Hugging Face
publishing, NO dashboard/coverage refresh in this tranche.

WHY THESE SUPPLIES (machine-checked 2026-12-16, one supply per
probe process: derive_v355a.py + derive_a_out.txt +
selected_v355_native.json and derive_v355b.py + derive_b_out.txt
+ selected_v355_ospfv3.json in hidden_files/v355probe/; each
derivation takes its ground's canonical classes() table from
the recorded probe run — v216probe/probe_v216_result.json for the
v216 ground (cross-checked against a fresh gen_corpus_v216.classes()
run, table216_out.txt in v355probe/, which matched the probe set
and order exactly), v218probe/derive_out.txt (document-exact) for
the v218 ground — and re-verifies every remaining class against
the pyang wide-facts cache and the ground records; this is the
wide-facts-cache fallback of the v345/v347 derivations,
disclosed here as such):

Supply 1 — Vlan interface-native (ground v216):
the v216 classes() table holds exactly 94 classes — 71 range /
23 enumeration — matching the v216 plan §1 derivation. The era
RS pass (v217) covered 24 distinct range paths (parsed
machine-checked from the gen_corpus_v217.py P_* path constants;
all 24 present in the v216 table). Under the CURRENT selection
rule — single (non-union) ranges with width at least 6, not
previously RS-covered, with key-target and choice-case range
classes COUNTING as eligible (the v46/v48 precedent and the
v337–v353 derivations) — 40 of the remaining 47 range classes
are eligible and 7 are excluded: the cos-value3–cos-value8
leaves, whose type text carries two range clauses
(`ios-types:cos-type range 0..7 -> uint8 range 0..7`), so they
are not single ranges, and the lisp mobility dynamic-eid
nbr-proxy-reply requests leaf (uint8 range 0..5, width 5 < 6).
Each of the 40 was re-verified present in the cached wide
facts with type identical to the classes() table and
must/when-free, and present in the v216 train/dev/holdout
records (40/40). 40 rules x 15 questions = 600 RS records.
After this tranche the eligible RS supply of the v216 native
ground is EXHAUSTED under the current rule (24 v217 + 40 here
= 64 of 71 range classes RS-covered; the 7 excluded classes
stay rule-excluded and the 23 enumeration classes keep their
v216 IV depth only). Note: the `backup/interface/MFR` and
`uplink-extension/interface/MFR` leaves below are integer
leaves under Vlan, NOT the reserved MFR-subinterface list
type (`/native/interface/MFR/...`), which is never touched.

Supply 2 — ospfv3-under-Vlan (ground v218): the
v218 classes() table holds exactly 103 classes — 99 range / 4
enumeration — matching the v218 plan §1 derivation. The era RS
pass (v219) covered 24 distinct range paths (parsed
machine-checked from the gen_corpus_v219.py P_* path constants;
all 24 present in the v218 table). Under the CURRENT rule ALL
75 remaining range classes are eligible and 0 are excluded
(every remaining range class is a single range of width
>= 6). Each of the 75 was re-verified present in the cached
wide facts with type identical to the classes() table and
must/when-free, and present in the v218 train/dev/holdout
records (75/75). 75 rules x 15 questions = 1,125 RS records.
After this tranche the eligible RS supply of the v218 ground
is EXHAUSTED under the current rule (24 v219 + 75 here = 99 of
99 range classes RS-covered; the 4 enumeration classes keep
their v218 IV/SR/TE depth only).

Combined: 115 rules x 15 questions = 1,725 RS records, under
the ~2,000-record single-tranche bound, so the pass is NOT
split. The two supplies are combined in this one tranche
as directed for lane B v355 (the two remaining Vlan supplies
taken together in a single staging tranche).

Baseline (verified 2026-12-16): corpus v353 complete; train
229,484 / dev 14,845 / holdouts 48,257; coverage 75,194 raw /
39,780 normalized (97.6%). This is a DEPTH tranche over leaves
already evidenced in v216/v218, so coverage is expected to
stay flat — the gain is RS depth, reported as such (the
coordinator confirms coverage at integration; no refresh is
run here).

## 1. Source paths (pyang facts, re-verified 2026-12-16)

### Supply 1 — 40 range classes from the v216 classes() table, in table order. All paths are under `/native/interface/Vlan` (interface-native subtrees).

- `/native/interface/Vlan/backup/interface/MFR` — uint32 range 0..2147483647
- `/native/interface/Vlan/energywise/level/range` — uint8 range 0..10
- `/native/interface/Vlan/energywise/level/recurrence/importance/range` — uint16 range 1..100
- `/native/interface/Vlan/glbp/range/forwarder/preempt/delay/minimum` — uint16 range 0..3600
- `/native/interface/Vlan/glbp/range/timers/msec/range/range` — uint16 range 50..60000
- `/native/interface/Vlan/glbp/range/timers/msec/range/range0` — uint8 range 1..180
- `/native/interface/Vlan/glbp/range/weighting/track/range/decrement` — uint8 range 1..255
- `/native/interface/Vlan/glbp/range/weighting/track/range/range` — uint16 range 1..1000
- `/native/interface/Vlan/l2protocol-tunnel/drop-threshold/cdp/pps_num` — uint16 range 1..4096
- `/native/interface/Vlan/l2protocol-tunnel/drop-threshold/lldp/pps_num` — uint16 range 1..4096
- `/native/interface/Vlan/l2protocol-tunnel/drop-threshold/point-to-point/lacp/pps_num` — uint16 range 1..4096
- `/native/interface/Vlan/l2protocol-tunnel/drop-threshold/point-to-point/pagp/pps_num` — uint16 range 1..4096
- `/native/interface/Vlan/l2protocol-tunnel/drop-threshold/point-to-point/udld/pps_num` — uint16 range 1..4096
- `/native/interface/Vlan/l2protocol-tunnel/drop-threshold/stp/pps_num` — uint16 range 1..4096
- `/native/interface/Vlan/l2protocol-tunnel/drop-threshold/vtp/pps_num` — uint16 range 1..4096
- `/native/interface/Vlan/l2protocol-tunnel/shutdown-threshold/cdp/pps_num` — uint16 range 1..4096
- `/native/interface/Vlan/l2protocol-tunnel/shutdown-threshold/lldp/pps_num` — uint16 range 1..4096
- `/native/interface/Vlan/l2protocol-tunnel/shutdown-threshold/point-to-point/lacp/pps_num` — uint16 range 1..4096
- `/native/interface/Vlan/l2protocol-tunnel/shutdown-threshold/point-to-point/pagp/pps_num` — uint16 range 1..4096
- `/native/interface/Vlan/l2protocol-tunnel/shutdown-threshold/point-to-point/udld/pps_num` — uint16 range 1..4096
- `/native/interface/Vlan/l2protocol-tunnel/shutdown-threshold/stp/pps_num` — uint16 range 1..4096
- `/native/interface/Vlan/l2protocol-tunnel/shutdown-threshold/vtp/pps_num` — uint16 range 1..4096
- `/native/interface/Vlan/lisp/mobility/liveness/ttl` — uint8 range 2..255
- `/native/interface/Vlan/lisp/silent-host/pre-auth/vlan` — uint16 range 1..4094
- `/native/interface/Vlan/mpls/ldp/igp/sync/delay` — uint8 range 5..60
- `/native/interface/Vlan/mpls/traffic-eng/administrative-weight` — uint32 range 0..4294967295
- `/native/interface/Vlan/mpls/traffic-eng/backup-path/Tunnel/name` — uint32 range 0..2147483647
- `/native/interface/Vlan/plim/qos/input/map/ip/precedence/precedence-value4` — uint8 range 0..7
- `/native/interface/Vlan/plim/qos/input/map/ip/precedence/precedence-value5` — uint8 range 0..7
- `/native/interface/Vlan/plim/qos/input/map/ip/precedence/precedence-value6` — uint8 range 0..7
- `/native/interface/Vlan/plim/qos/input/map/ip/precedence/precedence-value7` — uint8 range 0..7
- `/native/interface/Vlan/plim/qos/input/map/ip/precedence/precedence-value8` — uint8 range 0..7
- `/native/interface/Vlan/srr-queue/bandwidth/share/weight1` — uint8 range 1..255
- `/native/interface/Vlan/srr-queue/bandwidth/share/weight2` — uint8 range 1..255
- `/native/interface/Vlan/srr-queue/bandwidth/share/weight3` — uint8 range 1..255
- `/native/interface/Vlan/srr-queue/bandwidth/share/weight4` — uint8 range 1..255
- `/native/interface/Vlan/uplink-extension/interface/CEM-ACR` — uint8 range 0..255
- `/native/interface/Vlan/uplink-extension/interface/Loopback` — uint32 range 0..2147483647
- `/native/interface/Vlan/uplink-extension/interface/MFR` — uint32 range 0..2147483647
- `/native/interface/Vlan/xconnect/vcid` — uint32 range 1..4294967295

Excluded (7): `/native/interface/Vlan/lisp/mobility/dynamic-eid/nbr-proxy-reply/requests` — uint8 range 0..5; `/native/interface/Vlan/plim/qos/input/map/cos/cos-list/cos-value3` — ios-types:cos-type range 0..7 -> uint8 range 0..7; `/native/interface/Vlan/plim/qos/input/map/cos/cos-list/cos-value4` — ios-types:cos-type range 0..7 -> uint8 range 0..7; `/native/interface/Vlan/plim/qos/input/map/cos/cos-list/cos-value5` — ios-types:cos-type range 0..7 -> uint8 range 0..7; `/native/interface/Vlan/plim/qos/input/map/cos/cos-list/cos-value6` — ios-types:cos-type range 0..7 -> uint8 range 0..7; `/native/interface/Vlan/plim/qos/input/map/cos/cos-list/cos-value7` — ios-types:cos-type range 0..7 -> uint8 range 0..7; `/native/interface/Vlan/plim/qos/input/map/cos/cos-list/cos-value8` — ios-types:cos-type range 0..7 -> uint8 range 0..7.

### Supply 2 — 75 range classes from the v218 classes() table, in table order. All paths are under `/native/interface/Vlan/ospfv3`.

- `/native/interface/Vlan/ospfv3/cost-config/dynamic/hysteresis/threshold` — uint32 range 0..65535
- `/native/interface/Vlan/ospfv3/cost-config/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `/native/interface/Vlan/ospfv3/cost-config/dynamic/weight/latency/value` — uint8 range 0..100
- `/native/interface/Vlan/ospfv3/cost-config/dynamic/weight/resources/value` — uint8 range 0..100
- `/native/interface/Vlan/ospfv3/cost-config/dynamic/weight/throughput/value` — uint8 range 0..100
- `/native/interface/Vlan/ospfv3/cost/dynamic/default` — uint32 range 0..65535
- `/native/interface/Vlan/ospfv3/cost/dynamic/hysteresis/percent` — uint8 range 1..100
- `/native/interface/Vlan/ospfv3/cost/dynamic/hysteresis/threshold` — uint32 range 0..65535
- `/native/interface/Vlan/ospfv3/cost/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `/native/interface/Vlan/ospfv3/cost/dynamic/weight/latency/value` — uint8 range 0..100
- `/native/interface/Vlan/ospfv3/cost/dynamic/weight/resources/value` — uint8 range 0..100
- `/native/interface/Vlan/ospfv3/cost/dynamic/weight/throughput/value` — uint8 range 0..100
- `/native/interface/Vlan/ospfv3/manet/peering/link-metrics-config/link-metrics-value` — uint32 range 0..65535
- `/native/interface/Vlan/ospfv3/multi-area-config/multi-area-id-cost/cost` — uint32 range 1..65535
- `/native/interface/Vlan/ospfv3/multi-area/cost` — uint32 range 1..65535
- `/native/interface/Vlan/ospfv3/process-id/cost-config/dynamic/default` — uint32 range 0..65535
- `/native/interface/Vlan/ospfv3/process-id/cost-config/dynamic/hysteresis/percent` — uint8 range 1..100
- `/native/interface/Vlan/ospfv3/process-id/cost-config/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `/native/interface/Vlan/ospfv3/process-id/cost-config/dynamic/weight/latency/value` — uint8 range 0..100
- `/native/interface/Vlan/ospfv3/process-id/cost-config/dynamic/weight/resources/value` — uint8 range 0..100
- `/native/interface/Vlan/ospfv3/process-id/cost-config/dynamic/weight/throughput/value` — uint8 range 0..100
- `/native/interface/Vlan/ospfv3/process-id/cost/dynamic/default` — uint32 range 0..65535
- `/native/interface/Vlan/ospfv3/process-id/cost/dynamic/hysteresis/percent` — uint8 range 1..100
- `/native/interface/Vlan/ospfv3/process-id/cost/dynamic/hysteresis/threshold` — uint32 range 0..65535
- `/native/interface/Vlan/ospfv3/process-id/cost/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `/native/interface/Vlan/ospfv3/process-id/cost/dynamic/weight/resources/value` — uint8 range 0..100
- `/native/interface/Vlan/ospfv3/process-id/cost/dynamic/weight/throughput/value` — uint8 range 0..100
- `/native/interface/Vlan/ospfv3/process-id/cost/value` — uint32 range 1..65535
- `/native/interface/Vlan/ospfv3/process-id/hello-interval` — uint32 range 1..65535
- `/native/interface/Vlan/ospfv3/process-id/ipv4/cost-config/dynamic/default` — uint32 range 0..65535
- `/native/interface/Vlan/ospfv3/process-id/ipv4/cost-config/dynamic/hysteresis/percent` — uint8 range 1..100
- `/native/interface/Vlan/ospfv3/process-id/ipv4/cost-config/dynamic/hysteresis/threshold` — uint32 range 0..65535
- `/native/interface/Vlan/ospfv3/process-id/ipv4/cost-config/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `/native/interface/Vlan/ospfv3/process-id/ipv4/cost-config/dynamic/weight/latency/value` — uint8 range 0..100
- `/native/interface/Vlan/ospfv3/process-id/ipv4/cost-config/dynamic/weight/resources/value` — uint8 range 0..100
- `/native/interface/Vlan/ospfv3/process-id/ipv4/cost-config/dynamic/weight/throughput/value` — uint8 range 0..100
- `/native/interface/Vlan/ospfv3/process-id/ipv4/cost-config/value` — uint32 range 1..65535
- `/native/interface/Vlan/ospfv3/process-id/ipv4/cost/dynamic/default` — uint32 range 0..65535
- `/native/interface/Vlan/ospfv3/process-id/ipv4/cost/dynamic/hysteresis/percent` — uint8 range 1..100
- `/native/interface/Vlan/ospfv3/process-id/ipv4/cost/dynamic/hysteresis/threshold` — uint32 range 0..65535
- `/native/interface/Vlan/ospfv3/process-id/ipv4/cost/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `/native/interface/Vlan/ospfv3/process-id/ipv4/cost/dynamic/weight/latency/value` — uint8 range 0..100
- `/native/interface/Vlan/ospfv3/process-id/ipv4/cost/dynamic/weight/resources/value` — uint8 range 0..100
- `/native/interface/Vlan/ospfv3/process-id/ipv4/cost/dynamic/weight/throughput/value` — uint8 range 0..100
- `/native/interface/Vlan/ospfv3/process-id/ipv4/dead-interval` — uint16 range 1..65535
- `/native/interface/Vlan/ospfv3/process-id/ipv4/manet/peering/link-metrics-config/link-metrics-value` — uint32 range 0..65535
- `/native/interface/Vlan/ospfv3/process-id/ipv4/multi-area-config/multi-area-id-cost/cost` — uint32 range 1..65535
- `/native/interface/Vlan/ospfv3/process-id/ipv4/multi-area/cost` — uint32 range 1..65535
- `/native/interface/Vlan/ospfv3/process-id/ipv4/retransmit-interval` — uint32 range 1..65535
- `/native/interface/Vlan/ospfv3/process-id/ipv4/transmit-delay` — uint32 range 1..65535
- `/native/interface/Vlan/ospfv3/process-id/ipv6/cost-config/dynamic/hysteresis/percent` — uint8 range 1..100
- `/native/interface/Vlan/ospfv3/process-id/ipv6/cost-config/dynamic/hysteresis/threshold` — uint32 range 0..65535
- `/native/interface/Vlan/ospfv3/process-id/ipv6/cost-config/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `/native/interface/Vlan/ospfv3/process-id/ipv6/cost-config/dynamic/weight/latency/value` — uint8 range 0..100
- `/native/interface/Vlan/ospfv3/process-id/ipv6/cost-config/dynamic/weight/resources/value` — uint8 range 0..100
- `/native/interface/Vlan/ospfv3/process-id/ipv6/cost-config/dynamic/weight/throughput/value` — uint8 range 0..100
- `/native/interface/Vlan/ospfv3/process-id/ipv6/cost-config/value` — uint32 range 1..65535
- `/native/interface/Vlan/ospfv3/process-id/ipv6/cost/dynamic/default` — uint32 range 0..65535
- `/native/interface/Vlan/ospfv3/process-id/ipv6/cost/dynamic/hysteresis/percent` — uint8 range 1..100
- `/native/interface/Vlan/ospfv3/process-id/ipv6/cost/dynamic/hysteresis/threshold` — uint32 range 0..65535
- `/native/interface/Vlan/ospfv3/process-id/ipv6/cost/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `/native/interface/Vlan/ospfv3/process-id/ipv6/cost/dynamic/weight/latency/value` — uint8 range 0..100
- `/native/interface/Vlan/ospfv3/process-id/ipv6/cost/dynamic/weight/resources/value` — uint8 range 0..100
- `/native/interface/Vlan/ospfv3/process-id/ipv6/cost/dynamic/weight/throughput/value` — uint8 range 0..100
- `/native/interface/Vlan/ospfv3/process-id/ipv6/cost/value` — uint32 range 1..65535
- `/native/interface/Vlan/ospfv3/process-id/ipv6/dead-interval` — uint16 range 1..65535
- `/native/interface/Vlan/ospfv3/process-id/ipv6/hello-interval` — uint32 range 1..65535
- `/native/interface/Vlan/ospfv3/process-id/ipv6/manet/peering/link-metrics-config/link-metrics-value` — uint32 range 0..65535
- `/native/interface/Vlan/ospfv3/process-id/ipv6/multi-area-config/multi-area-id-cost/cost` — uint32 range 1..65535
- `/native/interface/Vlan/ospfv3/process-id/ipv6/priority` — uint8 range 0..255
- `/native/interface/Vlan/ospfv3/process-id/ipv6/retransmit-interval` — uint32 range 1..65535
- `/native/interface/Vlan/ospfv3/process-id/multi-area-config/multi-area-id-cost/cost` — uint32 range 1..65535
- `/native/interface/Vlan/ospfv3/process-id/retransmit-interval` — uint32 range 1..65535
- `/native/interface/Vlan/ospfv3/process-id/transmit-delay` — uint32 range 1..65535
- `/native/interface/Vlan/ospfv3/transmit-delay` — uint32 range 1..65535

Excluded (0).

Predicate vocabulary (v271 style): cap, floor, multiple,
exactly. Rule design (fixed BEFORE generation, deterministic;
the v345/v347 design): predicate type rotates cap -> floor ->
multiple -> exactly by class index within each supply's table
order; cap threshold = lo + max(1, 3*span/5), floor threshold
= lo + max(1, 2*span/5), multiple = first multiplier of [1000,
500, 100, 50, 25, 10, 5, 4, 3, 2] with >=3 multiples and >=3
non-multiples in range (fallback to cap when none qualifies —
counts: 0 native + 0 ospfv3 fallbacks in this tranche),
exactly target = lo + span/2; the 15 question values per rule
follow the fixed in-range patterns emitted into
gen_corpus_v355.py (threshold, threshold-1, threshold+1,
bounds, quartiles and midpoints; multiples/non-multiples
spread for multiple rules). Every tested value lies inside
the leaf's base schema range — the profile is always the
stricter constraint. No pair rules in this tranche (the v271
precedent). Every profile targets DISTINCT leaves within
itself (the v23 guard); no leaf is reused across the two
supplies' train profiles.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (highest committed
on disk = P1680, corpus-scanned 2026-12-16; the coordinator
renumbers at integration if lanes collide). v355 train =
**P1723–P1732** (supply 1: 10 profiles of 4 rules = 40 rules)
and **P1712–P1730** (supply 2: 19 profiles —
18 of 4 rules + 1 of 3 rules = 75 rules), in each supply's §1
table order; v355 holdout = **P1731/P1732** (reserved — never
in any train/dev record; the generator asserts this). Shape
follows the supplies (the v341 final-pass precedent): no leaf
is reused to pad the tranche and no ineligible leaf is
admitted to fill it.

- **P1723** vlan native full pass group 1:
  (1) interface Vlan backup interface MFR must not exceed 1288490188
  (2) interface Vlan energywise level range must be at least 4
  (3) interface Vlan energywise level recurrence importance range must be a multiple of 25
  (4) interface Vlan glbp range forwarder preempt delay minimum must be exactly 1800
- **P1724** vlan native full pass group 2:
  (1) interface Vlan glbp range timers msec range range must not exceed 36020
  (2) interface Vlan glbp range timers msec range range0 must be at least 72
  (3) interface Vlan glbp range weighting track range decrement must be a multiple of 50
  (4) interface Vlan glbp range weighting track range range must be exactly 500
- **P1725** vlan native full pass group 3:
  (1) interface Vlan l2protocol-tunnel drop-threshold cdp pps_num must not exceed 2458
  (2) interface Vlan l2protocol-tunnel drop-threshold lldp pps_num must be at least 1639
  (3) interface Vlan l2protocol-tunnel drop-threshold point-to-point lacp pps_num must be a multiple of 1000
  (4) interface Vlan l2protocol-tunnel drop-threshold point-to-point pagp pps_num must be exactly 2048
- **P1726** vlan native full pass group 4:
  (1) interface Vlan l2protocol-tunnel drop-threshold point-to-point udld pps_num must not exceed 2458
  (2) interface Vlan l2protocol-tunnel drop-threshold stp pps_num must be at least 1639
  (3) interface Vlan l2protocol-tunnel drop-threshold vtp pps_num must be a multiple of 1000
  (4) interface Vlan l2protocol-tunnel shutdown-threshold cdp pps_num must be exactly 2048
- **P1727** vlan native full pass group 5:
  (1) interface Vlan l2protocol-tunnel shutdown-threshold lldp pps_num must not exceed 2458
  (2) interface Vlan l2protocol-tunnel shutdown-threshold point-to-point lacp pps_num must be at least 1639
  (3) interface Vlan l2protocol-tunnel shutdown-threshold point-to-point pagp pps_num must be a multiple of 1000
  (4) interface Vlan l2protocol-tunnel shutdown-threshold point-to-point udld pps_num must be exactly 2048
- **P1728** vlan native full pass group 6:
  (1) interface Vlan l2protocol-tunnel shutdown-threshold stp pps_num must not exceed 2458
  (2) interface Vlan l2protocol-tunnel shutdown-threshold vtp pps_num must be at least 1639
  (3) interface Vlan lisp mobility liveness ttl must be a multiple of 50
  (4) interface Vlan lisp silent-host pre-auth vlan must be exactly 2047
- **P1729** vlan native full pass group 7:
  (1) interface Vlan mpls ldp igp sync delay must not exceed 38
  (2) interface Vlan mpls traffic-eng administrative-weight must be at least 1717986918
  (3) interface Vlan mpls traffic-eng backup-path Tunnel name must be a multiple of 1000
  (4) interface Vlan plim qos input map ip precedence precedence-value4 must be exactly 3
- **P1730** vlan native full pass group 8:
  (1) interface Vlan plim qos input map ip precedence precedence-value5 must not exceed 4
  (2) interface Vlan plim qos input map ip precedence precedence-value6 must be at least 2
  (3) interface Vlan plim qos input map ip precedence precedence-value7 must be a multiple of 3
  (4) interface Vlan plim qos input map ip precedence precedence-value8 must be exactly 3
- **P1731** vlan native full pass group 9:
  (1) interface Vlan srr-queue bandwidth share weight1 must not exceed 153
  (2) interface Vlan srr-queue bandwidth share weight2 must be at least 102
  (3) interface Vlan srr-queue bandwidth share weight3 must be a multiple of 50
  (4) interface Vlan srr-queue bandwidth share weight4 must be exactly 128
- **P1732** vlan native full pass group 10:
  (1) interface Vlan uplink-extension interface CEM-ACR must not exceed 153
  (2) interface Vlan uplink-extension interface Loopback must be at least 858993458
  (3) interface Vlan uplink-extension interface MFR must be a multiple of 1000
  (4) interface Vlan xconnect vcid must be exactly 2147483648
- **P1712** ospfv3 vlan full pass group 1:
  (1) interface Vlan ospfv3 cost-config dynamic hysteresis threshold must not exceed 39321
  (2) interface Vlan ospfv3 cost-config dynamic weight L2-factor value must be at least 40
  (3) interface Vlan ospfv3 cost-config dynamic weight latency value must be a multiple of 50
  (4) interface Vlan ospfv3 cost-config dynamic weight resources value must be exactly 50
- **P1713** ospfv3 vlan full pass group 2:
  (1) interface Vlan ospfv3 cost-config dynamic weight throughput value must not exceed 60
  (2) interface Vlan ospfv3 cost dynamic default must be at least 26214
  (3) interface Vlan ospfv3 cost dynamic hysteresis percent must be a multiple of 25
  (4) interface Vlan ospfv3 cost dynamic hysteresis threshold must be exactly 32767
- **P1714** ospfv3 vlan full pass group 3:
  (1) interface Vlan ospfv3 cost dynamic weight L2-factor value must not exceed 60
  (2) interface Vlan ospfv3 cost dynamic weight latency value must be at least 40
  (3) interface Vlan ospfv3 cost dynamic weight resources value must be a multiple of 50
  (4) interface Vlan ospfv3 cost dynamic weight throughput value must be exactly 50
- **P1715** ospfv3 vlan full pass group 4:
  (1) interface Vlan ospfv3 manet peering link-metrics-config link-metrics-value must not exceed 39321
  (2) interface Vlan ospfv3 multi-area-config multi-area-id-cost cost must be at least 26214
  (3) interface Vlan ospfv3 multi-area cost must be a multiple of 1000
  (4) interface Vlan ospfv3 process-id cost-config dynamic default must be exactly 32767
- **P1716** ospfv3 vlan full pass group 5:
  (1) interface Vlan ospfv3 process-id cost-config dynamic hysteresis percent must not exceed 60
  (2) interface Vlan ospfv3 process-id cost-config dynamic weight L2-factor value must be at least 40
  (3) interface Vlan ospfv3 process-id cost-config dynamic weight latency value must be a multiple of 50
  (4) interface Vlan ospfv3 process-id cost-config dynamic weight resources value must be exactly 50
- **P1717** ospfv3 vlan full pass group 6:
  (1) interface Vlan ospfv3 process-id cost-config dynamic weight throughput value must not exceed 60
  (2) interface Vlan ospfv3 process-id cost dynamic default must be at least 26214
  (3) interface Vlan ospfv3 process-id cost dynamic hysteresis percent must be a multiple of 25
  (4) interface Vlan ospfv3 process-id cost dynamic hysteresis threshold must be exactly 32767
- **P1718** ospfv3 vlan full pass group 7:
  (1) interface Vlan ospfv3 process-id cost dynamic weight L2-factor value must not exceed 60
  (2) interface Vlan ospfv3 process-id cost dynamic weight resources value must be at least 40
  (3) interface Vlan ospfv3 process-id cost dynamic weight throughput value must be a multiple of 50
  (4) interface Vlan ospfv3 process-id cost value must be exactly 32768
- **P1719** ospfv3 vlan full pass group 8:
  (1) interface Vlan ospfv3 process-id hello-interval must not exceed 39321
  (2) interface Vlan ospfv3 process-id ipv4 cost-config dynamic default must be at least 26214
  (3) interface Vlan ospfv3 process-id ipv4 cost-config dynamic hysteresis percent must be a multiple of 25
  (4) interface Vlan ospfv3 process-id ipv4 cost-config dynamic hysteresis threshold must be exactly 32767
- **P1720** ospfv3 vlan full pass group 9:
  (1) interface Vlan ospfv3 process-id ipv4 cost-config dynamic weight L2-factor value must not exceed 60
  (2) interface Vlan ospfv3 process-id ipv4 cost-config dynamic weight latency value must be at least 40
  (3) interface Vlan ospfv3 process-id ipv4 cost-config dynamic weight resources value must be a multiple of 50
  (4) interface Vlan ospfv3 process-id ipv4 cost-config dynamic weight throughput value must be exactly 50
- **P1721** ospfv3 vlan full pass group 10:
  (1) interface Vlan ospfv3 process-id ipv4 cost-config value must not exceed 39321
  (2) interface Vlan ospfv3 process-id ipv4 cost dynamic default must be at least 26214
  (3) interface Vlan ospfv3 process-id ipv4 cost dynamic hysteresis percent must be a multiple of 25
  (4) interface Vlan ospfv3 process-id ipv4 cost dynamic hysteresis threshold must be exactly 32767
- **P1722** ospfv3 vlan full pass group 11:
  (1) interface Vlan ospfv3 process-id ipv4 cost dynamic weight L2-factor value must not exceed 60
  (2) interface Vlan ospfv3 process-id ipv4 cost dynamic weight latency value must be at least 40
  (3) interface Vlan ospfv3 process-id ipv4 cost dynamic weight resources value must be a multiple of 50
  (4) interface Vlan ospfv3 process-id ipv4 cost dynamic weight throughput value must be exactly 50
- **P1723** ospfv3 vlan full pass group 12:
  (1) interface Vlan ospfv3 process-id ipv4 dead-interval must not exceed 39321
  (2) interface Vlan ospfv3 process-id ipv4 manet peering link-metrics-config link-metrics-value must be at least 26214
  (3) interface Vlan ospfv3 process-id ipv4 multi-area-config multi-area-id-cost cost must be a multiple of 1000
  (4) interface Vlan ospfv3 process-id ipv4 multi-area cost must be exactly 32768
- **P1724** ospfv3 vlan full pass group 13:
  (1) interface Vlan ospfv3 process-id ipv4 retransmit-interval must not exceed 39321
  (2) interface Vlan ospfv3 process-id ipv4 transmit-delay must be at least 26214
  (3) interface Vlan ospfv3 process-id ipv6 cost-config dynamic hysteresis percent must be a multiple of 25
  (4) interface Vlan ospfv3 process-id ipv6 cost-config dynamic hysteresis threshold must be exactly 32767
- **P1725** ospfv3 vlan full pass group 14:
  (1) interface Vlan ospfv3 process-id ipv6 cost-config dynamic weight L2-factor value must not exceed 60
  (2) interface Vlan ospfv3 process-id ipv6 cost-config dynamic weight latency value must be at least 40
  (3) interface Vlan ospfv3 process-id ipv6 cost-config dynamic weight resources value must be a multiple of 50
  (4) interface Vlan ospfv3 process-id ipv6 cost-config dynamic weight throughput value must be exactly 50
- **P1726** ospfv3 vlan full pass group 15:
  (1) interface Vlan ospfv3 process-id ipv6 cost-config value must not exceed 39321
  (2) interface Vlan ospfv3 process-id ipv6 cost dynamic default must be at least 26214
  (3) interface Vlan ospfv3 process-id ipv6 cost dynamic hysteresis percent must be a multiple of 25
  (4) interface Vlan ospfv3 process-id ipv6 cost dynamic hysteresis threshold must be exactly 32767
- **P1727** ospfv3 vlan full pass group 16:
  (1) interface Vlan ospfv3 process-id ipv6 cost dynamic weight L2-factor value must not exceed 60
  (2) interface Vlan ospfv3 process-id ipv6 cost dynamic weight latency value must be at least 40
  (3) interface Vlan ospfv3 process-id ipv6 cost dynamic weight resources value must be a multiple of 50
  (4) interface Vlan ospfv3 process-id ipv6 cost dynamic weight throughput value must be exactly 50
- **P1728** ospfv3 vlan full pass group 17:
  (1) interface Vlan ospfv3 process-id ipv6 cost value must not exceed 39321
  (2) interface Vlan ospfv3 process-id ipv6 dead-interval must be at least 26214
  (3) interface Vlan ospfv3 process-id ipv6 hello-interval must be a multiple of 1000
  (4) interface Vlan ospfv3 process-id ipv6 manet peering link-metrics-config link-metrics-value must be exactly 32767
- **P1729** ospfv3 vlan full pass group 18:
  (1) interface Vlan ospfv3 process-id ipv6 multi-area-config multi-area-id-cost cost must not exceed 39321
  (2) interface Vlan ospfv3 process-id ipv6 priority must be at least 102
  (3) interface Vlan ospfv3 process-id ipv6 retransmit-interval must be a multiple of 1000
  (4) interface Vlan ospfv3 process-id multi-area-config multi-area-id-cost cost must be exactly 32768
- **P1730** ospfv3 vlan full pass group 19:
  (1) interface Vlan ospfv3 process-id retransmit-interval must not exceed 39321
  (2) interface Vlan ospfv3 process-id transmit-delay must be at least 26214
  (3) interface Vlan ospfv3 transmit-delay must be a multiple of 1000

Holdout profiles (2 profiles x 4 rules x 15 = 120 total
across both supplies; generated FIRST; P1731 re-predicates
supply 1's first 4 train leaves and P1732 supply 2's first 4
train leaves, each with the NEXT predicate type in the
rotation from its train rule, a different threshold and
different question values — the v23 precedent — so holdout
prompts are disjoint from train prompts by construction as
well as by the zero-overlap gate).

- **P1731** holdout (native):
  (1) interface Vlan backup interface MFR must be at least 1288490188
  (2) interface Vlan energywise level range must be a multiple of 4
  (3) interface Vlan energywise level recurrence importance range must be exactly 34
  (4) interface Vlan glbp range forwarder preempt delay minimum must not exceed 1800
- **P1732** holdout (ospfv3):
  (1) interface Vlan ospfv3 cost-config dynamic hysteresis threshold must be at least 39321
  (2) interface Vlan ospfv3 cost-config dynamic weight L2-factor value must be a multiple of 25
  (3) interface Vlan ospfv3 cost-config dynamic weight latency value must be exactly 33
  (4) interface Vlan ospfv3 cost-config dynamic weight resources value must not exceed 50

## 3. Batch order

0. This plan (written before generating).
1. **Holdout-v355** — RS from P1731/P1732 only, split
   `held_out_v355`, zero prompt overlap against every
   v1–v353 file, gated in-generator.
2. **RS Vlan native residue** — profiles
   P1723–P1732 (part `rs_vlan_native`), prompt-deduped against
   ALL prior files + holdout-v355.
3. **RS ospfv3-under-Vlan residue** — profiles
   P1712–P1730 (part `rs_vlan_ospfv3`), prompt-deduped against
   ALL prior files + holdout-v355 + the native part.
4. **Finalize (staging)** — additions assembly into the
   staging dir, manifest_v355_addendum.json,
   BUILD_V355_LOG.md completion. NO corpus write, NO git
   commit/push, NO coverage refresh.

Split quota: the v318/v341 precedent sets the RS split quota
to the rule count per part (40 -> quota 40; 75 -> quota 75), so
the realized split is expected to be about train 1,610 / dev
115 in total (scenario groups are 5-question blocks; the first
groups in hash order fill the dev quota).

Generator: `gen_corpus_v355.py` in hidden_files/v355probe/
(adapted from the v347 staging generator — same RS method —
with output paths redirected to the staging dir,
version/profile/part tokens updated, the 84 residue paths
and fixed rule specs of §1/§2 baked in as explicit literals
in specs_v355.json by emit_v355.py, split quotas 40 and 75,
and finalize rewritten to stage the additions + manifest
without corpus writes or coverage runs). Verifiers:
`verify_v355_common.py`, `verify_v355_rs.py`,
`verify_v355_holdout.py`, `check_staged.py` in
hidden_files/v355probe/ (adapted from the v347 verifiers,
re-pointed at the staged files; the RS verifier's profile
sets are {P1723..P1732} for the native part and
{P1712..P1730} for the ospfv3 part, and the holdout
verifier's is {P1731, P1732}).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson
  library -> PM-only. The 56 Vlan NO-GO classes
  of the v216 probe remain excluded. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST**: remains in force for
  L2LISP-subinterface and MFR-subinterface, whose companion
  parents are reserved holdout lists; never touched in this
  tranche (the two MFR-named leaves in supply 1 are leaves
  under Vlan backup/uplink-extension, not the
  MFR-subinterface list).
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

