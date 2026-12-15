# Corpus v305 plan — DEPTH tranche 302 (RS, FortyGigabitEthernet interface-native profiles, SECOND pass)

Status: written 2026-12-15 BEFORE any v305 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v304 completed the SECOND and
FINAL RS pass over the v110 ip-under-TenGigabitEthernet supply.
The supplies are revisited in first-pass order (the v297–v304
precedent): the v104 TenGigabitEthernet interface-native supply was
exhausted at v299, the v106 ospfv3-under-TenGigabitEthernet supply
at v303 and the v110 ip-under-TenGigabitEthernet supply at v304.
The v108 isis-under-TenGigabitEthernet supply (24 range classes)
was fully RS-covered in its first pass at v109 and the v112
ipv6-under-TenGigabitEthernet supply (9 range classes) was fully
RS-covered in its first pass at v113 — both machine-checked in
this run's derivation (derive_v305.py: v109 carries 24 RS leaf
constants for the 24 v108 range classes; the v113 RS leaves equal
the 9 v112 range classes exactly), so both are skipped. This
tranche is the SECOND RS pass over the next supply in that order,
the v114 FortyGigabitEthernet interface-native supply: it
RS-targets the FIRST 24 of the 44 range classes that remain
eligible under the established selection rule, disjoint from the
v115 leaves by construction (machine-checked in the derivation,
§1). After this tranche 20 eligible classes of the v114 supply
remain for a third pass. The one structural difference from the
v104 TenGigabitEthernet supply is carried through the selection:
`cts/role-based/sgt-map/sgt` — a TenGig second-pass leaf — is not
a FortyGigabitEthernet candidate at all (the v114 probe), so the
24th selected leaf is `mpls/traffic-eng/administrative-weight`,
the next eligible class in table order.
RS-only: hand-authored deployment profiles embedded in the
prompt, each rule a declarative predicate over one v114-ground
range leaf, 15 questions per rule, verdicts computed by the
predicate in the generator and re-evaluated independently by
fresh checker code that parses the rule text and the tested
value back out of the prompt. RS records carry
`validation: {tool: none}` — no yangson arbitration applies to
profile rules (v23–v304 RS precedent); the base schema facts
(ranges) come from pyang only, via `gen_corpus_v4.wide_facts` /
the v114 generator's `classes()` table, and every rule's source
path is a real constrained fact in that supply (re-verified
2026-12-15, §1 — the v114 derivation re-run this run: exactly 112
classes, 85 range / 27 enumeration, 76 SR/TE-eligible, 1
PRE_EXCLUDED, matching the v114 derivation; all 24 selected range
paths present in the wide facts with types identical to the §1
values, must/when-free on every leaf, AND present in the v114
train/dev/holdout records, none among the 24 v115 RS leaves, and
the 24 are exactly the first 24 of the 44 eligible classes
remaining in table order after the v115 selection under the
selection rule — machine-checked in derive_v305.py +
derive_out.txt in hidden_files/v305probe/, ALL_CLASSES_OK True).
Selection rule for this pass (unchanged from v281–v304): in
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
Corpus v1–v304 files are FROZEN. All v305 work lands as new
files: `gen_corpus_v305.py`, `corpus/parts_v305/`,
`corpus/train_v305_additions.jsonl`,
`corpus/dev_v305_additions.jsonl`, `corpus/holdout_v305.jsonl`,
`corpus/BUILD_V305_LOG.md`, `corpus/manifest_v305_addendum.json`,
`verify_v305_rs.py`, `verify_v305_holdout.py`,
`verify_v305_common.py`. This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots.

Baseline (verified 2026-12-15 by line count / manifest
accounting): corpus total **208,459 train**, dev 13,280,
holdouts total 42,677. Coverage after v304 (strict,
v3_coverage.py): **75,194 raw / 39,780 normalized** of
154,052 / 68,248 eligible (goal 77,026 raw = 50%; 75,194 =
97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v114,
so coverage is expected to stay flat — the gain is RS depth,
reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-15)

24 range classes selected from the v114 `classes()` table (the
v114 derivation re-run 2026-12-15: exactly 112 classes, 85
range / 27 enumeration, 76 SR/TE-eligible, 1 PRE_EXCLUDED;
every selected path present in transparent form, type/range
identical to the values below, `must=[]` / `when=[]` on every
leaf by the v114 class filter, all 24 present in the v114
records, none among the 24 v115 RS leaves, and the 24 are
exactly the first 24 eligible classes remaining in table order
after the v115 selection under the selection rule above —
machine-checked in derive_v305.py). Prompt nouns spell
schema-inherent interface-type names as in the schema (see
the selection rule above). All paths are under
`/native/interface/FortyGigabitEthernet`.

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
- `mpls/traffic-eng/administrative-weight` — uint32 range 0..4294967295

NOT RS targets in this tranche: the 20 further eligible range
classes of the v114 supply (they remain for the third pass);
the 17 range classes excluded under the selection rule — 1
width<6 (`lisp/mobility/dynamic-eid/nbr-proxy-reply/requests`,
uint8 0..5) and 16 multi-range/typedef classes (the 10 plim cos
classes, the plim mpls exp class, and the 5 private-vlan
multi-segment range classes) — and all 27 enumeration classes;
they keep their v114 IV/SR/TE depth.

Predicate vocabulary (v271 style): cap, floor, multiple,
exactly. Every tested value lies inside the leaf's base schema
range — the profile is always the stricter constraint.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P1197/P1198 v304
holdout — verified by a corpus-wide profile-id scan in
derive_v305.py, highest in use = P1198).
v305 train = **P1199–P1204**; v305 holdout = **P1205/P1206**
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
vlan, X = mpls administrative-weight. Rule design carried from
v298 (the identical TenGigabitEthernet supply design) by leaf,
with the mpls administrative-weight rule carried from v299 —
predicates, thresholds and question values are the earlier-pass
designs applied to the FortyGigabitEthernet leaves (the v304
precedent).

- **P1199 fortygig backup carrier second pass standard**: (1) A cap
  200; (2) B floor 1000000; (3) C cap 1000000000; (4) D cap 500.
- **P1200 fortygig carrier energy second pass standard**: (1) E floor
  10; (2) F multiple of 100; (3) G exactly 30; (4) H floor 50.
- **P1201 fortygig evpn l2 drop second pass standard**:
  (1) I cap 8; (2) J floor 5; (3) K cap 2000; (4) L floor 1000.
- **P1202 fortygig l2 drop second pass standard**: (1) M multiple
  of 100; (2) N cap 3000; (3) O floor 500; (4) P cap 1000.
- **P1203 fortygig l2 shutdown second pass standard**: (1) Q floor
  2000; (2) R multiple of 250; (3) S cap 3500; (4) T floor 100.
- **P1204 fortygig l2 shutdown lisp mpls second pass standard**: (1) U
  cap 2500; (2) V multiple of 200; (3) W cap 2000; (4) X cap
  2000000000.

Holdout profiles (2 × 4 rules × 15 = 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold from its train rule — the v23 precedent):

- **P1205 fortygig holdout second pass standard**: (1) A floor
  100; (2) D floor 100; (3) H cap 80; (4) K floor 500.
- **P1206 fortygig holdout second pass relation standard**: (1) C
  floor 500000000; (2) F cap 800; (3) O cap 3000; (4) W floor
  1000.

Leaf accounting: train rules touch 24 leaf-slots over 24
distinct range leaves (every leaf exactly 1 slot). Holdout
rules touch 8 further leaf-slots over 8 of the train leaves,
each with a different predicate and threshold from its train
rule. The 20 remaining eligible classes, the 17 excluded range
classes and the 27 enumeration classes are disclosed above as
not RS targets in this tranche.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v305** — RS from P1205/P1206 only, split
   `held_out_v305`, zero prompt overlap against every v1–v304
   file, gated in-generator.
2. **RS FortyGigabitEthernet interface-native** — profiles
   P1199–P1204 (part `rs_fgi`).
3. **Finalize** — additions assembly, manifest_v305_addendum
   with strict coverage before/after, BUILD_V305_LOG
   completion, git freeze check on v1–v304 files.

Split quota: RS split quota = 24 (the rule count, the v292
precedent), so the realized split is expected to be train 335 /
dev 25.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V305_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

Generator: `gen_corpus_v305.py` (adapted from
gen_corpus_v304.py; disclosed adaptations: version v304 → v305
throughout, profile ids P1194–P1196/P1197/P1198 → P1199–P1204
train / P1205/P1206 holdout, the 10 v304 source paths replaced
with the 24 second-pass range-class paths of §1 and the §2
profile design authored for those ranges, RS split quota 10 →
24, the RS part name rs_tip → rs_fgi, finalize base-file set
extended through v304, coverage dir v304cov → v305cov, tranche
301 → 302, RS precedent lists extended through v304, the
finalize blocker text updated for the FortyGigabitEthernet
interface-native second RS pass). The adapted generator is
diffed against gen_corpus_v304.py (normalizing the renamed
tokens) before any generation; the only differences are the
intended version/profile/supply/shape changes above.
Verifiers: `verify_v305_common.py`, `verify_v305_holdout.py`,
`verify_v305_rs.py` (adapted from the v304 verifiers, same token
changes, with the RS verifier's profile set
{P1199, P1200, P1201, P1202, P1203, P1204} and the holdout
verifier's {P1205, P1206}).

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
