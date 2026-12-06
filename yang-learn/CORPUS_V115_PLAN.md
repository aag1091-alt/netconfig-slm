# Corpus v115 plan — DEPTH tranche 112 (RS, FortyGigabitEthernet interface-native profiles)

Status: written 2026-12-06 BEFORE any v115 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v114 supplied IV/SR/TE depth over
the 112 interface-native GO classes of the FortyGigabitEthernet slice
and explicitly deferred RS to this tranche (the v104→v105 pattern).
This tranche supplies that RS: hand-authored deployment profiles
embedded in the prompt, each rule a simple declarative predicate over
one v114-ground range leaf, 15 questions per rule, verdicts computed
by the predicate in the generator and re-evaluated independently by
fresh checker code that parses the rule text and the tested value
back out of the prompt. RS records carry `validation: {tool: none}` —
no yangson arbitration applies to profile rules (v23/v25/v27/v29/
v31/v33/v36/v38/v40/v42/v44/v46/v48/v50/v54/v56/v58/v60/v62/v64/v66/
v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/v91/v94/v96/v99/v101/
v103/v105/v107/v109/v111/v113 precedent); the base schema facts
(ranges) come from pyang only, via `gen_corpus_v4.wide_facts` / the
v114 generator's `classes()` table, and every rule's source path is
a real constrained fact in that supply (re-verified 2026-12-06, §1 —
the v114 derivation re-run this run: exactly 112 classes, 85 range /
27 enumeration; all 24 chosen paths present, ranges identical to
the v105 TenGigabitEthernet values after list-type normalization,
every class must/when-free by the v114 class filter). Supply note:
the v114 GO set carries **85 range classes** (the other GO classes
are enumerations, which are NOT RS targets — numeric predicates
only, the v38/v40/v75/v81/v101/v105 convention), so the standard
6-profile × 4-rule train shape is filled with **24 leaf-disjoint
train rules** (24 distinct leaves, no leaf reused anywhere in
train). Holdout profiles re-predicate train leaves with different
predicates, thresholds and question values (the v23 precedent), so
holdout prompts are disjoint from train prompts by construction as
well as by the zero-overlap gate. No Codex gate. Corpus v1–v114
files are FROZEN. All v115 work lands as new files:
`gen_corpus_v115.py`, `corpus/parts_v115/`,
`corpus/train_v115_additions.jsonl`,
`corpus/dev_v115_additions.jsonl`, `corpus/holdout_v115.jsonl`,
`corpus/BUILD_V115_LOG.md`, `corpus/manifest_v115_addendum.json`,
`verify_v115_rs.py`, `verify_v115_holdout.py`,
`verify_v115_common.py`.

Baseline (verified 2026-12-06 by manifest accounting in
BUILD_V114_LOG): corpus total **126,857 train**, dev (incl. base)
6,374, holdouts total 17,465. Coverage after v114 (strict,
v3_coverage.py): **75,125 raw / 39,775 normalized** of 154,052 /
68,248 eligible (goal 77,026 raw = 50%; 75,125 = 97.5% of the
goal). This is a DEPTH tranche over leaves already evidenced in
v114, so coverage is expected to stay flat — the gain is RS depth,
reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-06)

All 24 train rule leaves were re-checked in the v114 `classes()`
table (derived 2026-12-06 with the repo venv python: exactly 112
classes, 85 range / 27 enumeration — matching the v114 plan §1
probe counts; every path present in transparent form, type/range
identical to the v105 values after list-type normalization,
`must=[]` / `when=[]` on every leaf by the v114 class filter). The
24 leaves are the v105 TenGigabitEthernet set with
TenGigabitEthernet → FortyGigabitEthernet:

Access / carrier (4): access-session/limit/max-limit 1..65535;
carrier-delay/msec 0..1000; carrier-delay/seconds 0..60;
channel-group/link 1..4.

Security / energy / EVPN (4): cts/manual/policy/static/sgt
2..65521; energywise/level/range 0..10; evpn/ethernet-segment/
df-election-new/df-wait-time/msec 1..999; evpn/ethernet-segment/
df-election-new/preempt-time 1..3600.

Tunnel / aggregation / LISP (4): l2protocol-tunnel/drop-threshold/
cdp/pps_num 1..4096; l2protocol-tunnel/shutdown-threshold/stp/
pps_num 1..4096; lacp/port-priority 0..65535; lisp/mobility/
liveness/ttl 2..255.

MPLS / PAgP / PLIM (4): mpls/ldp/igp/sync/delay 5..60; pagp/timer
45..90; plim/qos/input/policer/bandwidth/bandwidth-value
150000..100000000; plim/qos/input/weight 40..10000.

PnP / queue / port-security (4): pnp/startup-vlan 2..4094;
srr-queue/bandwidth/share/weight1 1..255; switchport-config/
switchport/port-security-config/port-security/aging/time 1..1440;
switchport-config/switchport/port-security-config/port-security/
maximum-address-config/maximum/maximum 1..4096.

Switchport (4): switchport-config/switchport/priority/extend/cos
0..7; switchport-config/switchport/private-vlan/host-association/
primary-range 2..1001 | 1006..4094 (all question values lie in the
first segment, as in v94/v105); switchport-config/switchport/trunk/
native/vlan/vlan-id 1..4094; xconnect/vcid 1..4294967295.

All paths are prefixed `/native/interface/FortyGigabitEthernet/`.
Profiles: P375–P380 train (6 profiles × 4 rules × 15 questions =
360 records), P381/P382 holdout (2 profiles × 4 rules × 15 = 120
records). Profile ids continue the global sequence (…P373/P374
v113 holdout; v114 authored no RS profiles). Every profile targets
four DISTINCT leaves (the v23 P32 collision lesson); no leaf is
reused anywhere in train. All question values lie inside the leaf's
base schema range, so every verdict is decided by the profile
predicate alone. The remaining 61 v114 range classes and all
enumeration classes keep their v114 IV/SR/TE depth only. Rule
predicates, thresholds and question values are carried from v105
unchanged (the ranges are identical); only the interface list type
in the paths and the profile titles/ids change, so no prompt can
collide with a v105 record (gated by the dedupe check against every
earlier file, as always).

## 2. Reservations (holdout first)

Holdout-v115 is generated BEFORE any train part, from profiles
P381/P382 only (plan §1); their profile ids never appear in
train/dev (asserted in-generator). Reserved holdout pools from
earlier tranches (the 20,220 reserved-list interface facts, the
2,300 reserved-hash non-interface facts) stay holdout-only and are
NOT used here — holdout-v115 reservations are the fresh P381/P382
profile material.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v115** — RS from P381/P382 only, split `held_out_v115`,
   zero prompt overlap against every v1–v114 file, gated
   in-generator.
2. **RS FortyGigabitEthernet** — profiles P375–P380.
3. **Finalize** — additions assembly, manifest_v115_addendum with
   strict coverage before/after, BUILD_V115_LOG completion, git
   freeze check on v1–v114 files.

Split quota: RS tranches v23–v113 used quota 24 for the 360-record
RS part (realized train 335 / dev 25); carried unchanged.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V115_LOG.md entry → commit, direct
to main. No "Co-Authored-By: Muse" trailer. Publishing: push to
origin + coverage Pages refresh is authorized (Avinash, 2026-12-02);
the slm.aag1091.com public-log clone is NOT touched in this tranche.
Hugging Face publishing still waits.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for the modules/classes
  documented in v61/v65/v72/v76/v78/v80/v84/v86/v88/v90/v92/v93/v104
  and the 63 NO-GO FortyGigabitEthernet classes of the v114 plan §1.
  Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v115

With v115 the FortyGigabitEthernet interface-native subtrees have
full IV/SR/TE/RS depth over the v114 probe map (RS over 24 of the
85 range leaves; the remaining 61 range leaves and the enumeration
classes keep IV/SR/TE depth only). Next frontiers: the deferred
protocol-under-FortyGig subtrees (ospfv3 first, the v106 order),
the remaining interface list types, cross-family compositions
tranche 2+, or the held B1 library extension. Training stays held
until Avinash says run it in chat.
