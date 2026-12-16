# Corpus v339 plan — DEPTH tranche 336 (RS, AppGigabitEthernet interface-native profiles, SECOND pass, FULL-SUPPLY / FINAL pass over the eligible supply)

Status: written 2026-12-16 BEFORE any v339 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. Supplies are revisited in
first-pass order. WHY THIS SUPPLY (machine-checked 2026-12-16,
probe_one.py + derive_v339.py in hidden_files/v339probe/): every
FastEthernet supply is now RS-exhausted — interface-native closed
at v334 (third/final pass), ospfv3 at v337 (fourth/final pass, 99
of 99 range classes), ip at v338 (second/final pass, 34 of 35
range classes, the last width<6), and the two remaining
FastEthernet supplies were re-probed this run and are BOTH
already fully RS-covered in their first passes: isis-under-
FastEthernet (v158 ground: 42 classes, 24 range / 18 enumeration;
v159 RS used all 24 range classes; REMAINING_ELIGIBLE 0) and
ipv6-under-FastEthernet (v162 ground: 11 classes, 9 range / 2
enumeration; v163 RS used all 9 range classes;
REMAINING_ELIGIBLE 0). There is therefore NO unexhausted
FastEthernet supply left in first-pass order, and the next supply
in the global first-pass order is the AppGigabitEthernet
interface-native supply (first pass IV/SR/TE v164, first RS pass
v165, 24 classes) — the supply immediately after FastEthernet in
that order (v164 follows v163). This tranche is the SECOND and
FINAL RS pass over that supply, FULL-SUPPLY: it RS-targets ALL
45 range classes that remain eligible under the established
selection rule, disjoint from the v165 leaves by construction
(machine-checked in the derivation, §1). 45 rules × 15 questions
= 675 RS records (under the ~2,000-record single-tranche bound,
so no split of the pass is needed). After this tranche the
eligible RS supply of the v164 AppGigabitEthernet
interface-native tree is EXHAUSTED under the selection rule (the
17 range classes excluded under the rule — 1 width<6, 16
multi-range/typedef — and all 27 enumeration classes keep their
v164 IV/SR/TE depth).
RS-only: hand-authored deployment profiles embedded in the
prompt, each rule a declarative predicate over one v164-ground
range leaf, 15 questions per rule, verdicts computed by the
predicate in the generator and re-evaluated independently by
fresh checker code that parses the rule text and the tested
value back out of the prompt. RS records carry
`validation: {tool: none}` — no yangson arbitration applies to
profile rules (v23–v338 RS precedent); the base schema facts
(ranges) come from pyang only, via `gen_corpus_v4.wide_facts` /
the v164 generator's `classes()` table, and every rule's source
path is a real constrained fact in that supply (re-verified
2026-12-16, §1 — the v164 derivation re-run this run in the RS
form: exactly 113 classes, 86 range / 27 enumeration, 77
SR/TE-eligible, 1 PRE_EXCLUDED, matching the v164 derivation; all
45 selected range paths present in the wide facts with types
identical to the §1 values, must/when-free on every leaf, AND
present in the v164 train/dev/holdout records, none among the 24
v165 RS leaves, and the 45 are exactly ALL the eligible classes
remaining in table order after the v165 selection under the
selection rule — machine-checked in derive_v339.py +
derive_out.txt in hidden_files/v339probe/, ALL_CLASSES_OK True;
the relative selection is identical, in order, to the v333
selection (24) followed by the v334 selection (21) over the
FastEthernet counterpart supply).
Selection rule for this pass (unchanged from v281–v338): in
`classes()` table order, single (non-union) ranges with width
at least 6, admitting prompt nouns whose digits are
protocol-inherent or schema-inherent (the L2-factor leaves are
spelled as in the schema; the v297/v289/v292 precedents).
SHAPE: 45 distinct leaves fill eleven standard 4-rule train
profiles (44 leaves) plus one final 1-rule train profile, so
this tranche is 45 rules × 15 questions = 675 RS records, and
the holdout keeps the standard shape, 2 profiles × 4 rules × 15
= 120 records. Every profile targets DISTINCT leaves within
itself (the v23 guard); the 1-rule profile trivially does. No
pair rules are authored in this tranche: all rules are
standalone cap/floor/multiple/exactly predicates (the v271
precedent). The holdout profiles re-predicate 8 of the train
leaves with different predicates, thresholds and question values
(the v23 precedent), so holdout prompts are disjoint from train
prompts by construction as well as by the zero-overlap gate. No
Codex gate.
Corpus v1–v338 files are FROZEN. All v339 work lands as new
files: `gen_corpus_v339.py`, `corpus/parts_v339/`,
`corpus/train_v339_additions.jsonl`,
`corpus/dev_v339_additions.jsonl`, `corpus/holdout_v339.jsonl`,
`corpus/BUILD_V339_LOG.md`, `corpus/manifest_v339_addendum.json`,
`verify_v339_rs.py`, `verify_v339_holdout.py`,
`verify_v339_common.py`. This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots. The public coverage data / dashboard
refresh is NOT done in this tranche (it is batched every 5
tranches by the coordinator); coverage is reported from the
last refresh.

Baseline (verified 2026-12-16 by line count / manifest
accounting): corpus total **217,449 train**, dev 13,965,
holdouts total 46,457. Coverage after v338 (strict,
v3_coverage.py, last refresh): **75,194 raw / 39,780 normalized** of
154,052 / 68,248 eligible (goal 77,026 raw = 50%; 75,194 =
97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v164,
so coverage is expected to stay flat — the gain is RS depth,
reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-16)

45 range classes selected from the v164 `classes()` table (the
v164 derivation re-run 2026-12-16: exactly 113 classes, 86
range / 27 enumeration, 77 SR/TE-eligible, 1 PRE_EXCLUDED;
every selected path present in transparent form, type/range
identical to the values below, `must=[]` / `when=[]` on every
leaf by the v164 class filter, all 45 present in the v164
records, none among the 24 v165 RS leaves, and the 45 are
exactly all the eligible classes remaining in table order
after the v165 selection under the selection rule above —
machine-checked in derive_v339.py). Prompt nouns spell
schema-inherent digits as in the schema (see the selection
rule above). All paths are under
`/native/interface/AppGigabitEthernet`.

- `backup/interface/CEM-ACR` — uint8 range 0..255
- `backup/interface/Loopback` — uint32 range 0..2147483647
- `backup/interface/MFR` — uint32 range 0..2147483647
- `carrier-delay/down/msec` — uint16 range 0..1000
- `carrier-delay/down/seconds` — uint8 range 0..60
- `carrier-delay/up/msec` — uint16 range 0..1000
- `carrier-delay/up/seconds` — uint8 range 0..60
- `cts/role-based/sgt-map/sgt` — uint16 range 2..65519
- `energywise/level/recurrence/importance/range` — uint16 range 1..100
- `evpn/ethernet-segment/df-election-new/df-wait-time/wait-time` — uint8 range 0..10
- `evpn/ethernet-segment/df-election/wait-time` — uint8 range 1..10
- `l2protocol-tunnel/drop-threshold/lldp/pps_num` — uint16 range 1..4096
- `l2protocol-tunnel/drop-threshold/point-to-point/lacp/pps_num` — uint16 range 1..4096
- `l2protocol-tunnel/drop-threshold/point-to-point/pagp/pps_num` — uint16 range 1..4096
- `l2protocol-tunnel/drop-threshold/point-to-point/udld/pps_num` — uint16 range 1..4096
- `l2protocol-tunnel/drop-threshold/stp/pps_num` — uint16 range 1..4096
- `l2protocol-tunnel/drop-threshold/vtp/pps_num` — uint16 range 1..4096
- `l2protocol-tunnel/shutdown-threshold/cdp/pps_num` — uint16 range 1..4096
- `l2protocol-tunnel/shutdown-threshold/lldp/pps_num` — uint16 range 1..4096
- `l2protocol-tunnel/shutdown-threshold/point-to-point/lacp/pps_num` — uint16 range 1..4096
- `l2protocol-tunnel/shutdown-threshold/point-to-point/pagp/pps_num` — uint16 range 1..4096
- `l2protocol-tunnel/shutdown-threshold/point-to-point/udld/pps_num` — uint16 range 1..4096
- `l2protocol-tunnel/shutdown-threshold/vtp/pps_num` — uint16 range 1..4096
- `lisp/silent-host/pre-auth/vlan` — uint16 range 1..4094
- `mpls/traffic-eng/administrative-weight` — uint32 range 0..4294967295
- `mpls/traffic-eng/backup-path/Tunnel/name` — uint32 range 0..2147483647
- `pagp/port-priority` — uint8 range 0..255
- `plim/qos/input/map/ip/precedence/precedence-value1` — uint8 range 0..7
- `plim/qos/input/map/ip/precedence/precedence-value2` — uint8 range 0..7
- `plim/qos/input/map/ip/precedence/precedence-value3` — uint8 range 0..7
- `plim/qos/input/map/ip/precedence/precedence-value4` — uint8 range 0..7
- `plim/qos/input/map/ip/precedence/precedence-value5` — uint8 range 0..7
- `plim/qos/input/map/ip/precedence/precedence-value6` — uint8 range 0..7
- `plim/qos/input/map/ip/precedence/precedence-value7` — uint8 range 0..7
- `plim/qos/input/map/ip/precedence/precedence-value8` — uint8 range 0..7
- `plim/qos/input/queue_new/strict-priority/pause/threshold` — uint8 range 0..99
- `plim/qos/input/queue_new/zero/pause/threshold` — uint8 range 0..99
- `srr-queue/bandwidth/share/weight2` — uint8 range 1..255
- `srr-queue/bandwidth/share/weight3` — uint8 range 1..255
- `srr-queue/bandwidth/share/weight4` — uint8 range 1..255
- `switchport-config/switchport/port-security-config/port-security/maxcount/max-addresses` — uint16 range 1..4097
- `switchport-config/switchport/private-vlan/trunk/native/vlan/vlans` — uint16 range 1..4094
- `uplink-extension/interface/CEM-ACR` — uint8 range 0..255
- `uplink-extension/interface/Loopback` — uint32 range 0..2147483647
- `uplink-extension/interface/MFR` — uint32 range 0..2147483647

NOT RS targets in this tranche: the 17 remaining range classes
of the v164 supply excluded under the selection rule — the
width<6 `lisp/mobility/dynamic-eid/nbr-proxy-reply/requests`
leaf (uint8 0..5) and the 16 multi-range/typedef classes (the
8 plim cos-list cos-values, the 2 cos-range bounds, the plim
mpls exp leaf, and the 5 private-vlan multi-range leaves) —
they keep their v164 IV/SR/TE depth, unchanged from
v281–v338; and all 27 enumeration classes of the v164 supply,
which keep their v164 IV/SR/TE depth. The 1 PRE_EXCLUDED class
(`evpn/ethernet-segment/identifier/type/identifier-type`) is
not in the GO set at all.

Predicate vocabulary (v271 style): cap, floor, multiple,
exactly. Every tested value lies inside the leaf's base schema
range — the profile is always the stricter constraint.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P1428/P1429 v338
holdout — verified by a corpus-wide profile-id scan in
derive_v339.py, highest in use = P1429).
v339 train = **P1430–P1441**; v339 holdout = **P1442/P1443**
(reserved — never in any train/dev record; the generator
asserts this).
Train profiles (12 profiles, 45 rules × 15 = 675 total). Leaf
letters in §1 order: A–X = the first 24 leaves (backup
CEM-ACR … lisp silent-host vlan, in §1 order); Y =
mpls traffic-eng administrative-weight, Z = mpls traffic-eng
backup-path Tunnel name, AA = pagp port-priority, AB–AI =
plim precedence-value1–8, AJ = plim strict-priority pause
threshold, AK = plim zero pause threshold, AL = srr-queue
weight2, AM = srr-queue weight3, AN = srr-queue weight4, AO =
switchport port-security max-addresses, AP = switchport
private-vlan trunk native vlans, AQ = uplink-extension
CEM-ACR, AR = uplink-extension Loopback, AS = uplink-extension
MFR. Rule design carried from v333 (its 24 rules, for leaves
A–X) and v334 (its 21 rules, for leaves Y–AS) unchanged —
predicates, thresholds and question values are those designs
applied to the AppGigabitEthernet leaves (the ranges are
identical; only the interface list type in the paths, the
profile ids and the profile titles change, so no prompt can
collide with a v333/v334 record — gated by the dedupe check
against every earlier file).

- **P1430 appgigabitethernet backup carrier full pass standard**: (1) A cap
  200; (2) B floor 1000000; (3) C cap 1000000000; (4) D cap 500.
- **P1431 appgigabitethernet carrier cts full pass standard**: (1) E floor
  10; (2) F multiple of 100; (3) G exactly 30; (4) H floor 10000.
- **P1432 appgigabitethernet energy evpn l2 drop full pass standard**: (1) I floor
  50; (2) J cap 8; (3) K floor 5; (4) L cap 2000.
- **P1433 appgigabitethernet l2 drop full pass standard**: (1) M floor
  1000; (2) N multiple of 100; (3) O cap 3000; (4) Pp-leaf (stp) floor 500.
- **P1434 appgigabitethernet l2 drop shutdown full pass standard**: (1) Q cap
  1000; (2) R floor 2000; (3) S multiple of 250; (4) T cap 3500.
- **P1435 appgigabitethernet l2 shutdown lisp full pass standard**: (1) U floor
  100; (2) V cap 2500; (3) W multiple of 200; (4) X cap 2000.
- **P1436 appgigabitethernet mpls pagp precedence full pass standard**: (1) Y cap
  2000000000; (2) Z floor 1000000; (3) AA multiple of 10; (4) AB exactly 3.
- **P1437 appgigabitethernet plim precedence full pass standard**: (1) AC cap
  5; (2) AD floor 2; (3) AE exactly 4; (4) AF cap 6.
- **P1438 appgigabitethernet plim precedence queue full pass standard**: (1) AG floor
  1; (2) AH exactly 6; (3) AI cap 4; (4) AJ multiple of 9.
- **P1439 appgigabitethernet plim queue srr full pass standard**: (1) AK cap
  50; (2) AL floor 50; (3) AM multiple of 10; (4) AN exactly 100.
- **P1440 appgigabitethernet switchport uplink full pass standard**: (1) AO cap
  2048; (2) AP floor 1000; (3) AQ multiple of 10; (4) AR exactly 1000000.
- **P1441 appgigabitethernet uplink full pass final standard**: (1) AS cap
  1000000.

Holdout profiles (2 × 4 rules × 15 = 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold from its train rule — the v23 precedent;
rule design carried from the v333 holdout):

- **P1442 appgigabitethernet holdout full pass standard**: (1) A floor
  100; (2) D floor 100; (3) I cap 75; (4) L floor 500.
- **P1443 appgigabitethernet holdout full pass relation standard**: (1) C
  floor 500000000; (2) F cap 800; (3) Pp-leaf (stp) cap 3000; (4) X floor 1000.

Leaf accounting: train rules touch 45 leaf-slots over 45
distinct range leaves (every leaf exactly 1 slot). Holdout
rules touch 8 further leaf-slots over 8 of the train leaves,
each with a different predicate and threshold from its train
rule. The 17 rule-excluded range classes and the 27
enumeration classes are disclosed above as not RS targets.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v339** — RS from P1442/P1443 only, split
   `held_out_v339`, zero prompt overlap against every v1–v338
   file, gated in-generator.
2. **RS AppGigabitEthernet interface-native** — profiles P1430–P1441
   (part `rs_app`).
3. **Finalize** — additions assembly, manifest_v339_addendum
   with strict coverage before/after, BUILD_V339_LOG
   completion, git freeze check on v1–v338 files.

Split quota: the v318 precedent sets the RS split quota to the
rule count (45 rules → quota 45), so the realized split is
expected to be train 630 / dev 45 regardless of hash order
(scenario groups are 5-question blocks; the first groups in
hash order fill the dev quota).

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V339_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin is authorized (Avinash, 2026-12-02); the coverage
Pages / dashboard refresh is NOT done in this tranche (batched
by the coordinator), and the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

Generator: `gen_corpus_v339.py` (adapted from
gen_corpus_v333.py with the v334 profiles spliced in; disclosed
adaptations: version v333 → v339 throughout, profile ids
P1384-P1389/P1390/P1391 → P1430-P1435 train / P1442/P1443 holdout
plus the spliced v334 train profiles P1392-P1397 → P1436-P1441,
interface list type FastEthernet → AppGigabitEthernet in all 45
source paths, supply v164 (first pass v165) replacing the
FastEthernet counterpart supply v154/v155, the v334 second
block of 21 leaves (its P_A–P_U) renamed to P_Y/P_Z/P_AA–P_AS
with nouns renamed likewise and spliced after the first 24
leaves, part name rs_fe → rs_app, split quota 24 → 45,
finalize base-file set extended through v338, coverage dir
v333cov → v339cov, tranche 330 → 336, RS precedent lists
extended through v338, the finalize blocker text updated for
the AppGigabitEthernet interface-native second/final
full-supply RS pass: the B1 tail now cites the 63 NO-GO
AppGigabitEthernet classes of the v164 probe and the ospfv3
multi-area-id-cost rejection list extended with v166).
The adapted generator is diffed against gen_corpus_v333.py
(normalizing the renamed tokens) before any generation; the
only differences are the intended version/profile/supply/shape
changes above.
Verifiers: `verify_v339_common.py`, `verify_v339_holdout.py`,
`verify_v339_rs.py` (adapted from the v333 verifiers, same
token changes, with the RS verifier's profile set
{P1430, P1431, P1432, P1433, P1434, P1435, P1436, P1437, P1438, P1439, P1440, P1441} and the holdout verifier's
{P1442, P1443}).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson
  library → PM-only. The same absence holds for the
  modules/classes documented in v61/v65/v72/v76/v78/v80/v84/
  v86/v88/v90/v92/v93, the 21 NO-GO classes of the v270 probe,
  the 34 NO-GO classes of the v272 probe, and the 55 NO-GO
  classes of the v280 companion probe. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST** (v235): RESOLVED for
  Port-channel-subinterface by the v280 companion-state
  extension; remains in force for L2LISP-subinterface and
  MFR-subinterface, whose companion parents are reserved
  holdout lists, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).
