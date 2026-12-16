# Corpus v334 plan — DEPTH tranche 331 (RS, FastEthernet interface-native profiles, THIRD pass, FINAL pass over the eligible supply)

Status: written 2026-12-16 BEFORE any v334 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. Supplies are revisited in
first-pass order. Every FourHundredGigE supply in the established
order has had its eligible RS supply exhausted or was fully
RS-covered in its first pass (closed at v332), and the v154
FastEthernet interface-native supply has had two RS passes
(v155 first pass, 24 classes; v333 second pass, 24 classes). The
v154 supply is therefore the next supply with eligible remainder
in that order, in first-pass order.
This tranche is the THIRD and FINAL
RS pass over the v154 FastEthernet interface-native supply:
it RS-targets ALL 21 range classes that remain eligible under the
established selection rule, disjoint from the v155+v333 leaves by
construction (machine-checked in the derivation, §1). After this
tranche the eligible RS supply of the v154 FastEthernet
interface-native tree is EXHAUSTED under the selection rule (the
17 excluded range classes — 1 width<6, 16 multi-range/typedef —
and all 27 enumeration classes keep their v154 IV/SR/TE depth).
RS-only: hand-authored deployment profiles embedded in the
prompt, each rule a declarative predicate over one v154-ground
range leaf, 15 questions per rule, verdicts computed by the
predicate in the generator and re-evaluated independently by
fresh checker code that parses the rule text and the tested
value back out of the prompt. RS records carry
`validation: {tool: none}` — no yangson arbitration applies to
profile rules (v23–v333 RS precedent); the base schema facts
(ranges) come from pyang only, via `gen_corpus_v4.wide_facts` /
the v154 generator's `classes()` table, and every rule's source
path is a real constrained fact in that supply (re-verified
2026-12-16, §1 — the v154 derivation re-run this run in the RS
form: exactly 113 classes, 86 range / 27 enumeration, 77
SR/TE-eligible, 1 PRE_EXCLUDED, matching the v154 derivation; all
21 selected range paths present in the wide facts with types
identical to the §1 values, must/when-free on every leaf, AND
present in the v154 train/dev/holdout records, none among the 48
v155+v333 RS leaves, and the 21 are exactly ALL the eligible classes
remaining in table order after the v155+v333 selections under the
selection rule — machine-checked in derive_v334.py +
derive_out.txt in hidden_files/v334probe/, ALL_CLASSES_OK True).
Selection rule for this pass (unchanged from v281–v333): in
`classes()` table order, single (non-union) ranges with width
at least 6, admitting prompt nouns whose digits are
protocol-inherent or schema-inherent (the interface-type leaves
are spelled as in the schema; the v101/v289/v292 precedents).
SHAPE (disclosed, following the v292 final-pass precedent — the
identical 21-class third/final pass over the GigabitEthernet
supply: the shape follows the supply, no leaf is reused to pad the
tranche to the standard 360 and no ineligible leaf is admitted
to fill it): 21 distinct leaves fill five standard 4-rule train
profiles (20 leaves) plus one final 1-rule train profile, so
this tranche is 21 rules × 15 questions = 315 RS records (not
the standard 360), and the holdout keeps the standard shape,
2 profiles × 4 rules × 15 = 120 records. Every profile targets
DISTINCT leaves within itself (the v23 guard); the 1-rule
profile trivially does. No pair rules are authored in this
tranche: all rules are standalone cap/floor/multiple/exactly
predicates (the v271 precedent). The holdout profiles
re-predicate 8 of the train leaves with different predicates,
thresholds and question values (the v23 precedent), so holdout
prompts are disjoint from train prompts by construction as
well as by the zero-overlap gate. No Codex gate.
Corpus v1–v333 files are FROZEN. All v334 work lands as new
files: `gen_corpus_v334.py`, `corpus/parts_v334/`,
`corpus/train_v334_additions.jsonl`,
`corpus/dev_v334_additions.jsonl`, `corpus/holdout_v334.jsonl`,
`corpus/BUILD_V334_LOG.md`, `corpus/manifest_v334_addendum.json`,
`verify_v334_rs.py`, `verify_v334_holdout.py`,
`verify_v334_common.py`. This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots.

Baseline (verified 2026-12-16 by line count / manifest
accounting): corpus total **215,974 train**, dev 13,850,
holdouts total 45,857. Coverage after v333 (strict,
v3_coverage.py): **75,194 raw / 39,780 normalized** of
154,052 / 68,248 eligible (goal 77,026 raw = 50%; 75,194 =
97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v154,
so coverage is expected to stay flat — the gain is RS depth,
reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-16)

21 range classes selected from the v154 `classes()` table (the
v154 derivation re-run 2026-12-16: exactly 113 classes, 86
range / 27 enumeration, 77 SR/TE-eligible, 1 PRE_EXCLUDED;
every selected path present in transparent form, type/range
identical to the values below, `must=[]` / `when=[]` on every
leaf by the v154 class filter, all 21 present in the v154
records, none among the 48 v155+v333 RS leaves, and the 21 are
exactly all the eligible classes remaining in table order
after the v155+v333 selections under the selection rule above
— machine-checked in derive_v334.py). Prompt nouns spell
schema-inherent interface-type names as in the schema (see
the selection rule above). All paths are under
`/native/interface/FastEthernet`.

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

NOT RS targets in this tranche: the 17 range classes excluded
under the selection rule — 1 width<6
(`lisp/mobility/dynamic-eid/nbr-proxy-reply/requests`, uint8
0..5) and 16 multi-range/typedef classes (the 8 plim cos
cos-value classes, the 2 plim cos-range classes, the plim mpls
exp class, and the 5 private-vlan multi-segment range classes)
— and all 27 enumeration classes; they keep their v154
IV/SR/TE depth. The 1 PRE_EXCLUDED class
(`evpn/ethernet-segment/identifier/type/identifier-type`) is
likewise not an RS target. After this tranche no eligible
range class of the v154 supply remains.

Predicate vocabulary (v271 style): cap, floor, multiple,
exactly. Every tested value lies inside the leaf's base schema
range — the profile is always the stricter constraint.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P1390/P1391 v333
holdout — verified by a corpus-wide profile-id scan in
derive_v334.py, highest in use = P1391).
v334 train = **P1392–P1397**; v334 holdout = **P1398/P1399**
(reserved — never in any train/dev record; the generator
asserts this).
Train profiles (6 profiles, 21 rules × 15 = 315 total). Leaf
letters in §1 order: A = mpls administrative-weight, B = mpls
backup-path Tunnel name, C = pagp port-priority, D = plim
precedence-value1, E = precedence-value2, F = precedence-value3,
G = precedence-value4, H = precedence-value5, I =
precedence-value6, J = precedence-value7, K = precedence-value8,
L = plim strict-priority pause threshold, M = plim zero pause
threshold, N = srr-queue share weight2, O = srr-queue share
weight3, Pp = srr-queue share weight4, Q = switchport
port-security max-addresses, R = switchport private-vlan trunk
native vlans, S = uplink-extension CEM-ACR, T = uplink-extension
Loopback, U = uplink-extension MFR. Rule design carried from
v292 (the identical 21-class GigabitEthernet third/final-pass
design) unchanged — predicates, thresholds and question values
are the v292 third-pass design applied to the FastEthernet
leaves in §1 order (identical relative paths and ranges).

- **P1392 fastethernet mpls pagp precedence third pass standard**:
  (1) A cap 2000000000; (2) B floor 1000000; (3) C multiple
  of 10; (4) D exactly 3.
- **P1393 fastethernet plim precedence third pass standard**:
  (1) E cap 5; (2) F floor 2; (3) G exactly 4; (4) H cap 6.
- **P1394 fastethernet plim precedence queue third pass standard**:
  (1) I floor 1; (2) J exactly 6; (3) K cap 4; (4) L multiple
  of 9.
- **P1395 fastethernet plim queue srr third pass standard**:
  (1) M cap 50; (2) N floor 50; (3) O multiple of 10; (4) Pp
  exactly 100.
- **P1396 fastethernet switchport uplink third pass standard**:
  (1) Q cap 2048; (2) R floor 1000; (3) S multiple of 10;
  (4) T exactly 1000000.
- **P1397 fastethernet uplink third pass final standard**:
  (1) U cap 1000000.

Holdout profiles (2 × 4 rules × 15 = 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold from its train rule — the v23 precedent):

- **P1398 fastethernet holdout third pass standard**: (1) A floor
  1000000000; (2) B cap 1500000000; (3) D cap 5; (4) L floor 20.
- **P1399 fastethernet holdout third pass relation standard**:
  (1) N cap 200; (2) Q multiple of 100; (3) S floor 100;
  (4) U multiple of 1000000.

Leaf accounting: train rules touch 21 leaf-slots over 21
distinct range leaves (every leaf exactly 1 slot). Holdout
rules touch 8 further leaf-slots over 8 of the train leaves,
each with a different predicate and threshold from its train
rule. The 17 excluded range classes and 27 enumeration classes
are disclosed above as not RS targets.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v334** — RS from P1398/P1399 only, split
   `held_out_v334`, zero prompt overlap against every v1–v333
   file, gated in-generator.
2. **RS FastEthernet interface-native** — profiles P1392–P1397
   (part `rs_fe`).
3. **Finalize** — additions assembly, manifest_v334_addendum
   with strict coverage before/after, BUILD_V334_LOG
   completion, git freeze check on v1–v333 files.

Split quota: RS split quota = 21 (the rule count, the v292
precedent), so the realized split is expected to be train 290 /
dev 25.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V334_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

Generator: `gen_corpus_v334.py` (adapted from
gen_corpus_v333.py; disclosed adaptations: version v333 → v334
throughout, profile ids P1384-P1389/P1390/P1391 → P1392-P1397 train /
P1398/P1399 holdout, the 24 v333 source paths replaced with the
21 third/final-pass range-class paths of §1 (the v154
FastEthernet leaves) and the §2 profile design (carried from
v292, the identical 21-class GigabitEthernet third/final-pass
design, applied to the FastEthernet counterparts — identical
relative paths and ranges) authored for those ranges, RS split
quota 24 → 21, finalize base-file set extended through v333,
coverage dir v333cov → v334cov, tranche 330 → 331, RS precedent
lists extended through v333, the finalize blocker text updated
for the FastEthernet interface-native third/final RS pass: the
B1 tail now states that ALL 21 remaining eligible range classes
of the v154 supply are in scope for RS in v334 (third/final
pass; v155 covered the first 24 and v333 the next 24 of the 69
eligible classes, the 113 GO classes were built for IV/SR/TE in
v154; no eligible classes remain after this pass, and the 17
range classes excluded under the selection rule (1 width<6, 16
multi-range/typedef) and all 27 enumeration classes keep that
depth and are not RS targets here)). The adapted generator is
diffed against gen_corpus_v333.py (normalizing the renamed
tokens) before any generation; the only differences are the
intended version/profile/supply/shape changes above.
Verifiers: `verify_v334_common.py`, `verify_v334_holdout.py`,
`verify_v334_rs.py` (adapted from the v333 verifiers, same token
changes, with the RS verifier's profile set {P1392, P1393,
P1394, P1395, P1396, P1397} and the holdout verifier's
{P1398, P1399}).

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
