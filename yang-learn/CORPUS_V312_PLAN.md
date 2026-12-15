# Corpus v312 plan — DEPTH tranche 309 (RS, FiftyGigabitEthernet interface-native profiles, SECOND pass)

Status: written 2026-12-15 BEFORE any v312 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. Supplies are revisited in
first-pass order. The FortyGigabitEthernet supplies were exhausted
at v311 and the FiftyGigabitEthernet interface-native supply is the
next supply with eligible remainder in that order: the
isis-under-FiftyGigabitEthernet supply (v128) was fully RS-covered
in its first pass at v129 (all 24 range classes — the v129 RS leaf
set is set-equal to the v128 range classes, machine-checked in the
derivation) and the ipv6-under-FiftyGigabitEthernet supply (v132)
was fully RS-covered in v133 (all 10 range classes, set-equal,
machine-checked), so both are skipped when their turn comes. This
tranche is the SECOND RS pass over the v124 FiftyGigabitEthernet
interface-native supply: it RS-targets the FIRST 24 of the 45 range
classes that remain eligible under the established selection rule,
disjoint from the v125 leaves by construction (machine-checked in
the derivation, §1). After this tranche 21 eligible classes of the
v124 supply remain for a third pass.
RS-only: hand-authored deployment profiles embedded in the
prompt, each rule a declarative predicate over one v124-ground
range leaf, 15 questions per rule, verdicts computed by the
predicate in the generator and re-evaluated independently by
fresh checker code that parses the rule text and the tested
value back out of the prompt. RS records carry
`validation: {tool: none}` — no yangson arbitration applies to
profile rules (v23–v311 RS precedent); the base schema facts
(ranges) come from pyang only, via `gen_corpus_v4.wide_facts` /
the v124 generator's `classes()` table, and every rule's source
path is a real constrained fact in that supply (re-verified
2026-12-15, §1 — the v124 derivation re-run this run: exactly 113
classes, 86 range / 27 enumeration, 77 SR/TE-eligible, 1
PRE_EXCLUDED, matching the v124 derivation; all 24 selected range
paths present in the wide facts with types identical to the §1
values, must/when-free on every leaf, AND present in the v124
train/dev/holdout records, none among the 24 v125 RS leaves, and
the 24 are exactly the first 24 of the 45 eligible classes
remaining in table order after the v125 selection under the
selection rule — machine-checked in derive_v312.py +
derive_out.txt in hidden_files/v312probe/, ALL_CLASSES_OK True).
Selection rule for this pass (unchanged from v281–v311): in
`classes()` table order, single (non-union) ranges with width
at least 6, admitting prompt nouns whose digits are
protocol-inherent or schema-inherent (the interface-type leaves
are spelled as in the schema; the v101/v289/v292 precedents).
SHAPE (standard): 24 distinct leaves fill six standard 4-rule
train profiles, so this tranche is 24 rules × 15 questions = 360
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
Corpus v1–v311 files are FROZEN. All v312 work lands as new
files: `gen_corpus_v312.py`, `corpus/parts_v312/`,
`corpus/train_v312_additions.jsonl`,
`corpus/dev_v312_additions.jsonl`, `corpus/holdout_v312.jsonl`,
`corpus/BUILD_V312_LOG.md`, `corpus/manifest_v312_addendum.json`,
`verify_v312_rs.py`, `verify_v312_holdout.py`,
`verify_v312_common.py`. This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots.

Baseline (verified 2026-12-15 by line count / manifest
accounting): corpus total **210,259 train**, dev 13,415,
holdouts total 43,442. Coverage after v311 (strict,
v3_coverage.py): **75,194 raw / 39,780 normalized** of
154,052 / 68,248 eligible (goal 77,026 raw = 50%; 75,194 =
97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v124,
so coverage is expected to stay flat — the gain is RS depth,
reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-15)

24 range classes selected from the v124 `classes()` table (the
v124 derivation re-run 2026-12-15: exactly 113 classes, 86
range / 27 enumeration, 77 SR/TE-eligible, 1 PRE_EXCLUDED;
every selected path present in transparent form, type/range
identical to the values below, `must=[]` / `when=[]` on every
leaf by the v124 class filter, all 24 present in the v124
records, none among the 24 v125 RS leaves, and the 24 are
exactly the first 24 eligible classes remaining in table order
after the v125 selection under the selection rule above —
machine-checked in derive_v312.py). Prompt nouns spell
schema-inherent interface-type names as in the schema (see
the selection rule above). All paths are under
`/native/interface/FiftyGigabitEthernet`.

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

NOT RS targets in this tranche: the 21 further eligible range
classes of the v124 supply (they remain for the third pass);
the 17 range classes excluded under the selection rule — 1
width<6 (`lisp/mobility/dynamic-eid/nbr-proxy-reply/requests`,
uint8 0..5) and 16 multi-range/typedef classes (the 10 plim cos
classes, the plim mpls exp class, and the 5 private-vlan
multi-segment range classes) — and all 27 enumeration classes;
they keep their v124 IV/SR/TE depth. The 1 PRE_EXCLUDED class
(`evpn/ethernet-segment/identifier/type/identifier-type`) is
likewise not an RS target.

Predicate vocabulary (v271 style): cap, floor, multiple,
exactly. Every tested value lies inside the leaf's base schema
range — the profile is always the stricter constraint.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P1243/P1244 v311
holdout — verified by a corpus-wide profile-id scan in
derive_v312.py, highest in use = P1244).
v312 train = **P1245–P1250**; v312 holdout = **P1251/P1252**
(reserved — never in any train/dev record; the generator
asserts this).
Train profiles (6 profiles, 24 rules × 15 = 360 total). Leaf
letters in §1 order: A = backup CEM-ACR, B = backup Loopback,
C = backup MFR, D = carrier-delay down msec, E = carrier-delay
down seconds, F = carrier-delay up msec, G = carrier-delay up
seconds, H = cts sgt-map sgt, I = energywise recurrence range,
J = evpn df-wait-time wait-time, K = evpn df-election wait-time,
L = l2protocol lldp drop-threshold, M = l2protocol lacp
drop-threshold, N = l2protocol pagp drop-threshold, O =
l2protocol udld drop-threshold, P = l2protocol stp
drop-threshold, Q = l2protocol vtp drop-threshold, R =
l2protocol cdp shutdown-threshold, S = l2protocol lldp
shutdown-threshold, T = l2protocol lacp shutdown-threshold,
U = l2protocol pagp shutdown-threshold, V = l2protocol udld
shutdown-threshold, W = l2protocol vtp shutdown-threshold,
X = lisp silent-host vlan. Rule design carried from v298 (the
identical TenGigabitEthernet supply design) unchanged —
predicates, thresholds and question values are the v298
second-pass design applied to the FiftyGigabitEthernet leaves.

- **P1245 fiftygig backup carrier second pass standard**: (1) A cap
  200; (2) B floor 1000000; (3) C cap 1000000000; (4) D cap 500.
- **P1246 fiftygig carrier cts second pass standard**: (1) E floor
  10; (2) F multiple of 100; (3) G exactly 30; (4) H cap 60000.
- **P1247 fiftygig energy evpn l2 drop second pass standard**:
  (1) I floor 50; (2) J cap 8; (3) K floor 5; (4) L cap 2000.
- **P1248 fiftygig l2 drop second pass standard**: (1) M floor
  1000; (2) N multiple of 100; (3) O cap 3000; (4) P floor 500.
- **P1249 fiftygig l2 shutdown second pass standard**: (1) Q cap
  1000; (2) R floor 2000; (3) S multiple of 250; (4) T cap 3500.
- **P1250 fiftygig l2 shutdown lisp second pass standard**: (1) U
  floor 100; (2) V cap 2500; (3) W multiple of 200; (4) X cap
  2000.

Holdout profiles (2 × 4 rules × 15 = 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold from its train rule — the v23 precedent):

- **P1251 fiftygig holdout second pass standard**: (1) A floor
  100; (2) D floor 100; (3) H floor 10000; (4) L floor 500.
- **P1252 fiftygig holdout second pass relation standard**: (1) C
  floor 500000000; (2) F cap 800; (3) P cap 3000; (4) X floor
  1000.

Leaf accounting: train rules touch 24 leaf-slots over 24
distinct range leaves (every leaf exactly 1 slot). Holdout
rules touch 8 further leaf-slots over 8 of the train leaves,
each with a different predicate and threshold from its train
rule. The 21 remaining eligible classes, the 17 excluded range
classes and the 27 enumeration classes are disclosed above as
not RS targets in this tranche.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v312** — RS from P1251/P1252 only, split
   `held_out_v312`, zero prompt overlap against every v1–v311
   file, gated in-generator.
2. **RS FiftyGigabitEthernet interface-native** — profiles
   P1245–P1250 (part `rs_50gi`).
3. **Finalize** — additions assembly, manifest_v312_addendum
   with strict coverage before/after, BUILD_V312_LOG
   completion, git freeze check on v1–v311 files.

Split quota: RS split quota = 24 (the rule count, the v292
precedent), so the realized split is expected to be train 335 /
dev 25.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V312_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

Generator: `gen_corpus_v312.py` (adapted from
gen_corpus_v311.py; disclosed adaptations: version v311 → v312
throughout, profile ids P1240–P1242/P1243/P1244 → P1245–P1250
train / P1251/P1252 holdout, the 10 v311 source paths replaced
with the 24 second-pass range-class paths of §1 and the §2
profile design (carried from v298) authored for those ranges,
RS split quota 10 → 24, the RS part name rs_fip → rs_50gi,
finalize base-file set extended through v311, coverage dir
v311cov → v312cov, tranche 308 → 309, RS precedent lists
extended through v311, the finalize blocker text updated for
the FiftyGigabitEthernet interface-native second RS pass). The
adapted generator is diffed against gen_corpus_v311.py
(normalizing the renamed tokens) before any generation; the
only differences are the intended version/profile/supply/shape
changes above.
Verifiers: `verify_v312_common.py`, `verify_v312_holdout.py`,
`verify_v312_rs.py` (adapted from the v311 verifiers, same token
changes, with the RS verifier's profile set {P1245, P1246,
P1247, P1248, P1249, P1250} and the holdout verifier's {P1251,
P1252}).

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
