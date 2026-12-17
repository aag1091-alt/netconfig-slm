# Corpus v351 plan — LANE B staging (RS, Virtual-Template interface-native v206 ground residue + ospfv3-under-Virtual-Template v208 ground residue, TWO supplies combined, FULL-SUPPLY pass under the CURRENT selection rule)

Status: written 2026-12-16 BEFORE any v351 generation, lane B
parallel-lane STAGING mode: all outputs land in the staging dir
`hidden_files/continuous-gen/staging/lane-b/v351/`; nothing is
written to `yang-learn/corpus/` and no git commit/push is made —
the coordinator copies the staged files in, re-runs the overlap
checker against the full on-disk corpus, and commits in version
order. Method: pyang facts only; yangson 1.7.9 verdicts only vs
the scoped library UNMODIFIED (RS records carry
`validation: {tool: none}` per the v23–v349 RS precedent — no
yangson arbitration applies to profile rules; base ranges are
pyang facts); fresh reserved holdout generated FIRST with zero
prompt overlap vs every earlier split/holdout/benchmark and vs
the v351 RS records, gated in-generator AND by an independent
fresh checker on the staged files; independent verification
per batch, 0 errors required; drops reported honestly, never
relabeled/padded. $0 spend. NO training, NO Hugging Face
publishing, NO dashboard/coverage refresh in this tranche.

WHY THESE SUPPLIES (machine-checked 2026-12-16, one supply per
probe process: derive_v351a.py + derive_a_out.txt +
selected_v351_native.json and derive_v351b.py + derive_b_out.txt
+ selected_v351_ospfv3.json in hidden_files/v351probe/; each
derivation takes its ground's canonical classes() table from
the recorded canonical run — v207probe/derive_out.txt for the
v206 ground, v208probe/derive_out.txt (document-exact) for the
v208 ground — and re-verifies every remaining class against
the pyang wide-facts cache and the ground records; this is the
wide-facts-cache fallback of the v345/v347 derivations, used
because the full classes() chain load is heavy under
parallel-lane memory pressure, and it is disclosed here as
such):

Supply 1 — Virtual-Template interface-native (ground v206):
the v206 classes() table holds exactly 60 classes — 39 range /
21 enumeration — matching the v206 plan §1 derivation. The era
RS pass (v207) covered 24 distinct range paths (parsed
machine-checked from the gen_corpus_v207.py P_* path constants;
all 24 present in the v206 table). Under the CURRENT selection
rule — single (non-union) ranges with width at least 6, not
previously RS-covered, with key-target and choice-case range
classes COUNTING as eligible (the v46/v48 precedent and the
v337–v349 derivations) — 9 of the remaining 15 range classes
are eligible and 6 are excluded: the cos-value3–cos-value8
leaves, whose type text carries two range clauses
(`ios-types:cos-type range 0..7 -> uint8 range 0..7`), so they
are not single ranges. Each of the 9 was re-verified present
in the cached wide facts with type identical to the classes()
table and must/when-free, and present in the v206
train/dev/holdout records (9/9). 9 rules x 15 questions = 135
RS records. After this tranche the eligible RS supply of the
v206 native ground is EXHAUSTED under the current rule (24
v207 + 9 here = 33 of 39 range classes RS-covered; the 6
cos-value classes stay rule-excluded and the 21 enumeration
classes keep their v206 IV depth only). Note: the
`backup/interface/MFR` and `uplink-extension/interface/MFR`
leaves below are integer leaves under Virtual-Template, NOT
the reserved MFR-subinterface list type
(`/native/interface/MFR/...`), which is never touched.

Supply 2 — ospfv3-under-Virtual-Template (ground v208): the
v208 classes() table holds exactly 103 classes — 99 range / 4
enumeration — matching the v208 plan §1 derivation. The era RS
pass (v209) covered 24 distinct range paths (parsed
machine-checked from the gen_corpus_v209.py P_* path constants;
all 24 present in the v208 table). Under the CURRENT rule ALL
75 remaining range classes are eligible and 0 are excluded
(every remaining range class is a single range of width
>= 6). Each of the 75 was re-verified present in the cached
wide facts with type identical to the classes() table and
must/when-free, and present in the v208 train/dev/holdout
records (75/75). 75 rules x 15 questions = 1,125 RS records.
After this tranche the eligible RS supply of the v208 ground
is EXHAUSTED under the current rule (24 v209 + 75 here = 99 of
99 range classes RS-covered; the 4 enumeration classes keep
their v208 IV/SR/TE depth only).

Combined: 84 rules x 15 questions = 1,260 RS records, under
the ~2,000-record single-tranche bound, so the pass is NOT
split. The two supplies are combined in this one tranche
under the small-first-supply exception (supply 1 alone is
only 135 records).

Baseline (verified 2026-12-16): corpus v349 complete; train
226,454 / dev 14,620 / holdouts 47,777; coverage 75,194 raw /
39,780 normalized (97.6%). This is a DEPTH tranche over leaves
already evidenced in v206/v208, so coverage is expected to
stay flat — the gain is RS depth, reported as such (the
coordinator confirms coverage at integration; no refresh is
run here).

## 1. Source paths (pyang facts, re-verified 2026-12-16)

### Supply 1 — 9 range classes from the v206 classes() table, in table order. All paths are under `/native/interface/Virtual-Template` (interface-native subtrees).

- `/native/interface/Virtual-Template/backup/interface/MFR` — uint32 range 0..2147483647
- `/native/interface/Virtual-Template/plim/qos/input/map/ip/precedence/precedence-value4` — uint8 range 0..7
- `/native/interface/Virtual-Template/plim/qos/input/map/ip/precedence/precedence-value5` — uint8 range 0..7
- `/native/interface/Virtual-Template/plim/qos/input/map/ip/precedence/precedence-value6` — uint8 range 0..7
- `/native/interface/Virtual-Template/plim/qos/input/map/ip/precedence/precedence-value7` — uint8 range 0..7
- `/native/interface/Virtual-Template/plim/qos/input/map/ip/precedence/precedence-value8` — uint8 range 0..7
- `/native/interface/Virtual-Template/uplink-extension/interface/CEM-ACR` — uint8 range 0..255
- `/native/interface/Virtual-Template/uplink-extension/interface/Loopback` — uint32 range 0..2147483647
- `/native/interface/Virtual-Template/uplink-extension/interface/MFR` — uint32 range 0..2147483647

Excluded (6): `/native/interface/Virtual-Template/plim/qos/input/map/cos/cos-list/cos-value3` — ios-types:cos-type range 0..7 -> uint8 range 0..7; `/native/interface/Virtual-Template/plim/qos/input/map/cos/cos-list/cos-value4` — ios-types:cos-type range 0..7 -> uint8 range 0..7; `/native/interface/Virtual-Template/plim/qos/input/map/cos/cos-list/cos-value5` — ios-types:cos-type range 0..7 -> uint8 range 0..7; `/native/interface/Virtual-Template/plim/qos/input/map/cos/cos-list/cos-value6` — ios-types:cos-type range 0..7 -> uint8 range 0..7; `/native/interface/Virtual-Template/plim/qos/input/map/cos/cos-list/cos-value7` — ios-types:cos-type range 0..7 -> uint8 range 0..7; `/native/interface/Virtual-Template/plim/qos/input/map/cos/cos-list/cos-value8` — ios-types:cos-type range 0..7 -> uint8 range 0..7.

### Supply 2 — 75 range classes from the v208 classes() table, in table order. All paths are under `/native/interface/Virtual-Template/ospfv3`.

- `/native/interface/Virtual-Template/ospfv3/cost-config/dynamic/hysteresis/threshold` — uint32 range 0..65535
- `/native/interface/Virtual-Template/ospfv3/cost-config/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `/native/interface/Virtual-Template/ospfv3/cost-config/dynamic/weight/latency/value` — uint8 range 0..100
- `/native/interface/Virtual-Template/ospfv3/cost-config/dynamic/weight/resources/value` — uint8 range 0..100
- `/native/interface/Virtual-Template/ospfv3/cost-config/dynamic/weight/throughput/value` — uint8 range 0..100
- `/native/interface/Virtual-Template/ospfv3/cost/dynamic/default` — uint32 range 0..65535
- `/native/interface/Virtual-Template/ospfv3/cost/dynamic/hysteresis/percent` — uint8 range 1..100
- `/native/interface/Virtual-Template/ospfv3/cost/dynamic/hysteresis/threshold` — uint32 range 0..65535
- `/native/interface/Virtual-Template/ospfv3/cost/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `/native/interface/Virtual-Template/ospfv3/cost/dynamic/weight/latency/value` — uint8 range 0..100
- `/native/interface/Virtual-Template/ospfv3/cost/dynamic/weight/resources/value` — uint8 range 0..100
- `/native/interface/Virtual-Template/ospfv3/cost/dynamic/weight/throughput/value` — uint8 range 0..100
- `/native/interface/Virtual-Template/ospfv3/manet/peering/link-metrics-config/link-metrics-value` — uint32 range 0..65535
- `/native/interface/Virtual-Template/ospfv3/multi-area-config/multi-area-id-cost/cost` — uint32 range 1..65535
- `/native/interface/Virtual-Template/ospfv3/multi-area/cost` — uint32 range 1..65535
- `/native/interface/Virtual-Template/ospfv3/process-id/cost-config/dynamic/default` — uint32 range 0..65535
- `/native/interface/Virtual-Template/ospfv3/process-id/cost-config/dynamic/hysteresis/percent` — uint8 range 1..100
- `/native/interface/Virtual-Template/ospfv3/process-id/cost-config/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `/native/interface/Virtual-Template/ospfv3/process-id/cost-config/dynamic/weight/latency/value` — uint8 range 0..100
- `/native/interface/Virtual-Template/ospfv3/process-id/cost-config/dynamic/weight/resources/value` — uint8 range 0..100
- `/native/interface/Virtual-Template/ospfv3/process-id/cost-config/dynamic/weight/throughput/value` — uint8 range 0..100
- `/native/interface/Virtual-Template/ospfv3/process-id/cost/dynamic/default` — uint32 range 0..65535
- `/native/interface/Virtual-Template/ospfv3/process-id/cost/dynamic/hysteresis/percent` — uint8 range 1..100
- `/native/interface/Virtual-Template/ospfv3/process-id/cost/dynamic/hysteresis/threshold` — uint32 range 0..65535
- `/native/interface/Virtual-Template/ospfv3/process-id/cost/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `/native/interface/Virtual-Template/ospfv3/process-id/cost/dynamic/weight/resources/value` — uint8 range 0..100
- `/native/interface/Virtual-Template/ospfv3/process-id/cost/dynamic/weight/throughput/value` — uint8 range 0..100
- `/native/interface/Virtual-Template/ospfv3/process-id/cost/value` — uint32 range 1..65535
- `/native/interface/Virtual-Template/ospfv3/process-id/hello-interval` — uint32 range 1..65535
- `/native/interface/Virtual-Template/ospfv3/process-id/ipv4/cost-config/dynamic/default` — uint32 range 0..65535
- `/native/interface/Virtual-Template/ospfv3/process-id/ipv4/cost-config/dynamic/hysteresis/percent` — uint8 range 1..100
- `/native/interface/Virtual-Template/ospfv3/process-id/ipv4/cost-config/dynamic/hysteresis/threshold` — uint32 range 0..65535
- `/native/interface/Virtual-Template/ospfv3/process-id/ipv4/cost-config/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `/native/interface/Virtual-Template/ospfv3/process-id/ipv4/cost-config/dynamic/weight/latency/value` — uint8 range 0..100
- `/native/interface/Virtual-Template/ospfv3/process-id/ipv4/cost-config/dynamic/weight/resources/value` — uint8 range 0..100
- `/native/interface/Virtual-Template/ospfv3/process-id/ipv4/cost-config/dynamic/weight/throughput/value` — uint8 range 0..100
- `/native/interface/Virtual-Template/ospfv3/process-id/ipv4/cost-config/value` — uint32 range 1..65535
- `/native/interface/Virtual-Template/ospfv3/process-id/ipv4/cost/dynamic/default` — uint32 range 0..65535
- `/native/interface/Virtual-Template/ospfv3/process-id/ipv4/cost/dynamic/hysteresis/percent` — uint8 range 1..100
- `/native/interface/Virtual-Template/ospfv3/process-id/ipv4/cost/dynamic/hysteresis/threshold` — uint32 range 0..65535
- `/native/interface/Virtual-Template/ospfv3/process-id/ipv4/cost/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `/native/interface/Virtual-Template/ospfv3/process-id/ipv4/cost/dynamic/weight/latency/value` — uint8 range 0..100
- `/native/interface/Virtual-Template/ospfv3/process-id/ipv4/cost/dynamic/weight/resources/value` — uint8 range 0..100
- `/native/interface/Virtual-Template/ospfv3/process-id/ipv4/cost/dynamic/weight/throughput/value` — uint8 range 0..100
- `/native/interface/Virtual-Template/ospfv3/process-id/ipv4/dead-interval` — uint16 range 1..65535
- `/native/interface/Virtual-Template/ospfv3/process-id/ipv4/manet/peering/link-metrics-config/link-metrics-value` — uint32 range 0..65535
- `/native/interface/Virtual-Template/ospfv3/process-id/ipv4/multi-area-config/multi-area-id-cost/cost` — uint32 range 1..65535
- `/native/interface/Virtual-Template/ospfv3/process-id/ipv4/multi-area/cost` — uint32 range 1..65535
- `/native/interface/Virtual-Template/ospfv3/process-id/ipv4/retransmit-interval` — uint32 range 1..65535
- `/native/interface/Virtual-Template/ospfv3/process-id/ipv4/transmit-delay` — uint32 range 1..65535
- `/native/interface/Virtual-Template/ospfv3/process-id/ipv6/cost-config/dynamic/hysteresis/percent` — uint8 range 1..100
- `/native/interface/Virtual-Template/ospfv3/process-id/ipv6/cost-config/dynamic/hysteresis/threshold` — uint32 range 0..65535
- `/native/interface/Virtual-Template/ospfv3/process-id/ipv6/cost-config/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `/native/interface/Virtual-Template/ospfv3/process-id/ipv6/cost-config/dynamic/weight/latency/value` — uint8 range 0..100
- `/native/interface/Virtual-Template/ospfv3/process-id/ipv6/cost-config/dynamic/weight/resources/value` — uint8 range 0..100
- `/native/interface/Virtual-Template/ospfv3/process-id/ipv6/cost-config/dynamic/weight/throughput/value` — uint8 range 0..100
- `/native/interface/Virtual-Template/ospfv3/process-id/ipv6/cost-config/value` — uint32 range 1..65535
- `/native/interface/Virtual-Template/ospfv3/process-id/ipv6/cost/dynamic/default` — uint32 range 0..65535
- `/native/interface/Virtual-Template/ospfv3/process-id/ipv6/cost/dynamic/hysteresis/percent` — uint8 range 1..100
- `/native/interface/Virtual-Template/ospfv3/process-id/ipv6/cost/dynamic/hysteresis/threshold` — uint32 range 0..65535
- `/native/interface/Virtual-Template/ospfv3/process-id/ipv6/cost/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `/native/interface/Virtual-Template/ospfv3/process-id/ipv6/cost/dynamic/weight/latency/value` — uint8 range 0..100
- `/native/interface/Virtual-Template/ospfv3/process-id/ipv6/cost/dynamic/weight/resources/value` — uint8 range 0..100
- `/native/interface/Virtual-Template/ospfv3/process-id/ipv6/cost/dynamic/weight/throughput/value` — uint8 range 0..100
- `/native/interface/Virtual-Template/ospfv3/process-id/ipv6/cost/value` — uint32 range 1..65535
- `/native/interface/Virtual-Template/ospfv3/process-id/ipv6/dead-interval` — uint16 range 1..65535
- `/native/interface/Virtual-Template/ospfv3/process-id/ipv6/hello-interval` — uint32 range 1..65535
- `/native/interface/Virtual-Template/ospfv3/process-id/ipv6/manet/peering/link-metrics-config/link-metrics-value` — uint32 range 0..65535
- `/native/interface/Virtual-Template/ospfv3/process-id/ipv6/multi-area-config/multi-area-id-cost/cost` — uint32 range 1..65535
- `/native/interface/Virtual-Template/ospfv3/process-id/ipv6/priority` — uint8 range 0..255
- `/native/interface/Virtual-Template/ospfv3/process-id/ipv6/retransmit-interval` — uint32 range 1..65535
- `/native/interface/Virtual-Template/ospfv3/process-id/multi-area-config/multi-area-id-cost/cost` — uint32 range 1..65535
- `/native/interface/Virtual-Template/ospfv3/process-id/retransmit-interval` — uint32 range 1..65535
- `/native/interface/Virtual-Template/ospfv3/process-id/transmit-delay` — uint32 range 1..65535
- `/native/interface/Virtual-Template/ospfv3/transmit-delay` — uint32 range 1..65535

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
gen_corpus_v351.py (threshold, threshold-1, threshold+1,
bounds, quartiles and midpoints; multiples/non-multiples
spread for multiple rules). Every tested value lies inside
the leaf's base schema range — the profile is always the
stricter constraint. No pair rules in this tranche (the v271
precedent). Every profile targets DISTINCT leaves within
itself (the v23 guard); no leaf is reused across the two
supplies' train profiles.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (highest committed
on disk = P1616, corpus-scanned 2026-12-16; the coordinator
renumbers at integration if lanes collide). v351 train =
**P1650–P1641** (supply 1: 3 profiles — 2 of 4 rules + 1 of 1
rule = 9 rules) and **P1642–P1649** (supply 2: 19 profiles —
18 of 4 rules + 1 of 3 rules = 75 rules), in each supply's §1
table order; v351 holdout = **P1650/P1651** (reserved — never
in any train/dev record; the generator asserts this). Shape
follows the supplies (the v341 final-pass precedent): no leaf
is reused to pad the tranche and no ineligible leaf is
admitted to fill it.

- **P1650** virtual-template native full pass group 1:
  (1) interface Virtual-Template backup interface MFR must not exceed 1288490188
  (2) interface Virtual-Template plim qos input map ip precedence precedence-value4 must be at least 2
  (3) interface Virtual-Template plim qos input map ip precedence precedence-value5 must be a multiple of 3
  (4) interface Virtual-Template plim qos input map ip precedence precedence-value6 must be exactly 3
- **P1651** virtual-template native full pass group 2:
  (1) interface Virtual-Template plim qos input map ip precedence precedence-value7 must not exceed 4
  (2) interface Virtual-Template plim qos input map ip precedence precedence-value8 must be at least 2
  (3) interface Virtual-Template uplink-extension interface CEM-ACR must be a multiple of 100
  (4) interface Virtual-Template uplink-extension interface Loopback must be exactly 1073741823
- **P1641** virtual-template native full pass group 3:
  (1) interface Virtual-Template uplink-extension interface MFR must not exceed 1288490188
- **P1642** ospfv3 virtual-template full pass group 1:
  (1) interface Virtual-Template ospfv3 cost-config dynamic hysteresis threshold must not exceed 39321
  (2) interface Virtual-Template ospfv3 cost-config dynamic weight L2-factor value must be at least 40
  (3) interface Virtual-Template ospfv3 cost-config dynamic weight latency value must be a multiple of 50
  (4) interface Virtual-Template ospfv3 cost-config dynamic weight resources value must be exactly 50
- **P1643** ospfv3 virtual-template full pass group 2:
  (1) interface Virtual-Template ospfv3 cost-config dynamic weight throughput value must not exceed 60
  (2) interface Virtual-Template ospfv3 cost dynamic default must be at least 26214
  (3) interface Virtual-Template ospfv3 cost dynamic hysteresis percent must be a multiple of 25
  (4) interface Virtual-Template ospfv3 cost dynamic hysteresis threshold must be exactly 32767
- **P1644** ospfv3 virtual-template full pass group 3:
  (1) interface Virtual-Template ospfv3 cost dynamic weight L2-factor value must not exceed 60
  (2) interface Virtual-Template ospfv3 cost dynamic weight latency value must be at least 40
  (3) interface Virtual-Template ospfv3 cost dynamic weight resources value must be a multiple of 50
  (4) interface Virtual-Template ospfv3 cost dynamic weight throughput value must be exactly 50
- **P1645** ospfv3 virtual-template full pass group 4:
  (1) interface Virtual-Template ospfv3 manet peering link-metrics-config link-metrics-value must not exceed 39321
  (2) interface Virtual-Template ospfv3 multi-area-config multi-area-id-cost cost must be at least 26214
  (3) interface Virtual-Template ospfv3 multi-area cost must be a multiple of 1000
  (4) interface Virtual-Template ospfv3 process-id cost-config dynamic default must be exactly 32767
- **P1646** ospfv3 virtual-template full pass group 5:
  (1) interface Virtual-Template ospfv3 process-id cost-config dynamic hysteresis percent must not exceed 60
  (2) interface Virtual-Template ospfv3 process-id cost-config dynamic weight L2-factor value must be at least 40
  (3) interface Virtual-Template ospfv3 process-id cost-config dynamic weight latency value must be a multiple of 50
  (4) interface Virtual-Template ospfv3 process-id cost-config dynamic weight resources value must be exactly 50
- **P1647** ospfv3 virtual-template full pass group 6:
  (1) interface Virtual-Template ospfv3 process-id cost-config dynamic weight throughput value must not exceed 60
  (2) interface Virtual-Template ospfv3 process-id cost dynamic default must be at least 26214
  (3) interface Virtual-Template ospfv3 process-id cost dynamic hysteresis percent must be a multiple of 25
  (4) interface Virtual-Template ospfv3 process-id cost dynamic hysteresis threshold must be exactly 32767
- **P1648** ospfv3 virtual-template full pass group 7:
  (1) interface Virtual-Template ospfv3 process-id cost dynamic weight L2-factor value must not exceed 60
  (2) interface Virtual-Template ospfv3 process-id cost dynamic weight resources value must be at least 40
  (3) interface Virtual-Template ospfv3 process-id cost dynamic weight throughput value must be a multiple of 50
  (4) interface Virtual-Template ospfv3 process-id cost value must be exactly 32768
- **P1649** ospfv3 virtual-template full pass group 8:
  (1) interface Virtual-Template ospfv3 process-id hello-interval must not exceed 39321
  (2) interface Virtual-Template ospfv3 process-id ipv4 cost-config dynamic default must be at least 26214
  (3) interface Virtual-Template ospfv3 process-id ipv4 cost-config dynamic hysteresis percent must be a multiple of 25
  (4) interface Virtual-Template ospfv3 process-id ipv4 cost-config dynamic hysteresis threshold must be exactly 32767
- **P1650** ospfv3 virtual-template full pass group 9:
  (1) interface Virtual-Template ospfv3 process-id ipv4 cost-config dynamic weight L2-factor value must not exceed 60
  (2) interface Virtual-Template ospfv3 process-id ipv4 cost-config dynamic weight latency value must be at least 40
  (3) interface Virtual-Template ospfv3 process-id ipv4 cost-config dynamic weight resources value must be a multiple of 50
  (4) interface Virtual-Template ospfv3 process-id ipv4 cost-config dynamic weight throughput value must be exactly 50
- **P1651** ospfv3 virtual-template full pass group 10:
  (1) interface Virtual-Template ospfv3 process-id ipv4 cost-config value must not exceed 39321
  (2) interface Virtual-Template ospfv3 process-id ipv4 cost dynamic default must be at least 26214
  (3) interface Virtual-Template ospfv3 process-id ipv4 cost dynamic hysteresis percent must be a multiple of 25
  (4) interface Virtual-Template ospfv3 process-id ipv4 cost dynamic hysteresis threshold must be exactly 32767
- **P1641** ospfv3 virtual-template full pass group 11:
  (1) interface Virtual-Template ospfv3 process-id ipv4 cost dynamic weight L2-factor value must not exceed 60
  (2) interface Virtual-Template ospfv3 process-id ipv4 cost dynamic weight latency value must be at least 40
  (3) interface Virtual-Template ospfv3 process-id ipv4 cost dynamic weight resources value must be a multiple of 50
  (4) interface Virtual-Template ospfv3 process-id ipv4 cost dynamic weight throughput value must be exactly 50
- **P1642** ospfv3 virtual-template full pass group 12:
  (1) interface Virtual-Template ospfv3 process-id ipv4 dead-interval must not exceed 39321
  (2) interface Virtual-Template ospfv3 process-id ipv4 manet peering link-metrics-config link-metrics-value must be at least 26214
  (3) interface Virtual-Template ospfv3 process-id ipv4 multi-area-config multi-area-id-cost cost must be a multiple of 1000
  (4) interface Virtual-Template ospfv3 process-id ipv4 multi-area cost must be exactly 32768
- **P1643** ospfv3 virtual-template full pass group 13:
  (1) interface Virtual-Template ospfv3 process-id ipv4 retransmit-interval must not exceed 39321
  (2) interface Virtual-Template ospfv3 process-id ipv4 transmit-delay must be at least 26214
  (3) interface Virtual-Template ospfv3 process-id ipv6 cost-config dynamic hysteresis percent must be a multiple of 25
  (4) interface Virtual-Template ospfv3 process-id ipv6 cost-config dynamic hysteresis threshold must be exactly 32767
- **P1644** ospfv3 virtual-template full pass group 14:
  (1) interface Virtual-Template ospfv3 process-id ipv6 cost-config dynamic weight L2-factor value must not exceed 60
  (2) interface Virtual-Template ospfv3 process-id ipv6 cost-config dynamic weight latency value must be at least 40
  (3) interface Virtual-Template ospfv3 process-id ipv6 cost-config dynamic weight resources value must be a multiple of 50
  (4) interface Virtual-Template ospfv3 process-id ipv6 cost-config dynamic weight throughput value must be exactly 50
- **P1645** ospfv3 virtual-template full pass group 15:
  (1) interface Virtual-Template ospfv3 process-id ipv6 cost-config value must not exceed 39321
  (2) interface Virtual-Template ospfv3 process-id ipv6 cost dynamic default must be at least 26214
  (3) interface Virtual-Template ospfv3 process-id ipv6 cost dynamic hysteresis percent must be a multiple of 25
  (4) interface Virtual-Template ospfv3 process-id ipv6 cost dynamic hysteresis threshold must be exactly 32767
- **P1646** ospfv3 virtual-template full pass group 16:
  (1) interface Virtual-Template ospfv3 process-id ipv6 cost dynamic weight L2-factor value must not exceed 60
  (2) interface Virtual-Template ospfv3 process-id ipv6 cost dynamic weight latency value must be at least 40
  (3) interface Virtual-Template ospfv3 process-id ipv6 cost dynamic weight resources value must be a multiple of 50
  (4) interface Virtual-Template ospfv3 process-id ipv6 cost dynamic weight throughput value must be exactly 50
- **P1647** ospfv3 virtual-template full pass group 17:
  (1) interface Virtual-Template ospfv3 process-id ipv6 cost value must not exceed 39321
  (2) interface Virtual-Template ospfv3 process-id ipv6 dead-interval must be at least 26214
  (3) interface Virtual-Template ospfv3 process-id ipv6 hello-interval must be a multiple of 1000
  (4) interface Virtual-Template ospfv3 process-id ipv6 manet peering link-metrics-config link-metrics-value must be exactly 32767
- **P1648** ospfv3 virtual-template full pass group 18:
  (1) interface Virtual-Template ospfv3 process-id ipv6 multi-area-config multi-area-id-cost cost must not exceed 39321
  (2) interface Virtual-Template ospfv3 process-id ipv6 priority must be at least 102
  (3) interface Virtual-Template ospfv3 process-id ipv6 retransmit-interval must be a multiple of 1000
  (4) interface Virtual-Template ospfv3 process-id multi-area-config multi-area-id-cost cost must be exactly 32768
- **P1649** ospfv3 virtual-template full pass group 19:
  (1) interface Virtual-Template ospfv3 process-id retransmit-interval must not exceed 39321
  (2) interface Virtual-Template ospfv3 process-id transmit-delay must be at least 26214
  (3) interface Virtual-Template ospfv3 transmit-delay must be a multiple of 1000

Holdout profiles (2 profiles x 4 rules x 15 = 120 total
across both supplies; generated FIRST; P1650 re-predicates
supply 1's first 4 train leaves and P1651 supply 2's first 4
train leaves, each with the NEXT predicate type in the
rotation from its train rule, a different threshold and
different question values — the v23 precedent — so holdout
prompts are disjoint from train prompts by construction as
well as by the zero-overlap gate).

- **P1650** holdout (native):
  (1) interface Virtual-Template backup interface MFR must be at least 1288490188
  (2) interface Virtual-Template plim qos input map ip precedence precedence-value4 must be a multiple of 2
  (3) interface Virtual-Template plim qos input map ip precedence precedence-value5 must be exactly 2
  (4) interface Virtual-Template plim qos input map ip precedence precedence-value6 must not exceed 3
- **P1651** holdout (ospfv3):
  (1) interface Virtual-Template ospfv3 cost-config dynamic hysteresis threshold must be at least 39321
  (2) interface Virtual-Template ospfv3 cost-config dynamic weight L2-factor value must be a multiple of 25
  (3) interface Virtual-Template ospfv3 cost-config dynamic weight latency value must be exactly 33
  (4) interface Virtual-Template ospfv3 cost-config dynamic weight resources value must not exceed 50

## 3. Batch order

0. This plan (written before generating).
1. **Holdout-v351** — RS from P1650/P1651 only, split
   `held_out_v351`, zero prompt overlap against every
   v1–v349 file, gated in-generator.
2. **RS Virtual-Template native residue** — profiles
   P1650–P1641 (part `rs_vt_native`), prompt-deduped against
   ALL prior files + holdout-v351.
3. **RS ospfv3-under-Virtual-Template residue** — profiles
   P1642–P1649 (part `rs_vt_ospfv3`), prompt-deduped against
   ALL prior files + holdout-v351 + the native part.
4. **Finalize (staging)** — additions assembly into the
   staging dir, manifest_v351_addendum.json,
   BUILD_V351_LOG.md completion. NO corpus write, NO git
   commit/push, NO coverage refresh.

Split quota: the v318/v341 precedent sets the RS split quota
to the rule count per part (9 -> quota 9; 75 -> quota 75), so
the realized split is expected to be about train 1,176 / dev
84 in total (scenario groups are 5-question blocks; the first
groups in hash order fill the dev quota).

Generator: `gen_corpus_v351.py` in hidden_files/v351probe/
(adapted from the v347 staging generator — same RS method —
with output paths redirected to the staging dir,
version/profile/part tokens updated, the 84 residue paths
and fixed rule specs of §1/§2 baked in as explicit literals
in specs_v351.json by emit_v351.py, split quotas 9 and 75,
and finalize rewritten to stage the additions + manifest
without corpus writes or coverage runs). Verifiers:
`verify_v351_common.py`, `verify_v351_rs.py`,
`verify_v351_holdout.py`, `check_staged.py` in
hidden_files/v351probe/ (adapted from the v347 verifiers,
re-pointed at the staged files; the RS verifier's profile
sets are {P1650..P1641} for the native part and
{P1642..P1649} for the ospfv3 part, and the holdout
verifier's is {P1650, P1651}).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson
  library -> PM-only. The 101 Virtual-Template NO-GO classes
  of the v206 probe remain excluded. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST**: remains in force for
  L2LISP-subinterface and MFR-subinterface, whose companion
  parents are reserved holdout lists; never touched in this
  tranche (the two MFR-named leaves in supply 1 are leaves
  under Virtual-Template backup/uplink-extension, not the
  MFR-subinterface list).
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

