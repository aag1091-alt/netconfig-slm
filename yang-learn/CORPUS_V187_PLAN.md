# Corpus v187 plan — DEPTH tranche 184 (RS, Port-channel interface-native profiles)

Status: written 2026-12-09 BEFORE any v187 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v186 supplied IV/SR/TE depth over
the 106 interface-native GO classes of the v186 fresh probe over
Port-channel and explicitly deferred RS to this tranche (the
v186→v187 pattern, as v184→v185). This tranche supplies that RS:
hand-authored deployment profiles embedded in the prompt, each rule
a simple declarative predicate over one v186-ground range leaf, 15
questions per rule, verdicts computed by the predicate in the
generator and re-evaluated independently by fresh checker code that
parses the rule text and the tested value back out of the prompt.
RS records carry `validation: {tool: none}` — no yangson arbitration
applies to profile rules (v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/
v46/v48/v50/v54/v56/v58/v60/v62/v64/v66/v68/v70/v73/v75/v77/v79/v81/
v83/v85/v87/v89/v91/v94/v96/v99/v101/v103/v105/v107/v109/v111/v113/
v115/v117/v119/v121/v123/v125/v127/v129/v131/v133/v135/v137/v139/
v141/v143/v145/v147/v149/v151/v153/v155/v157/v159/v161/v163/v165/
v167/v169/v171/v173/v175/v177/v179/v181/v183/v185 precedent); the base
schema facts (ranges) come from pyang only, via
`gen_corpus_v4.wide_facts` / the v186 generator's `classes()` table,
and every rule's source path is a real constrained fact in that
supply (re-verified 2026-12-09, §1 — the v186 derivation re-run this
run: exactly 106 classes, 79 range / 27 enumeration; all 25 chosen
paths present in the v186 train/dev/holdout records, ranges
identical to the v186 §1 values, every class must/when-free by the
v186 class filter; derive_v187.py + derive_out.txt in
hidden_files/v187probe/).
Supply note: the v186 GO set carries **79 range classes** (the
other 27 GO classes are enumerations, which are NOT RS targets —
numeric predicates only, the v38/v40/v75/v81/v85/v87/v89/v94/v96/
v99/v101/v103/v113/v163 convention). One range class
(/native/interface/Port-channel/lisp/mobility/dynamic-eid/
nbr-proxy-reply/requests, uint8 0..5) contributes NO v186 records —
yangson dropped it in full in every v186 batch (21 drops, never
relabeled, BUILD_V186_LOG) — so it is NOT RS-targeted here either;
78 range leaves carry v186 IV/SR/TE depth. This tranche follows the
standard 6-profile × 4-rule train shape over **25 of the 78 range
leaves** (the v40/v177 pattern: RS over a subset, the rest keep
their IV/SR/TE depth only): the leaves not RS-targeted are the
plim cos/precedence/exp value cluster (0..7 leaves), the
private-vlan multi-range leaves, the remaining carrier-delay /
l2protocol-tunnel / srr-queue sibling leaves, and the other
interface-native range leaves not listed in §1. Every profile
targets at least four DISTINCT leaves and no profile reuses the
same leaf in two of its rules (the v23 guard, held in full); with
25 distinct leaves available for 25 leaf-slots, no leaf is reused
across train profiles at all. Train rules touch 25 leaf-slots over
25 distinct range leaves (the P668 pair counts two slots).
Holdout profiles re-predicate train leaves with different
predicates, thresholds and question values (the v23 precedent),
so holdout prompts are disjoint from train prompts by construction
as well as by the zero-overlap gate. No Codex gate.
Corpus v1–v186 files are FROZEN. All v187 work lands as new
files: `gen_corpus_v187.py`, `corpus/parts_v187/`,
`corpus/train_v187_additions.jsonl`,
`corpus/dev_v187_additions.jsonl`, `corpus/holdout_v187.jsonl`,
`corpus/BUILD_V187_LOG.md`, `corpus/manifest_v187_addendum.json`,
`verify_v187_rs.py`, `verify_v187_holdout.py`,
`verify_v187_common.py`. This tranche launches NO training, spends
$0, and publishes nothing to Hugging Face — its records land in
later snapshots.

Baseline (verified 2026-12-09 by line count / manifest
accounting): corpus total **164,094 train**, dev 9,181, holdouts
total 28,437. Coverage after v186 (strict, v3_coverage.py):
**75,161 raw / 39,775 normalized** of 154,052 / 68,248 eligible
(goal 77,026 raw = 50%; 75,161 = 97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v186,
so coverage is expected to stay flat — the gain is RS depth,
reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-09)

All 25 RS-targeted range classes of the v186 `classes()` table
(derived 2026-12-09 with the repo venv python by running the
v186 generator's `classes()` derivation: exactly 106 classes, 79
range / 27 enumeration — matching the v186 plan §1 counts; every
path present in the v186 records, type/range identical to the
v186 §1 values, `must=[]` / `when=[]` on every leaf by the v186
class filter). All paths under `/native/interface/Port-channel/`:

Backup / carrier-delay / uplink:

- `backup/interface/CEM-ACR` — uint8 0..255
- `backup/interface/Loopback` — uint32 0..2147483647
- `carrier-delay/msec` — uint16 0..1000
- `carrier-delay/seconds` — uint8 0..60
- `carrier-delay/down/msec` — uint16 0..1000
- `carrier-delay/up/msec` — uint16 0..1000
- `uplink-extension/interface/CEM-ACR` — uint8 0..255

CTS / L2 tunnel / LACP / LISP:

- `cts/manual/policy/static/sgt` — uint16 2..65521
- `cts/role-based/sgt-map/sgt` — uint16 2..65519
- `l2protocol-tunnel/drop-threshold/cdp/pps_num` — uint16 1..4096
- `l2protocol-tunnel/shutdown-threshold/stp/pps_num` — uint16 1..4096
- `lacp/max-bundle` — uint8 1..8
- `lacp/min-bundle` — uint8 1..16
- `lisp/mobility/liveness/ttl` — uint8 2..255
- `lisp/silent-host/pre-auth/vlan` — uint16 1..4094
- `mlacp/interchassis/group` — uint32 1..4294967295

MPLS / PLIM / queues / switchport:

- `mpls/ldp/igp/sync/delay` — uint8 5..60
- `mpls/traffic-eng/administrative-weight` — uint32 0..4294967295
- `plim/qos/input/policer/bandwidth/bandwidth-value` — uint32 150000..100000000
- `plim/qos/input/weight` — uint16 40..10000
- `srr-queue/bandwidth/share/weight1` — uint8 1..255
- `switchport-config/switchport/port-security-config/port-security/aging/time` — uint16 1..1440
- `switchport-config/switchport/port-security-config/port-security/maxcount/max-addresses` — uint16 1..4097
- `switchport-config/switchport/trunk/native/vlan/vlan-id` — uint16 1..4094
- `xconnect/vcid` — uint32 1..4294967295

Predicate vocabulary (v38/v40/v42/v44/v68/v70/v73/v75/v81/v83/
v103/v113/v163/v177/v179/v183 style): cap, floor, multiple, exactly,
and one pair comparison per profile at most ("X must be below
Y", both values in the question; pair nouns carry no standalone
digits). Every tested value lies inside the leaf's base schema
range — the profile is always the stricter constraint.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P661/P662 v185
holdout; v186 authored no RS profiles). v187 train =
**P663–P668**; v187 holdout = **P669/P670** (reserved — never in
any train/dev record; the generator asserts this). Train
profiles (4 rules × 15 = 60 each, 360 total):

- **P663 port-channel backup and carrier standard**: (1) port-channel
  backup cem-acr cap 200; (2) port-channel backup loopback
  floor 1000; (3) port-channel carrier-delay msec cap 500;
  (4) port-channel carrier-delay seconds multiple of 5.
- **P664 port-channel security and tunnel standard**: (1) port-channel
  cts manual sgt cap 60000; (2) port-channel cts sgt-map sgt
  floor 100; (3) port-channel l2protocol-tunnel drop-threshold
  cdp pps cap 2000; (4) port-channel l2protocol-tunnel
  shutdown-threshold stp pps multiple of 10.
- **P665 port-channel lacp and lisp standard**: (1) port-channel
  lacp max-bundle cap 4; (2) port-channel lacp min-bundle
  floor 2; (3) port-channel lisp liveness ttl multiple of 5;
  (4) port-channel lisp silent-host vlan exactly 100.
- **P666 port-channel mpls and qos standard**: (1) port-channel
  mlacp group floor 1000; (2) port-channel mpls ldp sync delay
  cap 30; (3) port-channel mpls traffic-eng administrative-weight
  multiple of 1000; (4) port-channel plim policer bandwidth
  floor 1000000.
- **P667 port-channel queue and switchport standard**: (1) port-channel
  plim input weight cap 5000; (2) port-channel srr-queue share
  weight one multiple of 5; (3) port-channel port-security aging
  time floor 100; (4) port-channel port-security max-addresses
  cap 2000.
- **P668 port-channel relation standard**: (1) pair — port-channel
  carrier-delay down msec must be below port-channel
  carrier-delay up msec; (2) port-channel uplink cem-acr
  exactly 100; (3) port-channel xconnect vcid floor 1000;
  (4) port-channel trunk native vlan multiple of 10.

Holdout profiles (4 rules × 15 = 60 each, 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold — the v23 precedent):

- **P669 port-channel holdout standard**: (1) port-channel backup
  cem-acr multiple of 10; (2) port-channel carrier-delay msec
  floor 100; (3) port-channel cts manual sgt floor 500;
  (4) port-channel lacp max-bundle exactly 2.
- **P670 port-channel holdout relation standard**: (1) pair —
  port-channel lacp min-bundle must be below port-channel lacp
  max-bundle; (2) port-channel lisp liveness ttl cap 200;
  (3) port-channel plim input weight multiple of 100;
  (4) port-channel xconnect vcid multiple of 1000.

Leaf accounting: train rules touch 25 leaf-slots over the 25
distinct range leaves (the P668 pair counts two slots); no leaf
is reused within or across train profiles. Holdout rules touch
9 further leaf-slots over 9 leaves (the P670 pair counts two
slots), each with a different predicate and threshold from its
train rules. Within-profile leaf-disjointness holds for all
eight profiles (P663–P667, P669 4 distinct each, P668 5 counting
the pair's two leaves, P670 5 counting the pair's two leaves).

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v187** — RS from P669/P670 only, split
   `held_out_v187`, zero prompt overlap against every v1–v186
   file, gated in-generator.
2. **RS Port-channel** — profiles P663–P668 (part `rs_portchannel`).
3. **Finalize** — additions assembly, manifest_v187_addendum
   with strict coverage before/after, BUILD_V187_LOG
   completion, git freeze check on v1–v186 files.

Split quota: RS tranches v23–v185 used quota 24 for the
360-record RS part (realized train 335 / dev 25); carried
unchanged.

Every batch: generate → prompt dedupe → independent
verification (fresh checker per batch) → BUILD_V187_LOG.md
entry → commit, direct to main. No "Co-Authored-By: Muse"
trailer. Publishing: push to origin + coverage Pages refresh
is authorized (Avinash, 2026-12-02); the slm.aag1091.com
public-log clone is NOT touched in this tranche. Hugging Face
publishing still waits.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for the modules/classes
  documented in v61/v65/v72/v76/v78/v80/v84/v86/v88/v90/v92/v93/v104/
  v174/v176/v178/v186 and the 67 NO-GO Port-channel classes of the
  v186 plan §1. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v187

With v187 the Port-channel interface-native subtrees have full
IV/SR/TE/RS depth over the v186 probe map (RS over 25 of the 78
evidenced range classes; the lisp nbr-proxy-reply range class
dropped in full by yangson in v186 keeps no depth in any family).
What remains: the deferred Port-channel protocol subtrees
(ospfv3 first, then isis/ip/ipv6 — 191 GO classes), the other
non-reserved interface list types, cross-family compositions
tranche 2+, or the held B1 library extension. Training stays
held until Avinash says run it in chat; v187 records land in
later snapshots.
