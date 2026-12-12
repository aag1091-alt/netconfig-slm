# Corpus v243 plan — DEPTH tranche 240 (RS, ucse interface-native profiles)

Status: written 2026-12-12 BEFORE any v243 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v242 supplied IV/SR/TE depth over
the 68 ucse interface-native GO classes of the v242 probe
and explicitly deferred RS to this tranche (the v236→v237 pattern).
This tranche supplies that RS: hand-authored deployment profiles embedded in the prompt, each rule a simple
declarative predicate over one v242-ground range leaf, 15 questions
per rule, verdicts computed by the predicate in the generator and
re-evaluated independently by fresh checker code that parses the rule
text and the tested value back out of the prompt. RS records carry
`validation: {tool: none}` — no yangson arbitration applies to profile
rules (v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v48/v50/v54/
v56/v58/v60/v62/v64/v66/v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/
v91/v94/v96/v99/v101/v103/v105/v107/v109/v111/v113/v115/v117/v119/
v121/v123/v125/v127/v129/v131/v133/v135/v137/v139/v141/v143/v145/
v147/v149/v151/v153/v155/v157/v159/v161/v163/v165/v167/v169/v171/
v173/v175/v177/v179/v181/v183/v185/v187/v189/v191/v195/v197/v199/
v201/v203/v205/v207/v209/v211/v213/v215/v217/v219/v221/v223/v225/
v227/v229/v232/v234/v237/v239/v241 precedent); the
base schema facts (ranges) come from pyang only, via
`gen_corpus_v4.wide_facts` / the v242 generator's `classes()` table,
and every rule's source path is a real constrained fact in that
supply (re-verified 2026-12-12, §1 — the v242 derivation re-run this
run: exactly 68 interface-native classes, 47 range / 21 enumeration;
all 24 chosen
paths present in the v242 classes() table AND in the v242 train/dev/
holdout records, ranges identical to the §1 values below, every class
must/when-free by the v242 class filter; derive_v243.py +
derive_out.txt in hidden_files/v243probe/).
Supply note: the v242 native GO set carries **47 range classes** (the other 21 GO classes are
enumerations), so the standard 6-profile × 4-rule train shape is filled leaf-disjointly:
the 24 train rules use 24 DISTINCT leaves of the 47, with no reuse
anywhere in train (the v237 pattern); the other 23 range leaves
(carrier-delay down msec / up seconds, the plim cos-value2–cos-value8
and precedence-value2–precedence-value8 leaves, the six
private-vlan union-range leaves and trunk native vlans) keep their
v242 IV/SR/TE depth only, disclosed here rather than padded. Choice-ancestor leaves
(backup/interface, uplink-extension/interface, carrier-delay and the
precedence leaves) ARE RS targets here, per the v227 precedent — RS
verdicts are profile predicates (validation tool none), so the
SR/TE-eligibility exclusion does not apply. Holdout profiles re-predicate train leaves
with different predicates, thresholds and question values (the v23
precedent), so holdout prompts are disjoint from train prompts by
construction as well as by the zero-overlap gate. No Codex gate.
Corpus v1–v242 files are FROZEN. All v243 work lands as new files:
`gen_corpus_v243.py`, `corpus/parts_v243/`,
`corpus/train_v243_additions.jsonl`,
`corpus/dev_v243_additions.jsonl`, `corpus/holdout_v243.jsonl`,
`corpus/BUILD_V243_LOG.md`, `corpus/manifest_v243_addendum.json`,
`verify_v243_rs.py`, `verify_v243_holdout.py`,
`verify_v243_common.py`. This tranche launches NO
training, spends $0, and publishes nothing to Hugging Face — its
records land in later snapshots.

Baseline (verified 2026-12-12 by line count / manifest accounting):
corpus total **188,040 train**, dev 11,379, holdouts
total 35,705. Coverage after v242 (strict, v3_coverage.py):
**75,189 raw / 39,775 normalized** of 154,052 / 68,248 eligible
(goal 77,026 raw = 50%; 75,189 = 97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v242, so
coverage is expected to stay flat — the gain is RS depth, reported
as such.

## 1. Source paths (pyang facts, re-verified 2026-12-12)

All 24 RS-targeted range classes of the v242 `classes()` table
(the v242 plan §1 derivation: exactly 68 interface-native classes, 47
range / 21 enumeration — matching the v242 probe
counts; every path present in transparent form, type/range identical to
the values below, `must=[]` / `when=[]` on every leaf by the v242
class filter):

Backup:

- `/native/interface/ucse/backup/interface/CEM-ACR` — uint8 0..255
- `/native/interface/ucse/backup/interface/Loopback` — uint32 0..2147483647
- `/native/interface/ucse/backup/interface/MFR` — uint32 0..2147483647

Carrier-delay:

- `/native/interface/ucse/carrier-delay/msec` — uint16 0..1000
- `/native/interface/ucse/carrier-delay/seconds` — uint8 0..60
- `/native/interface/ucse/carrier-delay/up/msec` — uint16 0..1000
- `/native/interface/ucse/carrier-delay/down/seconds` — uint8 0..60

PLIM QoS:

- `/native/interface/ucse/plim/qos/input/policer/bandwidth/bandwidth-value` — uint32 150000..100000000
- `/native/interface/ucse/plim/qos/input/weight` — uint16 40..10000
- `/native/interface/ucse/plim/qos/input/queue_new/strict-priority/pause/threshold` — uint8 0..99
- `/native/interface/ucse/plim/qos/input/queue_new/zero/pause/threshold` — uint8 0..99
- `/native/interface/ucse/plim/qos/input/map/cos/cos-list/cos-value1` — ios-types:cos-type 0..7
- `/native/interface/ucse/plim/qos/input/map/cos/cos-range/start-range-val` — ios-types:cos-type 0..7
- `/native/interface/ucse/plim/qos/input/map/cos/cos-range/end-range-val` — ios-types:cos-type 0..7
- `/native/interface/ucse/plim/qos/input/map/ip/precedence/precedence-value1` — uint8 0..7
- `/native/interface/ucse/plim/qos/input/map/mpls/exp/exp` — ios-types:exp-type 0..7

Switchport-config:

- `/native/interface/ucse/switchport-config/switchport/port-security-config/port-security/aging/time` — uint16 1..1440
- `/native/interface/ucse/switchport-config/switchport/port-security-config/port-security/maxcount/max-addresses` — uint16 1..4097
- `/native/interface/ucse/switchport-config/switchport/port-security-config/port-security/maximum-address-config/maximum/maximum` — uint16 1..4096
- `/native/interface/ucse/switchport-config/switchport/priority/extend/cos` — uint8 0..7
- `/native/interface/ucse/switchport-config/switchport/trunk/native/vlan/vlan-id` — uint16 1..4094

Uplink-extension:

- `/native/interface/ucse/uplink-extension/interface/CEM-ACR` — uint8 0..255
- `/native/interface/ucse/uplink-extension/interface/Loopback` — uint32 0..2147483647
- `/native/interface/ucse/uplink-extension/interface/MFR` — uint32 0..2147483647

NOT RS targets (enumerations, IV/SR/TE depth only in v242, per the
numeric-predicates-only convention): the 21 enumeration classes
(eapol eth-type, loopback phy/xpt, the plim queue
leaves, port-settings auto-negotiation/duplex/speed-value, switchport
mode/encapsulation leaves); and the
23 non-targeted range leaves named in the supply note above.

Profiles: P879–P884 train (6 profiles × 4 rules × 15 questions =
360 records), P885/P886 holdout (2 profiles × 4 rules × 15 = 120
records). Profile ids continue the global sequence (…P877/P878
v241 holdout; v242 authored no RS profiles — verified by a corpus-
wide profile-id scan this run, highest in use = P878). Every profile
targets four DISTINCT leaves (the v23 P32 collision lesson); train
leaves are not reused anywhere in train. All question values lie inside the
leaf's base schema range, so every verdict is decided by the profile
predicate alone.

Profile definitions:

- **P879 backup and carrier-delay standard**: (1) backup interface
  CEM-ACR cap 200; (2) backup interface Loopback floor 1000;
  (3) carrier-delay msec multiple of 100; (4) carrier-delay
  seconds exactly 30.
- **P880 carrier-delay up and port-security standard**: (1) carrier-delay up
  msec cap 500; (2) carrier-delay down seconds floor 10; (3) port-security
  aging time multiple of 60; (4) port-security max-addresses
  exactly 100.
- **P881 maximum-address and policer standard**: (1) maximum-address-config
  maximum cap 2000; (2) plim policer bandwidth
  multiple of 1000000; (3) plim weight exactly 1000;
  (4) priority extend cos multiple of 2.
- **P882 queue pause and cos standard**: (1) strict-priority pause
  threshold cap 90; (2) zero pause threshold floor 10; (3) plim
  cos-value1 multiple of 2; (4) plim cos-range start-range-val
  exactly 3.
- **P883 cos range and trunk standard**: (1) plim cos-range
  end-range-val cap 5; (2) plim precedence-value1 floor 2;
  (3) plim mpls exp multiple of 2; (4) trunk native vlan-id
  exactly 100.
- **P884 uplink-extension standard**: (1) uplink-extension
  interface CEM-ACR exactly 100; (2) uplink-extension interface
  Loopback cap 1000000; (3) uplink-extension interface MFR floor
  5000; (4) backup interface MFR exactly 12345.

Holdout profiles (4 rules × 15 = 60 each, 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold — the v23 precedent):

- **P885 holdout standard**: (1) backup interface CEM-ACR floor
  50; (2) carrier-delay msec cap 800; (3) port-security aging
  time multiple of 30; (4) trunk native vlan-id exactly 1000.
- **P886 holdout standard**: (1) plim policer bandwidth cap
  50000000; (2) plim weight floor 100; (3) port-security
  max-addresses exactly 500; (4) uplink-extension interface
  Loopback floor 100000.

Leaf accounting: train rules touch 24 leaf-slots over 24
distinct range leaves (no pair rules in this tranche); holdout
rules touch 8 further leaf-slots over 8 train leaves, each with
a different predicate and threshold from its train rules.
Within-profile leaf-disjointness holds for all eight profiles.

## 2. Reservations (holdout first)

Holdout-v243 is generated BEFORE any train part, from profiles
P885/P886 only (plan §1); their profile ids never appear in
train/dev (asserted in-generator). Reserved holdout pools from
earlier tranches (the 20,220 reserved-list interface facts, the
2,300 reserved-hash non-interface facts) stay holdout-only and are
NOT used here — holdout-v243 reservations are the fresh P885/P886
profile material.

## 3. Generator adaptations (disclosed)

Generator: `gen_corpus_v243.py`, adapted from `gen_corpus_v237.py`.
Disclosed adaptations: scope VirtualPortGroup
interface-native→ucse interface-native, version v237→v243, supply v236→v242, profile ids
P855–P860/P861/P862 → P879–P884/P885/P886, part name
rs_vpg→rs_ucse, finalize base-file set extended through v242
(base loops cover through v234, v235 added no files, then the
v236–v242 additions explicitly), coverage dir v237cov→v243cov, tranche 234→240,
RS precedent lists extended through v241, finalize blocker text
updated for the ucse/v242 supply (the 11 NO-GO
ucse classes of the v242 probe; the 3 deferred
protocol-subtree GO classes stay deferred), and the
profile definitions replaced wholesale with the §1 ucse
definitions over the 24 RS-targeted leaves (new question values
authored for the new switchport-config ranges; every value inside its leaf's base
range). Verifiers
`verify_v243_common.py` / `verify_v243_holdout.py` /
`verify_v243_rs.py` adapted from the v237 verifiers (profile
sets P879–P884 / P885/P886, part rs_ucse, held_out_v243).
The adapted generator is diffed against `gen_corpus_v237.py`
(normalizing the renamed tokens) before any generation: only
intended differences.

## 4. Batch order

0. This plan (commit before generating).
1. **Holdout-v243** — RS from P885/P886 only, split `held_out_v243`,
   zero prompt overlap against every v1–v242 file, gated
   in-generator.
2. **RS ucse** — profiles P879–P884 (part `rs_ucse`).
3. **Finalize** — additions assembly, manifest_v243_addendum with
   strict coverage before/after, BUILD_V243_LOG completion, git
   freeze check on v1–v242 files.

Split quota: RS tranches v23–v241 used quota 24 for the 360-record
RS part (realized train 335 / dev 25); carried unchanged.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V243_LOG.md entry → commit, direct
to main. No "Co-Authored-By: Muse" trailer. Publishing: push to
origin + coverage Pages refresh is authorized (Avinash, 2026-12-02);
the slm.aag1091.com public-log clone is NOT touched in this tranche.
Hugging Face publishing still waits.

## 5. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for the modules/classes
  documented in v61/v65/v72/v76/v78/v80/v84/v86/v88/v90/v92/v93
  and the 11 NO-GO ucse classes of the v242 probe.
  Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST** (v235): Port-channel-subinterface ground
  stays blocked under the chain-only method, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 6. After v243

With v243 the ucse interface-native subtrees have full
IV/SR/TE/RS depth over the v242 probe map (RS over 24 of 47 range
leaves; the 23 remaining range leaves and the 21 enumeration classes keep their v242 IV/SR/TE depth
only). What remains: the deferred ucse protocol
subtree (ipv6 — 3 GO classes), the other
remaining non-reserved single-level interface list types (Serial,
vmi, LISP, Multilink, Vif, overlay and smaller types),
cross-family compositions, or a planned companion-state
methodology extension for the Port-channel-subinterface ground.
This tranche launches NO training; v243 records land
in later snapshots.
