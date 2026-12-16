# Corpus v327 plan — DEPTH tranche 324 (RS, FourHundredGigE interface-native profiles, THIRD pass, FINAL pass over the eligible supply)

Status: written 2026-12-16 BEFORE any v327 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. Supplies are revisited in
first-pass order. v326 completed the SECOND RS pass over the v144
FourHundredGigE interface-native supply and its log named the next
frontier: the third RS pass over that supply. This tranche is the
THIRD and FINAL RS pass over the v144 supply: it RS-targets ALL 19
range classes that remain eligible under the established selection
rule, disjoint from the v145 first pass and the v326 second pass by
construction (machine-checked in the derivation, §1). After this
tranche the eligible RS supply of the v144 FourHundredGigE tree is
EXHAUSTED under the selection rule (the remaining 17 range leaves
are the width<6 / multi-range / typedef-chained leaves, excluded
until a rule covers them).
RS-only: hand-authored deployment profiles embedded in the
prompt, each rule a declarative predicate over one v144-ground
range leaf, 15 questions per rule, verdicts computed by the
predicate in the generator and re-evaluated independently by
fresh checker code that parses the rule text and the tested
value back out of the prompt. RS records carry
`validation: {tool: none}` — no yangson arbitration applies to
profile rules (v23–v326 RS precedent); the base schema facts
(ranges) come from pyang only, via `gen_corpus_v4.wide_facts` /
the v144 generator's `classes()` table, and every rule's source
path is a real constrained fact in that supply (re-verified
2026-12-16, §1 — the v144 derivation re-run this run in the RS
form: exactly 111 classes, 84 range / 27 enumeration, 75
SR/TE-eligible, 1 PRE_EXCLUDED, matching the v144 derivation;
all 19 selected range paths present in the wide facts with types
identical to the §1 values, must/when-free on every leaf, AND
present in the v144 train/dev/holdout records, none among the 48
v145+v326 RS leaves, and the 19 are exactly ALL the eligible
classes remaining in table order after the v326 selection under
the selection rule — machine-checked in derive_v327.py +
derive_out.txt in hidden_files/v327probe/, ALL_CLASSES_OK True).
Selection rule for this pass (unchanged from v281–v326): in
`classes()` table order, single (non-union) ranges with width
at least 6, admitting prompt nouns whose digits are
protocol-inherent or schema-inherent (precedence-value1..8 and
weight2/3/4 are spelled as in the schema; the v289/v290/v292
precedents). The eight precedence-value leaves (uint8 0..7,
width 7, above the floor) carry cap/floor/exactly rules only in
this tranche — no multiple predicate is authored over them,
because the established 15-value multiple pattern cannot stay
inside those ranges (the v289/v290/v292 precedent). The queue
strict-priority pause-threshold leaf J (0..99) carries a
multiple-of-9 rule (9 is chosen so 10×9=90 stays in range, the
v292 precedent).
SHAPE (disclosed, following the v290/v292/v313 final-partial
precedent — the shape follows the supply, no leaf is reused to
pad the tranche to the standard 360 and no ineligible leaf is
admitted to fill it): 19 distinct leaves fill four standard
4-rule train profiles (16 leaves) plus one final 3-rule train
profile (the last 3 leaves), so this tranche is 19 rules × 15
questions = 285 RS records (not the standard 360), and the
holdout keeps the standard shape, 2 profiles × 4 rules × 15 =
120 records. Every profile targets DISTINCT leaves within
itself (the v23 guard). No pair rules are authored in this
tranche: all rules are standalone cap/floor/multiple/exactly
predicates (the v271 precedent). The holdout profiles
re-predicate 8 of the train leaves with different predicates,
thresholds and question values (the v23 precedent), so holdout
prompts are disjoint from train prompts by construction as
well as by the zero-overlap gate. No Codex gate.
Corpus v1–v326 files are FROZEN. All v327 work lands as new
files: `gen_corpus_v327.py`, `corpus/parts_v327/`,
`corpus/train_v327_additions.jsonl`,
`corpus/dev_v327_additions.jsonl`, `corpus/holdout_v327.jsonl`,
`corpus/BUILD_V327_LOG.md`, `corpus/manifest_v327_addendum.json`,
`verify_v327_rs.py`, `verify_v327_holdout.py`,
`verify_v327_common.py`. This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots.

Baseline (verified 2026-12-16 by line count / manifest
accounting): corpus total **214,189 train**, dev 13,715,
holdouts total 45,092. Coverage after v326 (strict,
v3_coverage.py): **75,194 raw / 39,780 normalized** of
154,052 / 68,248 eligible (goal 77,026 raw = 50%; 75,194 =
97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v144,
so coverage is expected to stay flat — the gain is RS depth,
reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-16)

19 range classes selected from the v144 `classes()` table (the
v144 derivation re-run 2026-12-16: exactly 111 classes, 84
range / 27 enumeration, 75 SR/TE-eligible, 1 PRE_EXCLUDED;
every selected path present in transparent form, type/range
identical to the values below, `must=[]` / `when=[]` on every
leaf by the v144 class filter, all 19 present in the v144
records, none among the 48 v145+v326 RS leaves, and the 19 are
exactly all the eligible classes remaining in table order
after the v326 selection under the selection rule above —
machine-checked in derive_v327.py). Prompt nouns spell
schema-inherent digits as in the schema (see the selection
rule above). All paths are under
`/native/interface/FourHundredGigE`.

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
the v144 supply — the width<6
`lisp/mobility/dynamic-eid/nbr-proxy-reply/requests` leaf
(uint8 0..5), the 11 typedef-chained cos/exp leaves and the 5
multi-range private-vlan leaves (all excluded at plan time
under this rule, unchanged from v281–v326) — and all 27
enumeration classes of the v144 GO set; they keep their v144
IV/SR/TE depth. The 1 PRE_EXCLUDED class
(`evpn/ethernet-segment/identifier/type/identifier-type`) is
likewise not an RS target.

Predicate vocabulary (v271 style): cap, floor, multiple,
exactly. Every tested value lies inside the leaf's base schema
range — the profile is always the stricter constraint.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P1344/P1345 v326
holdout — verified by a corpus-wide profile-id scan in
derive_v327.py, highest in use = P1345).
v327 train = **P1346–P1350**; v327 holdout = **P1351/P1352**
(reserved — never in any train/dev record; the generator
asserts this).
Train profiles (4 × 4 rules × 15 + 1 × 3 rules × 15 = 285
total). Leaf letters in §1 order: A = pagp port-priority, B =
plim precedence-value1, C = plim precedence-value2, D = plim
precedence-value3, E = plim precedence-value4, F = plim
precedence-value5, G = plim precedence-value6, H = plim
precedence-value7, I = plim precedence-value8, J = plim
strict-priority pause threshold, K = plim zero pause
threshold, L = srr-queue share weight2, M = srr-queue share
weight3, N = srr-queue share weight4, O = switchport
port-security max-addresses, P = switchport private-vlan trunk
native vlans, Q = uplink-extension interface CEM-ACR, R =
uplink-extension interface Loopback, S = uplink-extension
interface MFR. Rule design carried from v320 (the identical
TwoHundredGigE final-pass design, itself carried from v313) —
the predicates, thresholds and question values of the
v320 rules for the corresponding leaves are applied
unchanged to the FourHundredGigE leaves in §1 order.

- **P1346 fourhundredgig pagp precedence third pass standard**:
  (1) A multiple of 10; (2) B exactly 3; (3) C cap 5;
  (4) D floor 2.
- **P1347 fourhundredgig plim precedence third pass standard**:
  (1) E exactly 4; (2) F cap 6; (3) G floor 1; (4) H exactly 6.
- **P1348 fourhundredgig plim queue srr third pass standard**:
  (1) I cap 4; (2) J multiple of 9; (3) K cap 50; (4) L floor 50.
- **P1349 fourhundredgig srr switchport third pass standard**:
  (1) M multiple of 10; (2) N exactly 100; (3) O cap 2048;
  (4) P floor 1000.
- **P1350 fourhundredgig uplink third pass standard**: (1) Q
  multiple of 10; (2) R exactly 1000000; (3) S cap 1000000.

Holdout profiles (2 × 4 rules × 15 = 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold from its train rule — the v23 precedent;
the B/J/L/O rules carry the v320 holdout designs for the
corresponding leaves, the A/K rules reuse the established
floor question-value patterns of the v320 holdout over leaves
of the same ranges):

- **P1351 fourhundredgig holdout third pass standard**: (1) B
  cap 5; (2) J floor 20; (3) L cap 200; (4) O multiple of 100.
- **P1352 fourhundredgig holdout third pass relation
  standard**: (1) Q floor 100; (2) S multiple of 1000000;
  (3) A floor 100; (4) K floor 20.

Leaf accounting: train rules touch 19 leaf-slots over 19
distinct range leaves (every leaf exactly 1 slot). Holdout
rules touch 8 further leaf-slots over 8 of the train leaves,
each with a different predicate and threshold from its train
rule. The other 17 range leaves and the 27 enumeration classes
are disclosed above as not RS targets.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v327** — RS from P1351/P1352 only, split
   `held_out_v327`, zero prompt overlap against every v1–v326
   file, gated in-generator.
2. **RS FourHundredGigE interface-native** — profiles
   P1346–P1350 (part `rs_400g`).
3. **Finalize** — additions assembly, manifest_v327_addendum
   with strict coverage before/after, BUILD_V327_LOG
   completion, git freeze check on v1–v326 files.

Split quota: RS split quota = 19 (the rule count, the v292
precedent), so with the established 5-question scenario groups
the realized split is expected to be train 265 / dev 20.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V327_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

Generator: `gen_corpus_v327.py` (adapted from
gen_corpus_v320.py; disclosed adaptations: version v320 -> v327
throughout, profile ids P1300-P1304/P1305/P1306 -> P1346-P1350 train /
P1351/P1352 holdout, the 19 v320 source paths replaced
with the 19 third/final-pass range-class paths of §1 (the v144
FourHundredGigE counterparts of the v320 leaves, identical relative
paths and ranges) and the §2
profile design (carried from v320 unchanged) authored for those ranges, the RS part name rs_200g -> rs_400g,
RS split quota unchanged at 19,
finalize base-file set extended through v326, coverage dir
v320cov -> v327cov, tranche 317 -> 324, RS precedent lists
extended through v326, the finalize blocker text updated for
the FourHundredGigE interface-native third/final RS pass: the B1 tail now
cites the 61 NO-GO FourHundredGigE classes of the v144 probe and
the ospfv3 multi-area-id-cost rejection list extended with v146).
The adapted
generator is diffed against gen_corpus_v320.py
(normalizing the renamed tokens) before any generation; the
only differences are the intended version/profile/supply/shape
changes above.
Verifiers: `verify_v327_common.py`, `verify_v327_holdout.py`,
`verify_v327_rs.py` (adapted from the v320 verifiers, same token
changes, with the RS verifier's profile set {P1346, P1347,
P1348, P1349, P1350} and the holdout verifier's {P1351,
P1352}).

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
