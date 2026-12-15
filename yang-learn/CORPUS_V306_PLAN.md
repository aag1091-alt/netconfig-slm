# Corpus v306 plan — DEPTH tranche 303 (RS, FortyGigabitEthernet interface-native profiles, THIRD pass, FINAL pass over the eligible supply)

Status: written 2026-12-15 BEFORE any v306 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v305 completed the SECOND RS
pass over the v114 FortyGigabitEthernet interface-native supply and
its log named the next frontier: the third RS pass over that supply
(20 eligible classes remained). This tranche is the THIRD and FINAL
RS pass over the v114 supply: it RS-targets ALL 20 range classes
that remain eligible under the established selection rule, disjoint
from the v115 first pass and the v305 second pass by construction
(machine-checked in the derivation, §1). After this tranche the
eligible RS supply of the v114 FortyGigabitEthernet tree is
EXHAUSTED under the selection rule (the remaining 17 range leaves
are the width<6 / multi-range / typedef-chained leaves, excluded
until a rule covers them).
RS-only: hand-authored deployment profiles embedded in the
prompt, each rule a declarative predicate over one v114-ground
range leaf, 15 questions per rule, verdicts computed by the
predicate in the generator and re-evaluated independently by
fresh checker code that parses the rule text and the tested
value back out of the prompt. RS records carry
`validation: {tool: none}` — no yangson arbitration applies to
profile rules (v23–v305 RS precedent); the base schema facts
(ranges) come from pyang only, via `gen_corpus_v4.wide_facts` /
the v114 generator's `classes()` table, and every rule's source
path is a real constrained fact in that supply (re-verified
2026-12-15, §1 — the v114 derivation re-run this run: exactly 112
classes, 85 range / 27 enumeration, 76 SR/TE-eligible, 1
PRE_EXCLUDED, matching the v114 derivation; all 20 selected range
paths present in the wide facts with types identical to the §1
values, must/when-free on every leaf, AND present in the v114
train/dev/holdout records, none among the 48 v115+v305 RS leaves,
and the 20 are exactly ALL the eligible classes remaining in
table order after the v305 selection under the selection rule —
machine-checked in derive_v306.py + derive_out.txt in
hidden_files/v306probe/, ALL_CLASSES_OK True).
Selection rule for this pass (unchanged from v281–v305): in
`classes()` table order, single (non-union) ranges with width
at least 6, admitting prompt nouns whose digits are
protocol-inherent or schema-inherent (precedence-value1..8 and
weight2/3/4 are spelled as in the schema; the v289/v290/v292
precedents). The eight precedence-value leaves (uint8 0..7,
width 7, above the floor) carry cap/floor/exactly rules only in
this tranche — no multiple predicate is authored over them,
because the established 15-value multiple pattern cannot stay
inside those ranges (the v299 precedent). The queue
pause-threshold leaf K (0..99) carries a multiple-of-9 rule
(9 is chosen so 10×9=90 stays in range, the v299 precedent).
SHAPE (standard): 20 distinct leaves fill five standard 4-rule
train profiles, so this tranche is 20 rules × 15 questions = 300
RS records, and the holdout keeps the standard shape, 2 profiles
× 4 rules × 15 = 120 records. Every profile targets DISTINCT
leaves within itself (the v23 guard); no leaf is reused within or
across train profiles. No pair rules are authored in this
tranche: all rules are standalone cap/floor/multiple/exactly
predicates (the v271 precedent). The holdout profiles
re-predicate 8 of the train leaves with different predicates,
thresholds and question values (the v23 precedent), so holdout
prompts are disjoint from train prompts by construction as
well as by the zero-overlap gate. No Codex gate.
Corpus v1–v305 files are FROZEN. All v306 work lands as new
files: `gen_corpus_v306.py`, `corpus/parts_v306/`,
`corpus/train_v306_additions.jsonl`,
`corpus/dev_v306_additions.jsonl`, `corpus/holdout_v306.jsonl`,
`corpus/BUILD_V306_LOG.md`, `corpus/manifest_v306_addendum.json`,
`verify_v306_rs.py`, `verify_v306_holdout.py`,
`verify_v306_common.py`. This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots.

Baseline (verified 2026-12-15 by line count / manifest
accounting): corpus total **208,794 train**, dev 13,305,
holdouts total 42,797. Coverage after v305 (strict,
v3_coverage.py): **75,194 raw / 39,780 normalized** of
154,052 / 68,248 eligible (goal 77,026 raw = 50%; 75,194 =
97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v114,
so coverage is expected to stay flat — the gain is RS depth,
reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-15)

20 range classes selected from the v114 `classes()` table (the
v114 derivation re-run 2026-12-15: exactly 112 classes, 85
range / 27 enumeration, 76 SR/TE-eligible, 1 PRE_EXCLUDED;
every selected path present in transparent form, type/range
identical to the values below, `must=[]` / `when=[]` on every
leaf by the v114 class filter, all 20 present in the v114
records, none among the 48 v115+v305 RS leaves, and the 20 are
exactly all the eligible classes remaining in table order
after the v305 selection under the selection rule above —
machine-checked in derive_v306.py). Prompt nouns spell
schema-inherent digits as in the schema (see the selection
rule above). All paths are under
`/native/interface/FortyGigabitEthernet`.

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
the v114 supply — the width<6
`lisp/mobility/dynamic-eid/nbr-proxy-reply/requests` leaf
(uint8 0..5), the 11 typedef-chained cos/exp leaves and the 5
multi-range private-vlan leaves (all excluded at plan time
under this rule, unchanged from v281–v305) — and all 27
enumeration classes of the v114 GO set; they keep their v114
IV/SR/TE depth.

Predicate vocabulary (v271 style): cap, floor, multiple,
exactly. Every tested value lies inside the leaf's base schema
range — the profile is always the stricter constraint.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P1205/P1206 v305
holdout — verified by a corpus-wide profile-id scan in
derive_v306.py, highest in use = P1206).
v306 train = **P1207–P1211**; v306 holdout = **P1212/P1213**
(reserved — never in any train/dev record; the generator
asserts this).
Train profiles (5 profiles, 20 rules × 15 = 300 total). Leaf
letters in §1 order: A = mpls backup-path Tunnel name, B = pagp
port-priority, C = plim precedence-value1, D = plim
precedence-value2, E = plim precedence-value3, F = plim
precedence-value4, G = plim precedence-value5, H = plim
precedence-value6, I = plim precedence-value7, J = plim
precedence-value8, K = plim strict-priority pause threshold,
L = plim zero pause threshold, M = srr-queue share weight2,
N = srr-queue share weight3, O = srr-queue share weight4, P =
switchport port-security max-addresses, Q = switchport
private-vlan trunk native vlans, R = uplink-extension
interface CEM-ACR, S = uplink-extension interface Loopback,
T = uplink-extension interface MFR. Rule design carried from
v299 (the identical TenGigabitEthernet third-pass design) by
leaf, shifted by the one leaf (mpls administrative-weight)
that v305 already covered in its second pass — predicates,
thresholds and question values are the earlier-pass designs
applied to the FortyGigabitEthernet leaves (the v305
precedent).

- **P1207 fortygig mpls pagp precedence third pass standard**: (1) A floor
  1000000; (2) B multiple of 10; (3) C exactly 3; (4) D cap 5.
- **P1208 fortygig plim precedence third pass standard**: (1) E floor
  2; (2) F exactly 4; (3) G cap 6; (4) H floor 1.
- **P1209 fortygig plim precedence queue third pass standard**: (1) I exactly
  6; (2) J cap 4; (3) K multiple of 9; (4) L cap 50.
- **P1210 fortygig plim queue srr-queue third pass standard**: (1) M floor
  50; (2) N multiple of 10; (3) O exactly 100; (4) P cap 2048.
- **P1211 fortygig switchport uplink third pass standard**: (1) Q floor
  1000; (2) R multiple of 10; (3) S exactly 1000000; (4) T cap
  1000000.

Holdout profiles (2 × 4 rules × 15 = 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold from its train rule — the v23 precedent):

- **P1212 fortygig holdout third pass standard**: (1) A cap
  1500000000; (2) C cap 5; (3) K floor 20; (4) M cap 200.
- **P1213 fortygig holdout third pass relation standard**: (1) P
  multiple of 100; (2) R floor 100; (3) T multiple of 1000000;
  (4) J floor 2.

Leaf accounting: train rules touch 20 leaf-slots over 20
distinct range leaves (every leaf exactly 1 slot). Holdout
rules touch 8 further leaf-slots over 8 of the train leaves,
each with a different predicate and threshold from its train
rule. The other 17 range leaves and the 27 enumeration classes
are disclosed above as not RS targets in this tranche.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v306** — RS from P1212/P1213 only, split
   `held_out_v306`, zero prompt overlap against every v1–v305
   file, gated in-generator.
2. **RS FortyGigabitEthernet interface-native** — profiles
   P1207–P1211 (part `rs_fgi`).
3. **Finalize** — additions assembly, manifest_v306_addendum
   with strict coverage before/after, BUILD_V306_LOG
   completion, git freeze check on v1–v305 files.

Split quota: RS split quota = 20 (the rule count, the v292
precedent), so the realized split is expected to be train 280 /
dev 20.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V306_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

Generator: `gen_corpus_v306.py` (adapted from
gen_corpus_v305.py; disclosed adaptations: version v305 → v306
throughout, profile ids P1199–P1204/P1205/P1206 → P1207–P1211
train / P1212/P1213 holdout, the 24 v305 source paths replaced
with the 20 third/final-pass range-class paths of §1 and the §2
profile design authored for those ranges, RS split quota 24 →
20, finalize base-file set extended through v305, coverage dir
v305cov → v306cov, tranche 302 → 303, RS precedent lists
extended through v305, the finalize blocker text updated for
the FortyGigabitEthernet interface-native third/final RS pass).
The adapted generator is diffed against gen_corpus_v305.py
(normalizing the renamed tokens) before any generation; the
only differences are the intended version/profile/supply/shape
changes above.
Verifiers: `verify_v306_common.py`, `verify_v306_holdout.py`,
`verify_v306_rs.py` (adapted from the v305 verifiers, same token
changes, with the RS verifier's profile set
{P1207, P1208, P1209, P1210, P1211} and the holdout verifier's
{P1212, P1213}).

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
