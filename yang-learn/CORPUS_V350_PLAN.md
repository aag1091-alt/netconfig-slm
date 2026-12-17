# Corpus v350 plan — LANE A staging (RS, Port-channel interface-native v186 ground residue, FULL pass under the CURRENT selection rule)

Status: written 2026-12-16 BEFORE any v350 generation, lane A
parallel-lane STAGING mode: all outputs land in the staging dir
`hidden_files/continuous-gen/staging/lane-a/v350/`; nothing is
written to `yang-learn/corpus/` and no git commit/push is made —
the coordinator copies the staged files in, re-runs the overlap
checker against the full on-disk corpus, and commits in version
order. Method: pyang facts only; yangson verdicts only vs the
scoped library UNMODIFIED (RS records carry
`validation: {tool: none}` per v23–v349 RS precedent — no yangson
arbitration applies to profile rules; base ranges are pyang
facts); fresh reserved holdout generated FIRST with zero prompt
overlap vs every earlier split/holdout/benchmark and vs the
v350 RS records, gated in-generator AND by an independent fresh
checker on the staged files; independent verification per
batch, 0 errors required; drops reported honestly, never
relabeled/padded. $0 spend. NO training, NO Hugging Face
publishing, NO dashboard/coverage refresh in this tranche.

WHY THIS SUPPLY (machine-checked 2026-12-16, derive_v350.py +
derive_out.txt + selected_v350.json in hidden_files/v350probe/,
one supply probed per process; the derivation takes the v186
classes() table from probe_v186_result.json — the GO list of the
v186 yangson arbitration probe — filtered to the 106
interface-native classes (the 191 protocol-subtree GO classes
ospfv3/isis/ip/ipv6 stay deferred per the v186 plan), each class
re-verified present in the pyang wide-facts cache with type
identical to the probe table and must/when-free, 0 mismatches —
the wide-facts-cache fallback of the v345/v349 derivations,
since the chain flags are not needed under the current rule):
106 classes = 79 range / 27 enumeration, matching the v186 plan
§1 / v187 derivation counts. The era RS pass (v187) covered 25
distinct range paths (parsed machine-checked from the
gen_corpus_v187.py P_* path constants, BASE resolved; all 25
present in the v186 table). Under the CURRENT selection rule —
single (non-union) ranges with width at least 6, not previously
RS-covered, with key-target and choice-case range classes
COUNTING as eligible (the v46/v48 precedent and the v337–v349
derivations; the era subset convention is NOT applied) — 36 of
the remaining 54 range classes are eligible and 18 are
excluded: 17 carry two range clauses in their type text (the
11 ios-types cos/exp derived-type leaves `range 0..7 -> uint8
range 0..7` and the 6 private-vlan union leaves `uint16 range
2..1001 | 1006..4094`), so they are not single ranges, and 1
(`lisp/mobility/dynamic-eid/nbr-proxy-reply/requests`, uint8
0..5) has width 5 < 6 — the same leaf yangson dropped in full
in v186. The frontier inventory's ~38-class estimate is
superseded by this machine-checked 36. Note: the eligible set
includes the `backup/interface/MFR` and
`uplink-extension/interface/MFR` leaves — Port-channel backup /
uplink target leaves of the v186 ground, NOT the
MFR-subinterface list, which is never touched (PCS_PARENT_MUST
stands). 36 rules x 15 questions = 540 RS records, under the
~2,000-record single-tranche bound, so the pass is NOT split.
After this tranche the eligible RS supply of the v186
Port-channel interface-native ground is EXHAUSTED under the
current rule (25 v187 + 36 here = 61 of 79 range classes
RS-covered; the 18 rule-excluded classes and the 27 enumeration
classes keep their v186 IV/SR/TE depth only).

Baseline (verified 2026-12-16): corpus v349 complete; train
226,454 / dev 14,620 / holdouts 47,777; coverage 75,194 raw /
39,780 normalized (97.6%). This is a DEPTH tranche over leaves
already evidenced in v186, so coverage is expected to stay
flat — the gain is RS depth, reported as such (the coordinator
confirms coverage at integration; no refresh is run here).

## 1. Source paths (pyang facts, re-verified 2026-12-16)

36 range classes selected from the v186 classes() table, in
probe-table order. All paths are under
`/native/interface/Port-channel`.

- `/native/interface/Port-channel/backup/interface/MFR` — uint32 range 0..2147483647
- `/native/interface/Port-channel/carrier-delay/down/seconds` — uint8 range 0..60
- `/native/interface/Port-channel/carrier-delay/up/seconds` — uint8 range 0..60
- `/native/interface/Port-channel/energywise/level/range` — uint8 range 0..10
- `/native/interface/Port-channel/energywise/level/recurrence/importance/range` — uint16 range 1..100
- `/native/interface/Port-channel/l2protocol-tunnel/drop-threshold/lldp/pps_num` — uint16 range 1..4096
- `/native/interface/Port-channel/l2protocol-tunnel/drop-threshold/point-to-point/lacp/pps_num` — uint16 range 1..4096
- `/native/interface/Port-channel/l2protocol-tunnel/drop-threshold/point-to-point/pagp/pps_num` — uint16 range 1..4096
- `/native/interface/Port-channel/l2protocol-tunnel/drop-threshold/point-to-point/udld/pps_num` — uint16 range 1..4096
- `/native/interface/Port-channel/l2protocol-tunnel/drop-threshold/stp/pps_num` — uint16 range 1..4096
- `/native/interface/Port-channel/l2protocol-tunnel/drop-threshold/vtp/pps_num` — uint16 range 1..4096
- `/native/interface/Port-channel/l2protocol-tunnel/shutdown-threshold/cdp/pps_num` — uint16 range 1..4096
- `/native/interface/Port-channel/l2protocol-tunnel/shutdown-threshold/lldp/pps_num` — uint16 range 1..4096
- `/native/interface/Port-channel/l2protocol-tunnel/shutdown-threshold/point-to-point/lacp/pps_num` — uint16 range 1..4096
- `/native/interface/Port-channel/l2protocol-tunnel/shutdown-threshold/point-to-point/pagp/pps_num` — uint16 range 1..4096
- `/native/interface/Port-channel/l2protocol-tunnel/shutdown-threshold/point-to-point/udld/pps_num` — uint16 range 1..4096
- `/native/interface/Port-channel/l2protocol-tunnel/shutdown-threshold/vtp/pps_num` — uint16 range 1..4096
- `/native/interface/Port-channel/mpls/traffic-eng/backup-path/Tunnel/name` — uint32 range 0..2147483647
- `/native/interface/Port-channel/plim/qos/input/map/ip/precedence/precedence-value1` — uint8 range 0..7
- `/native/interface/Port-channel/plim/qos/input/map/ip/precedence/precedence-value2` — uint8 range 0..7
- `/native/interface/Port-channel/plim/qos/input/map/ip/precedence/precedence-value3` — uint8 range 0..7
- `/native/interface/Port-channel/plim/qos/input/map/ip/precedence/precedence-value4` — uint8 range 0..7
- `/native/interface/Port-channel/plim/qos/input/map/ip/precedence/precedence-value5` — uint8 range 0..7
- `/native/interface/Port-channel/plim/qos/input/map/ip/precedence/precedence-value6` — uint8 range 0..7
- `/native/interface/Port-channel/plim/qos/input/map/ip/precedence/precedence-value7` — uint8 range 0..7
- `/native/interface/Port-channel/plim/qos/input/map/ip/precedence/precedence-value8` — uint8 range 0..7
- `/native/interface/Port-channel/plim/qos/input/queue_new/strict-priority/pause/threshold` — uint8 range 0..99
- `/native/interface/Port-channel/plim/qos/input/queue_new/zero/pause/threshold` — uint8 range 0..99
- `/native/interface/Port-channel/srr-queue/bandwidth/share/weight2` — uint8 range 1..255
- `/native/interface/Port-channel/srr-queue/bandwidth/share/weight3` — uint8 range 1..255
- `/native/interface/Port-channel/srr-queue/bandwidth/share/weight4` — uint8 range 1..255
- `/native/interface/Port-channel/switchport-config/switchport/port-security-config/port-security/maximum-address-config/maximum/maximum` — uint16 range 1..4096
- `/native/interface/Port-channel/switchport-config/switchport/priority/extend/cos` — uint8 range 0..7
- `/native/interface/Port-channel/switchport-config/switchport/private-vlan/trunk/native/vlan/vlans` — uint16 range 1..4094
- `/native/interface/Port-channel/uplink-extension/interface/Loopback` — uint32 range 0..2147483647
- `/native/interface/Port-channel/uplink-extension/interface/MFR` — uint32 range 0..2147483647

Excluded (18): `/native/interface/Port-channel/lisp/mobility/dynamic-eid/nbr-proxy-reply/requests` — uint8 range 0..5; `/native/interface/Port-channel/plim/qos/input/map/cos/cos-list/cos-value1` — ios-types:cos-type range 0..7 -> uint8 range 0..7; `/native/interface/Port-channel/plim/qos/input/map/cos/cos-list/cos-value2` — ios-types:cos-type range 0..7 -> uint8 range 0..7; `/native/interface/Port-channel/plim/qos/input/map/cos/cos-list/cos-value3` — ios-types:cos-type range 0..7 -> uint8 range 0..7; `/native/interface/Port-channel/plim/qos/input/map/cos/cos-list/cos-value4` — ios-types:cos-type range 0..7 -> uint8 range 0..7; `/native/interface/Port-channel/plim/qos/input/map/cos/cos-list/cos-value5` — ios-types:cos-type range 0..7 -> uint8 range 0..7; `/native/interface/Port-channel/plim/qos/input/map/cos/cos-list/cos-value6` — ios-types:cos-type range 0..7 -> uint8 range 0..7; `/native/interface/Port-channel/plim/qos/input/map/cos/cos-list/cos-value7` — ios-types:cos-type range 0..7 -> uint8 range 0..7; `/native/interface/Port-channel/plim/qos/input/map/cos/cos-list/cos-value8` — ios-types:cos-type range 0..7 -> uint8 range 0..7; `/native/interface/Port-channel/plim/qos/input/map/cos/cos-range/end-range-val` — ios-types:cos-type range 0..7 -> uint8 range 0..7; `/native/interface/Port-channel/plim/qos/input/map/cos/cos-range/start-range-val` — ios-types:cos-type range 0..7 -> uint8 range 0..7; `/native/interface/Port-channel/plim/qos/input/map/mpls/exp/exp` — ios-types:exp-type range 0..7 -> uint8 range 0..7; `/native/interface/Port-channel/switchport-config/switchport/private-vlan/association/host/primary-range` — uint16 range 2..1001 | 1006..4094; `/native/interface/Port-channel/switchport-config/switchport/private-vlan/association/host/secondary-range` — uint16 range 2..1001 | 1006..4094; `/native/interface/Port-channel/switchport-config/switchport/private-vlan/association/mapping/primary-range` — uint16 range 2..1001 | 1006..4094; `/native/interface/Port-channel/switchport-config/switchport/private-vlan/host-association/primary-range` — uint16 range 2..1001 | 1006..4094; `/native/interface/Port-channel/switchport-config/switchport/private-vlan/host-association/secondary-range` — uint16 range 2..1001 | 1006..4094; `/native/interface/Port-channel/switchport-config/switchport/private-vlan/mapping/primary-range` — uint16 range 2..1001 | 1006..4094.

Predicate vocabulary (v271 style): cap, floor, multiple,
exactly. Rule design (fixed BEFORE generation, deterministic):
predicate type rotates cap -> floor -> multiple -> exactly by
class index in table order; cap threshold = lo +
max(1, 3*span/5), floor threshold = lo + max(1, 2*span/5),
multiple = first multiplier of [1000, 500, 100, 50, 25, 10, 5,
4, 3, 2] with >=3 multiples and >=3 non-multiples in range
(fallback to cap when none qualifies — count disclosed in the
build log), exactly target = lo + span/2; the 15 question
values per rule follow the fixed in-range patterns emitted
into gen_corpus_v350.py (threshold, threshold-1, threshold+1,
bounds, quartiles and midpoints; multiples/non-multiples
spread for multiple rules). Every tested value lies inside
the leaf's base schema range — the profile is always the
stricter constraint. No pair rules in this tranche (the v271
precedent). Every profile targets DISTINCT leaves within
itself (the v23 guard).

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (highest committed
on disk = P1616, grep-verified over the corpus jsonl files).
v350 train = **P1617–P1625** (9 profiles of 4 rules = 36
rules, in §1 table order); v350 holdout = **P1626/P1627**
(reserved — never in any train/dev record; the generator
asserts this). Shape follows the supply (the v341 final-pass
precedent): no leaf is reused to pad the tranche and no
ineligible leaf is admitted to fill it.

Holdout profiles (2 x 4 rules x 15 = 120 total; generated
FIRST; every rule re-predicates one of the first 8 train
leaves (§1 items 1–8) with the NEXT predicate type in the
rotation from its train rule, a different threshold and
different question values — the v23 precedent — so holdout
prompts are disjoint from train prompts by construction as
well as by the zero-overlap gate).

## 3. Batch order

0. This plan (written before generating).
1. **Holdout-v350** — RS from P1626/P1627 only, split
   `held_out_v350`, zero prompt overlap against every v1–v349
   file, gated in-generator.
2. **RS Port-channel native residue** — profiles P1617–P1625
   (part `rs_portchannel_residue`), prompt-deduped against ALL
   prior files + holdout-v350.
3. **Finalize (staging)** — additions assembly into the staging
   dir, manifest_v350_addendum.json, BUILD_V350_LOG.md
   completion. NO corpus write, NO git commit/push, NO
   coverage refresh.

Split quota: the v318/v341 precedent sets the RS split quota
to the rule count (36 rules -> quota 36), so the realized
split is expected to be about train 504 / dev 36
(scenario groups are 5-question blocks; the first groups in
hash order fill the dev quota).

Generator: `gen_corpus_v350.py` in hidden_files/v350probe/
(adapted from the v345 generator template — same RS method —
with output paths redirected to the staging dir,
version/profile/part tokens updated, the 36 residue paths
and fixed rule specs of §1/§2 baked in as explicit literals,
split quota 36, and finalize rewritten to stage the
additions + manifest without corpus writes or coverage runs).
Verifiers: `verify_v350_common.py`, `verify_v350_rs.py`,
`verify_v350_holdout.py` in hidden_files/v350probe/
(adapted from the v345 verifiers, re-pointed at the staged
files; the RS verifier's profile set is {P1617..P1625} and
the holdout verifier's is {P1626, P1627}).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson
  library -> PM-only. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST**: remains in force for
  L2LISP-subinterface and MFR-subinterface — never touched.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).
