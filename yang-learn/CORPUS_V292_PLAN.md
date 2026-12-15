# Corpus v292 plan — DEPTH tranche 289 (RS, GigabitEthernet interface-native profiles, THIRD pass, FINAL pass over the eligible supply)

Status: written 2026-12-14 BEFORE any v292 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v291 completed the second RS
pass over the v93 GigabitEthernet interface-native supply (24
further range classes; cumulative RS depth over 48 of its 86 range
classes). This tranche is the THIRD and FINAL RS pass over that
supply: it RS-targets ALL 21 range classes that remain eligible
under the established selection rule, disjoint from the v94 first
pass and the v291 second pass by construction (machine-checked in
the derivation, §1). After this tranche the eligible RS supply of
the v93 GigabitEthernet tree is EXHAUSTED under the selection rule
(the remaining 17 range leaves are the width<6 / multi-range /
typedef-chained leaves, excluded until a rule covers them).
RS-only: hand-authored deployment profiles embedded in the
prompt, each rule a declarative predicate over one v93-ground
range leaf, 15 questions per rule, verdicts computed by the
predicate in the generator and re-evaluated independently by
fresh checker code that parses the rule text and the tested
value back out of the prompt. RS records carry
`validation: {tool: none}` — no yangson arbitration applies to
profile rules (v23–v291 RS precedent); the base schema facts
(ranges) come from pyang only, via `gen_corpus_v4.wide_facts` /
the v93 generator's `classes()` table, and every rule's source
path is a real constrained fact in that supply (re-verified
2026-12-14, §1 — the v93 derivation re-run this run in the RS
form: exactly 113 classes, 86 range / 27 enumeration, 77
SR/TE-eligible, 1 PRE_EXCLUDED, matching the v93 derivation; all
21 selected range paths present in the wide facts with types
identical to the §1 values, must/when-free on every leaf, AND
present in the v93 train/dev/holdout records, none among the 48
v94+v291 RS leaves, and the 21 are exactly ALL the eligible
classes remaining in table order after the v291 selection under
the selection rule — machine-checked in derive_v292.py +
derive_out.txt in hidden_files/v292probe/, ALL_CLASSES_OK True).
Selection rule for this pass (unchanged from v281–v291): in
`classes()` table order, single (non-union) ranges with width
at least 6, admitting prompt nouns whose digits are
protocol-inherent or schema-inherent (precedence-value1..8 and
weight2/3/4 are spelled as in the schema; the v289/v290
precedence-value / weight precedents). The eight precedence-value
leaves (uint8 0..7, width 7, above the floor) carry
cap/floor/exactly rules only in this tranche — no multiple
predicate is authored over them, because the established
15-value multiple pattern cannot stay inside those ranges (the
v289/v290 precedent). The queue pause-threshold leaf L
(0..99) carries a multiple-of-9 rule (the largest multiple whose
15-value pattern stays inside 0..99 is not required — 9 is
chosen so 10×9=90 stays in range).
SHAPE (disclosed, following the v290 final-partial precedent —
the shape follows the supply, no leaf is reused to pad the
tranche to the standard 360 and no ineligible leaf is admitted
to fill it): 21 distinct leaves fill five standard 4-rule train
profiles (20 leaves) plus one final 1-rule train profile (the
last leaf), so this tranche is 21 rules × 15 questions = 315 RS
records (not the standard 360), and the holdout keeps the
standard shape, 2 profiles × 4 rules × 15 = 120 records. Every
profile targets DISTINCT leaves within itself (the v23 guard);
the 1-rule profile trivially does. No pair rules are authored
in this tranche: all rules are standalone cap/floor/multiple/
exactly predicates (the v271 precedent). The holdout profiles
re-predicate 8 of the train leaves with different predicates,
thresholds and question values (the v23 precedent), so holdout
prompts are disjoint from train prompts by construction as well
as by the zero-overlap gate. No Codex gate.
Corpus v1–v291 files are FROZEN. All v292 work lands as new
files: `gen_corpus_v292.py`, `corpus/parts_v292/`,
`corpus/train_v292_additions.jsonl`,
`corpus/dev_v292_additions.jsonl`, `corpus/holdout_v292.jsonl`,
`corpus/BUILD_V292_LOG.md`, `corpus/manifest_v292_addendum.json`,
`verify_v292_rs.py`, `verify_v292_holdout.py`,
`verify_v292_common.py`. This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots.

Baseline (verified 2026-12-14 by line count / manifest
accounting): corpus total **205,174 train**, dev 13,025,
holdouts total 41,267. Coverage after v291 (strict,
v3_coverage.py): **75,194 raw / 39,780 normalized** of
154,052 / 68,250 eligible (goal 77,026 raw = 50%; 75,194 =
97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v93,
so coverage is expected to stay flat — the gain is RS depth,
reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-14)

21 range classes selected from the v93 `classes()` table (the
v93 derivation re-run 2026-12-14: exactly 113 classes, 86
range / 27 enumeration, 77 SR/TE-eligible, 1 PRE_EXCLUDED;
every selected path present in transparent form, type/range
identical to the values below, `must=[]` / `when=[]` on every
leaf by the v93 class filter, all 21 present in the v93
records, none among the 48 v94+v291 RS leaves, and the 21 are
exactly all the eligible classes remaining in table order
after the v291 selection under the selection rule above —
machine-checked in derive_v292.py). Prompt nouns spell
schema-inherent digits as in the schema (see the selection
rule above). All paths are under `/native/interface/GigabitEthernet`.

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

NOT RS targets in this tranche: the other 17 range classes of
the v93 supply — the width<6 `lisp/mobility/dynamic-eid/nbr-proxy-reply/requests`
leaf (uint8 0..5), the 11 typedef-chained cos/exp leaves and
the 5 multi-range private-vlan leaves (all excluded at plan
time under this rule, unchanged from v281–v291) — and all 27
enumeration classes of the v93 GO set; they keep their v93
IV/SR/TE depth. The 64 NO-GO classes of the v93 probe stay
excluded at plan time.

Predicate vocabulary (v271 style): cap, floor, multiple,
exactly. Every tested value lies inside the leaf's base schema
range — the profile is always the stricter constraint.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P1111/P1112 v291
holdout — verified by a corpus-wide profile-id scan in
derive_v292.py, highest in use = P1112).
v292 train = **P1113–P1118**; v292 holdout = **P1119/P1120**
(reserved — never in any train/dev record; the generator
asserts this).
Train profiles (5 × 4 rules × 15 + 1 × 1 rule × 15 = 315
total). Leaf letters in §1 order: A = mpls traffic-eng
administrative-weight, B = mpls traffic-eng backup-path Tunnel
name, C = pagp port-priority, D = plim precedence-value1, E =
plim precedence-value2, F = plim precedence-value3, G = plim
precedence-value4, H = plim precedence-value5, I = plim
precedence-value6, J = plim precedence-value7, K = plim
precedence-value8, L = plim strict-priority pause threshold,
M = plim zero pause threshold, N = srr-queue share weight2,
O = srr-queue share weight3, P = srr-queue share weight4, Q =
switchport port-security max-addresses, R = switchport
private-vlan trunk native vlans, S = uplink-extension
interface CEM-ACR, T = uplink-extension interface Loopback,
U = uplink-extension interface MFR.

- **P1113 GigabitEthernet mpls pagp precedence standard**: (1) A cap
  2000000000; (2) B floor 1000000; (3) C multiple of 10; (4) D exactly
  3.
- **P1114 GigabitEthernet plim precedence standard**: (1) E cap
  5; (2) F floor 2; (3) G exactly 4; (4) H cap
  6.
- **P1115 GigabitEthernet plim precedence queue standard**: (1) I floor
  1; (2) J exactly 6; (3) K cap 4; (4) L multiple of 9.
- **P1116 GigabitEthernet plim queue srr-queue standard**: (1) M cap
  50; (2) N floor 50; (3) O multiple of 10; (4) P exactly
  100.
- **P1117 GigabitEthernet switchport uplink standard**: (1) Q cap
  2048; (2) R floor 1000; (3) S multiple of 10; (4) T exactly
  1000000.
- **P1118 GigabitEthernet uplink final standard**: (1) U cap
  1000000.

Holdout profiles (2 × 4 rules × 15 = 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold from its train rule — the v23 precedent):

- **P1119 GigabitEthernet holdout third pass standard**: (1) A floor
  1000000000; (2) B cap 1500000000; (3) D cap 5; (4) L floor 20.
- **P1120 GigabitEthernet holdout third pass relation standard**: (1) N cap
  200; (2) Q multiple of 100; (3) S floor
  100; (4) U multiple of 1000000.

Leaf accounting: train rules touch 21 leaf-slots over 21
distinct range leaves (every leaf exactly 1 slot). Holdout
rules touch 8 further leaf-slots over 8 of the train leaves,
each with a different predicate and threshold from its train
rule. The other 17 range leaves and the 27 enumeration classes
are disclosed above as not RS targets.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v292** — RS from P1119/P1120 only, split
   `held_out_v292`, zero prompt overlap against every v1–v291
   file, gated in-generator.
2. **RS GigabitEthernet** — profiles P1113–P1118 (part
   `rs_gi`).
3. **Finalize** — additions assembly, manifest_v292_addendum
   with strict coverage before/after, BUILD_V292_LOG
   completion, git freeze check on v1–v291 files.

Split quota: RS tranches v23–v291 used quota 24 for the
360-record RS part (realized train 335 / dev 25). For this
315-record part the quota is reduced proportionally to 21,
disclosed here: with the established 5-question scenario
groups the realized split is train 290 / dev 25 regardless of
hash order (dev groups accumulate in 5s until the quota is
met: 0,5,10,15,20 are all < 21, so a fifth group lands at 25).

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V292_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

Generator: `gen_corpus_v292.py` (adapted from
gen_corpus_v291.py; disclosed adaptations: version v291 → v292
throughout, profile ids P1105–P1110/P1111/P1112 → P1113–P1118 train /
P1119/P1120 holdout, the 24 v291 source paths replaced with the
21 third-pass range-class paths of §1 and the §2 profile
design authored for those ranges, RS split quota 24 → 21,
finalize base-file set extended through v291, coverage dir
v291cov → v292cov, tranche 288 → 289, RS precedent lists
extended through v291, the finalize blocker text updated for
the GigabitEthernet third (final) RS pass). The adapted
generator is diffed against gen_corpus_v291.py (normalizing the
renamed tokens) before any generation; the only differences
are the intended version/profile/supply/shape changes above.
Verifiers: `verify_v292_common.py`, `verify_v292_holdout.py`,
`verify_v292_rs.py` (adapted from the v291 verifiers, same token
changes, with the RS verifier's profile set {P1113–P1118} and
the holdout verifier's {P1119, P1120}).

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

## 5. After v292

With v292 the GigabitEthernet interface-native subtrees have
RS depth over 69 of the 86 v93 range classes cumulatively
(24 in v94, 24 in v291, 21 here) — every range class eligible
under the established selection rule; the remaining 17
width<6 / multi-range / typedef-chained range leaves stay
excluded until a rule covers them, and the 27 enumeration
classes keep their v93 IV/SR/TE depth. Other supplies with
eligible RS remainders (the other interface types' first-pass
supplies, in the v282–v291 multi-pass pattern), cross-family
compositions, or the L2LISP-subinterface / MFR-subinterface
ground (blocked, Avinash's word required) remain as later
frontiers.
This tranche launches NO training; v292 records land in later
snapshots.
