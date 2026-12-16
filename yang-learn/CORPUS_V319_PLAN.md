# Corpus v319 plan — DEPTH tranche 316 (RS, TwoHundredGigE interface-native profiles, SECOND pass)

Status: written 2026-12-15 BEFORE any v319 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. Supplies are revisited in
first-pass order. The FiftyGigabitEthernet supplies were exhausted
at v318 (interface-native at v313, ospfv3 at v317, ip at v318; the
isis-under-FiftyGigabitEthernet supply was already fully RS-covered
in its first pass at v129 and the ipv6-under-FiftyGigabitEthernet
supply was fully covered in v133). The v134 TwoHundredGigE
interface-native supply is therefore the next supply with eligible
remainder in that order: the isis-under-TwoHundredGigE supply
(v138) was fully RS-covered in its first pass at v139 (all 24
range classes — the v139 RS leaf set is set-equal to the v138
range classes, machine-checked in the derivation) and the
ipv6-under-TwoHundredGigE supply (v142) was fully RS-covered in
v143 (all 10 range classes, set-equal, machine-checked), so both
are skipped when their turn comes. This tranche is the SECOND
RS pass over the v134 TwoHundredGigE interface-native supply:
it RS-targets the FIRST 24 of the 43 range classes that remain
eligible under the established selection rule, disjoint from
the v135 leaves by construction (machine-checked in the
derivation, §1). After this tranche 19 eligible classes of the
v134 supply remain for a third pass.
RS-only: hand-authored deployment profiles embedded in the
prompt, each rule a declarative predicate over one v134-ground
range leaf, 15 questions per rule, verdicts computed by the
predicate in the generator and re-evaluated independently by
fresh checker code that parses the rule text and the tested
value back out of the prompt. RS records carry
`validation: {tool: none}` — no yangson arbitration applies to
profile rules (v23–v318 RS precedent); the base schema facts
(ranges) come from pyang only, via `gen_corpus_v4.wide_facts` /
the v134 generator's `classes()` table, and every rule's source
path is a real constrained fact in that supply (re-verified
2026-12-15, §1 — the v134 derivation re-run this run in the RS
form: exactly 111 classes, 84 range / 27 enumeration, 75
SR/TE-eligible, 1 PRE_EXCLUDED, matching the v134 derivation;
all 24 selected range paths present in the wide facts with types
identical to the §1 values, must/when-free on every leaf, AND
present in the v134 train/dev/holdout records, none among the 24
v135 RS leaves, and the 24 are exactly the first 24 of the 43
eligible classes remaining in table order after the v135
selection under the selection rule — machine-checked in
derive_v319.py + derive_out.txt in hidden_files/v319probe/,
ALL_CLASSES_OK True; the v138/v142 skip checks were run in
separate fresh processes (skip_check.py, results appended to
derive_out.txt) after the combined derivation runs were
OOM-killed on the VM's memory limit).
Selection rule for this pass (unchanged from v281–v318): in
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
Corpus v1–v318 files are FROZEN. All v319 work lands as new
files: `gen_corpus_v319.py`, `corpus/parts_v319/`,
`corpus/train_v319_additions.jsonl`,
`corpus/dev_v319_additions.jsonl`, `corpus/holdout_v319.jsonl`,
`corpus/BUILD_V319_LOG.md`, `corpus/manifest_v319_addendum.json`,
`verify_v319_rs.py`, `verify_v319_holdout.py`,
`verify_v319_common.py`. This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots.

Baseline (verified 2026-12-15 by line count / manifest
accounting): corpus total **212,069 train**, dev 13,555,
holdouts total 44,207. Coverage after v318 (strict,
v3_coverage.py): **75,194 raw / 39,780 normalized** of
154,052 / 68,248 eligible (goal 77,026 raw = 50%; 75,194 =
97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v134,
so coverage is expected to stay flat — the gain is RS depth,
reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-15)

24 range classes selected from the v134 `classes()` table (the
v134 derivation re-run 2026-12-15: exactly 111 classes, 84
range / 27 enumeration, 75 SR/TE-eligible, 1 PRE_EXCLUDED;
every selected path present in transparent form, type/range
identical to the values below, `must=[]` / `when=[]` on every
leaf by the v134 class filter, all 24 present in the v134
records, none among the 24 v135 RS leaves, and the 24 are
exactly the first 24 eligible classes remaining in table order
after the v135 selection under the selection rule above —
machine-checked in derive_v319.py). Prompt nouns spell
schema-inherent interface-type names as in the schema (see
the selection rule above). All paths are under
`/native/interface/TwoHundredGigE`.

- `backup/interface/CEM-ACR` — uint8 range 0..255
- `backup/interface/Loopback` — uint32 range 0..2147483647
- `backup/interface/MFR` — uint32 range 0..2147483647
- `carrier-delay/down/msec` — uint16 range 0..1000
- `carrier-delay/down/seconds` — uint8 range 0..60
- `carrier-delay/up/msec` — uint16 range 0..1000
- `carrier-delay/up/seconds` — uint8 range 0..60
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
- `mpls/traffic-eng/backup-path/Tunnel/name` — uint32 range 0..2147483647

NOT RS targets in this tranche: the 19 further eligible range
classes of the v134 supply (they remain for the third pass);
the 17 range classes excluded under the selection rule — 1
width<6 (`lisp/mobility/dynamic-eid/nbr-proxy-reply/requests`,
uint8 0..5) and 16 multi-range/typedef classes (the 10 plim cos
classes, the plim mpls exp class, and the 5 private-vlan
multi-segment range classes) — and all 27 enumeration classes;
they keep their v134 IV/SR/TE depth. The 1 PRE_EXCLUDED class
(`evpn/ethernet-segment/identifier/type/identifier-type`) is
likewise not an RS target. Supply difference vs the
FiftyGigabitEthernet native supply (disclosed): the whole `cts`
subtree does not exist under TwoHundredGigE (v134 plan §1), so
the v312 second-pass leaf set's cts leaf has no counterpart
here; the selection instead advances one leaf further in table
order, ending at `mpls/traffic-eng/backup-path/Tunnel/name`.

Predicate vocabulary (v271 style): cap, floor, multiple,
exactly. Every tested value lies inside the leaf's base schema
range — the profile is always the stricter constraint.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P1290/P1291 v318
holdout — verified by a corpus-wide profile-id scan in
derive_v319.py, highest in use = P1291).
v319 train = **P1292–P1297**; v319 holdout = **P1298/P1299**
(reserved — never in any train/dev record; the generator
asserts this).
Train profiles (6 profiles, 24 rules × 15 = 360 total). Leaf
letters in §1 order: A = backup CEM-ACR, B = backup Loopback,
C = backup MFR, D = carrier-delay down msec, E = carrier-delay
down seconds, F = carrier-delay up msec, G = carrier-delay up
seconds, H = energywise recurrence range, I = evpn df-wait-time
wait-time, J = evpn df-election wait-time, K = l2protocol lldp
drop-threshold, L = l2protocol lacp drop-threshold, M =
l2protocol pagp drop-threshold, N = l2protocol udld
drop-threshold, O = l2protocol stp drop-threshold, P =
l2protocol vtp drop-threshold, Q = l2protocol cdp
shutdown-threshold, R = l2protocol lldp shutdown-threshold,
S = l2protocol lacp shutdown-threshold, T = l2protocol pagp
shutdown-threshold, U = l2protocol udld shutdown-threshold,
V = l2protocol vtp shutdown-threshold, W = lisp silent-host
vlan, X = mpls backup Tunnel name. Rule design carried from
v312 (the identical FiftyGigabitEthernet supply second-pass
design) with the letter shift after G caused by the absent
cts leaf (see §1): the v312 predicates, thresholds and
question values are applied to the corresponding
TwoHundredGigE leaves in §1 order, and the final leaf X
(mpls backup Tunnel name, 0..2147483647) takes the cap
1000000000 design of the v312 backup-MFR rule.

- **P1292 twohundredgig backup carrier second pass standard**:
  (1) A cap 200; (2) B floor 1000000; (3) C cap 1000000000;
  (4) D cap 500.
- **P1293 twohundredgig carrier energy second pass standard**:
  (1) E floor 10; (2) F multiple of 100; (3) G exactly 30;
  (4) H floor 50.
- **P1294 twohundredgig evpn l2 drop second pass standard**:
  (1) I cap 8; (2) J floor 5; (3) K cap 2000; (4) L floor 1000.
- **P1295 twohundredgig l2 drop second pass standard**: (1) M
  multiple of 100; (2) N cap 3000; (3) O floor 500; (4) P cap
  1000.
- **P1296 twohundredgig l2 shutdown second pass standard**:
  (1) Q floor 2000; (2) R multiple of 250; (3) S cap 3500;
  (4) T floor 100.
- **P1297 twohundredgig l2 shutdown lisp mpls second pass
  standard**: (1) U cap 2500; (2) V multiple of 200; (3) W cap
  2000; (4) X cap 1000000000.

Holdout profiles (2 × 4 rules × 15 = 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold from its train rule — the v23 precedent):

- **P1298 twohundredgig holdout second pass standard**: (1) A
  floor 100; (2) D floor 100; (3) H cap 75; (4) K floor 500.
- **P1299 twohundredgig holdout second pass relation
  standard**: (1) C floor 500000000; (2) F cap 800; (3) O cap
  3000; (4) X floor 1000000.

Leaf accounting: train rules touch 24 leaf-slots over 24
distinct range leaves (every leaf exactly 1 slot). Holdout
rules touch 8 further leaf-slots over 8 of the train leaves,
each with a different predicate and threshold from its train
rule. The 19 remaining eligible classes, the 17 excluded range
classes and the 27 enumeration classes are disclosed above as
not RS targets in this tranche.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v319** — RS from P1298/P1299 only, split
   `held_out_v319`, zero prompt overlap against every v1–v318
   file, gated in-generator.
2. **RS TwoHundredGigE interface-native** — profiles
   P1292–P1297 (part `rs_200g`).
3. **Finalize** — additions assembly, manifest_v319_addendum
   with strict coverage before/after, BUILD_V319_LOG
   completion, git freeze check on v1–v318 files.

Split quota: RS split quota = 24 (the rule count, the v292
precedent), so the realized split is expected to be train 335 /
dev 25.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V319_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

Generator: `gen_corpus_v319.py` (adapted from
gen_corpus_v312.py; disclosed adaptations: version v312 → v319
throughout, profile ids P1245–P1250/P1251/P1252 → P1292–P1297
train / P1298/P1299 holdout, the 24 v312 source paths replaced
with the 24 second-pass range-class paths of §1 and the §2
profile design (carried from v312 with the §1 letter shift)
authored for those ranges, the RS part name rs_50gi → rs_200g,
finalize base-file set extended through v318, coverage dir
v312cov → v319cov, tranche 309 → 316, RS precedent lists
extended through v318, the finalize blocker text updated for
the TwoHundredGigE interface-native second RS pass). The
adapted generator is diffed against gen_corpus_v312.py
(normalizing the renamed tokens) before any generation; the
only differences are the intended version/profile/supply/shape
changes above.
Verifiers: `verify_v319_common.py`, `verify_v319_holdout.py`,
`verify_v319_rs.py` (adapted from the v312 verifiers, same token
changes, with the RS verifier's profile set {P1292, P1293,
P1294, P1295, P1296, P1297} and the holdout verifier's {P1298,
P1299}).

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
