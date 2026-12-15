# Corpus v291 plan — DEPTH tranche 288 (RS, GigabitEthernet interface-native profiles, SECOND pass)

Status: written 2026-12-14 BEFORE any v291 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v290 completed the
Port-channel-subinterface RS programme: RS depth over 220 of the
238 v280 range classes, and the eligible RS supply under the
established selection rule is EXHAUSTED there (the remaining 18
range leaves are the width-2 / multi-range / typedef-chained
leaves, excluded until a rule covers them; the
L2LISP-subinterface / MFR-subinterface ground remains blocked —
companion parents are reserved holdout lists, Avinash's word
required). This tranche therefore opens the SECOND RS pass over
an earlier supply with eligible range leaves remaining, following
the v282–v290 multi-pass precedent (further RS passes over the
same supply, in `classes()` table order, disjoint from every
earlier pass by construction): the v93 GigabitEthernet
interface-native supply, whose first RS pass (v94) covered 24 of
its 86 range classes and left 62 with IV/SR/TE depth only. Of
those 62, the established selection rule (below) admits 45; this
tranche RS-targets the first 24 of the 45 in table order.
RS-only: hand-authored deployment profiles embedded in the
prompt, each rule a simple declarative predicate over one
v93-ground range leaf, 15 questions per rule, verdicts computed
by the predicate in the generator and re-evaluated independently
by fresh checker code that parses the rule text and the tested
value back out of the prompt. RS records carry
`validation: {tool: none}` — no yangson arbitration applies to
profile rules (v23–v290 RS precedent); the base schema facts
(ranges) come from pyang only, via `gen_corpus_v4.wide_facts` /
the v93 generator's `classes()` table, and every rule's source
path is a real constrained fact in that supply (re-verified
2026-12-14, §1 — the v93 derivation re-run this run in the RS
form: exactly 113 classes, 86 range / 27 enumeration, 77
SR/TE-eligible, 1 PRE_EXCLUDED, matching the v93 derivation; all
24 selected range paths present in the wide facts with types
identical to the §1 values, must/when-free on every leaf, AND
present in the v93 train/dev/holdout records, none among the 24
v94 RS leaves, and the 24 are exactly the first 24 eligible
classes in table order after the v94 selection under the
selection rule — machine-checked in derive_v291.py +
derive_out.txt in hidden_files/v291probe/, ALL_CLASSES_OK True).
Selection rule for this pass (unchanged from v281–v290): in
`classes()` table order, single (non-union) ranges with width
at least 6, admitting prompt nouns whose digits are
protocol-inherent or schema-inherent (the v289 precedence-value
precedent). The two small-range evpn wait-time leaves
(0..10 and 1..10, widths 10 and 9, above the floor) carry
cap/floor/exactly rules only in this tranche — no multiple
predicate is authored over them, because the established
15-value multiple pattern cannot stay inside those ranges (the
v290 cos-leaf precedent). Every profile targets 4 DISTINCT
leaves (the v23 guard). No pair rules are authored in this
tranche: all rules are standalone cap/floor/multiple/exactly
predicates (the v271 precedent). The holdout profiles
re-predicate 8 of the train leaves with different predicates,
thresholds and question values (the v23 precedent), so holdout
prompts are disjoint from train prompts by construction as well
as by the zero-overlap gate. No Codex gate.
Corpus v1–v290 files are FROZEN. All v291 work lands as new
files: `gen_corpus_v291.py`, `corpus/parts_v291/`,
`corpus/train_v291_additions.jsonl`,
`corpus/dev_v291_additions.jsonl`, `corpus/holdout_v291.jsonl`,
`corpus/BUILD_V291_LOG.md`, `corpus/manifest_v291_addendum.json`,
`verify_v291_rs.py`, `verify_v291_holdout.py`,
`verify_v291_common.py`. This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots.

Baseline (verified 2026-12-14 by line count / manifest
accounting): corpus total **204,839 train**, dev 13,000,
holdouts total 41,147. Coverage after v290 (strict,
v3_coverage.py): **75,194 raw / 39,780 normalized** of
154,052 / 68,250 eligible (goal 77,026 raw = 50%; 75,194 =
97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v93,
so coverage is expected to stay flat — the gain is RS depth,
reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-14)

24 range classes selected from the v93 `classes()` table (the
v93 derivation re-run 2026-12-14: exactly 113 classes, 86
range / 27 enumeration, 77 SR/TE-eligible, 1 PRE_EXCLUDED;
every selected path present in transparent form, type/range
identical to the values below, `must=[]` / `when=[]` on every
leaf by the v93 class filter, all 24 present in the v93
records, none among the 24 v94 RS leaves, and the 24 are
exactly the first 24 eligible classes in table order after the
v94 selection under the selection rule above — machine-checked
in derive_v291.py). Prompt nouns spell schema-inherent digits
as in the schema (see the selection rule above). All paths are
under `/native/interface/GigabitEthernet`.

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

NOT RS targets in this tranche: the other 38 range classes of
the v93 supply — 21 further classes eligible under the
selection rule (they remain for later passes over this supply),
the width<6 `lisp/mobility/dynamic-eid/nbr-proxy-reply/requests`
leaf (uint8 0..5), the 11 typedef-chained cos/exp leaves and
the 5 multi-range private-vlan leaves (all excluded at plan
time under this rule, unchanged from v281–v290) — and all 27
enumeration classes of the v93 GO set; they keep their v93
IV/SR/TE depth. The 64 NO-GO classes of the v93 probe stay
excluded at plan time.

Predicate vocabulary (v271 style): cap, floor, multiple,
exactly. Every tested value lies inside the leaf's base schema
range — the profile is always the stricter constraint.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P1103 v290 train /
P1104 v290 holdout — verified by a corpus-wide profile-id scan
in derive_v291.py, highest in use = P1104).
v291 train = **P1105–P1110**; v291 holdout = **P1111/P1112**
(reserved — never in any train/dev record; the generator
asserts this).
Train profiles (6 × 4 rules × 15 = 360 total). Leaf letters in
§1 order: A = backup interface CEM-ACR, B = backup interface
Loopback, C = backup interface MFR, D = carrier-delay down
msec, E = carrier-delay down seconds, F = carrier-delay up
msec, G = carrier-delay up seconds, H = cts role-based sgt-map
sgt, I = energywise level recurrence importance range, J =
evpn ethernet-segment df-election-new df-wait-time wait-time,
K = evpn ethernet-segment df-election wait-time, L =
l2protocol-tunnel drop-threshold lldp pps_num, M =
l2protocol-tunnel drop-threshold point-to-point lacp pps_num,
N = l2protocol-tunnel drop-threshold point-to-point pagp
pps_num, O = l2protocol-tunnel drop-threshold point-to-point
udld pps_num, P = l2protocol-tunnel drop-threshold stp
pps_num, Q = l2protocol-tunnel drop-threshold vtp pps_num, R =
l2protocol-tunnel shutdown-threshold cdp pps_num, S =
l2protocol-tunnel shutdown-threshold lldp pps_num, T =
l2protocol-tunnel shutdown-threshold point-to-point lacp
pps_num, U = l2protocol-tunnel shutdown-threshold
point-to-point pagp pps_num, V = l2protocol-tunnel
shutdown-threshold point-to-point udld pps_num, W =
l2protocol-tunnel shutdown-threshold vtp pps_num, X = lisp
silent-host pre-auth vlan.

- **P1105 GigabitEthernet backup carrier-delay-down standard**: (1) A cap
  200; (2) B floor 1000000; (3) C multiple of 1000000; (4) D exactly
  500.
- **P1106 GigabitEthernet carrier-delay cts standard**: (1) E cap
  30; (2) F floor 100; (3) G multiple of 5; (4) H exactly
  1000.
- **P1107 GigabitEthernet energywise evpn l2protocol standard**: (1) I cap
  50; (2) J floor 3; (3) K exactly 5; (4) L multiple of 100.
- **P1108 GigabitEthernet l2protocol drop-threshold standard**: (1) M cap
  2048; (2) N floor 1000; (3) O multiple of 100; (4) P exactly
  2048.
- **P1109 GigabitEthernet l2protocol vtp shutdown standard**: (1) Q cap
  3000; (2) R floor 500; (3) S multiple of 100; (4) T exactly
  1024.
- **P1110 GigabitEthernet l2protocol shutdown lisp standard**: (1) U cap
  2048; (2) V floor 2000; (3) W multiple of 100; (4) X cap
  2000.

Holdout profiles (2 × 4 rules × 15 = 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold from its train rule — the v23 precedent):

- **P1111 GigabitEthernet holdout second pass standard**: (1) A floor
  100; (2) D cap 750; (3) H floor 5000; (4) L exactly 4096.
- **P1112 GigabitEthernet holdout second pass relation standard**: (1) M floor
  500; (2) P cap 1000; (3) R multiple of 250; (4) X multiple
  of 10.

Leaf accounting: train rules touch 24 leaf-slots over 24
distinct range leaves (every leaf exactly 1 slot). Holdout
rules touch 8 further leaf-slots over 8 of the train leaves,
each with a different predicate and threshold from its train
rule. The other 38 range leaves and the 27 enumeration classes
are disclosed above as not RS targets.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v291** — RS from P1111/P1112 only, split
   `held_out_v291`, zero prompt overlap against every v1–v290
   file, gated in-generator.
2. **RS GigabitEthernet** — profiles P1105–P1110 (part
   `rs_gi`).
3. **Finalize** — additions assembly, manifest_v291_addendum
   with strict coverage before/after, BUILD_V291_LOG
   completion, git freeze check on v1–v290 files.

Split quota: RS tranches v23–v289 used quota 24 for the
360-record RS part (realized train 335 / dev 25); carried
unchanged here.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V291_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

Generator: `gen_corpus_v291.py` (adapted from
gen_corpus_v94.py; disclosed adaptations: version v94 → v291
throughout, profile ids P295–P300/P301/P302 → P1105–P1110 train /
P1111/P1112 holdout, the 24 v94 source paths replaced with the
24 second-pass range-class paths of §1 and the §2 profile
design authored for those ranges, finalize base-file set
extended through v290, coverage dir v94cov → v291cov, tranche
92 → 288, RS precedent lists extended through v290, the
finalize blocker text updated for the GigabitEthernet second
RS pass). The adapted generator is diffed against
gen_corpus_v94.py (normalizing the renamed tokens) before any
generation; the only differences are the intended
version/profile/supply changes above.
Verifiers: `verify_v291_common.py`, `verify_v291_holdout.py`,
`verify_v291_rs.py` (adapted from the v94 verifiers, same token
changes, with the RS verifier's profile set {P1105–P1110} and
the holdout verifier's {P1111, P1112}).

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

## 5. After v291

With v291 the GigabitEthernet interface-native subtrees have
RS depth over 48 of the 86 v93 range classes cumulatively
(24 in v94, 24 here); the remaining 21 eligible range classes
are further passes over this supply under this tranche's
selection rule, the 17 width<6 / multi-range / typedef-chained
range leaves stay excluded until a rule covers them, and the
27 enumeration classes keep their v93 IV/SR/TE depth. Other
supplies with eligible RS remainders (the other interface
types' first-pass supplies, in the v282–v290 multi-pass
pattern), cross-family compositions, or the
L2LISP-subinterface / MFR-subinterface ground (blocked,
Avinash's word required) remain as later frontiers.
This tranche launches NO training; v291 records land in later
snapshots.
