# Corpus v145 plan — DEPTH tranche 142 (RS, FourHundredGigE interface-native profiles)

Status: written 2026-12-07 BEFORE any v145 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v144 supplied IV/SR/TE depth over
the 111 interface-native GO classes of the FourHundredGigE slice
and explicitly deferred RS to this tranche (the v134→v135 pattern).
This tranche supplies that RS: hand-authored deployment profiles
embedded in the prompt, each rule a simple declarative predicate over
one v144-ground range leaf, 15 questions per rule, verdicts computed
by the predicate in the generator and re-evaluated independently by
fresh checker code that parses the rule text and the tested value
back out of the prompt. RS records carry `validation: {tool: none}` —
no yangson arbitration applies to profile rules (v23/v25/v27/v29/
v31/v33/v36/v38/v40/v42/v44/v46/v48/v50/v54/v56/v58/v60/v62/v64/v66/
v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/v91/v94/v96/v99/v101/
v103/v105/v107/v109/v111/v113/v115/v117/v119/v121/v123/v125/v127/
v129/v131/v133/v135/v137/v139/v141/v143 precedent); the base
schema facts (ranges) come from pyang only, via
`gen_corpus_v4.wide_facts` / the v144 generator's `classes()` table,
and every rule's source path is a real constrained fact in that
supply (re-verified 2026-12-07, §1 — the v144 probe result checked
this run: exactly 111 interface-native GO classes, 84 range /
27 enumeration, all 24 chosen paths present, ranges as listed in
§1, every class must/when-free by the v144 class filter). Supply note:
the v144 GO set carries **84 range classes** (the other GO classes are
enumerations, which are NOT RS targets — numeric predicates only, the
v38/v40/v75/v81/v101/v105/v115/v125/v135 convention), so the standard
6-profile × 4-rule train shape is filled with **24 leaf-disjoint
train rules** (24 distinct leaves, no leaf reused anywhere in train).
Holdout profiles re-predicate train leaves with different predicates,
thresholds and question values (the v23 precedent), so holdout prompts
are disjoint from train prompts by construction as well as by the
zero-overlap gate. **cts substitution (carried, disclosed):** the
v125/v135 leaf set carried `cts/manual/policy/static/sgt`
(2..65521) as one of its 24 leaves in v125; the whole cts subtree
does NOT exist under FourHundredGigE either (v144 plan §1 — the
three cts classes are absent, not NO-GO, exactly as under
TwoHundredGigE). That one rule slot stays re-targeted to
`mpls/traffic-eng/administrative-weight` (uint32 0..4294967295), the
v135 substitution, keeping the cap-32768 predicate and question
values unchanged — every tested value lies inside 0..4294967295.
The other 23 leaves are the v135 set with TwoHundredGigE →
FourHundredGigE. No Codex gate. Corpus v1–v144 files are FROZEN.
All v145 work lands as new files: `gen_corpus_v145.py`,
`corpus/parts_v145/`, `corpus/train_v145_additions.jsonl`,
`corpus/dev_v145_additions.jsonl`, `corpus/holdout_v145.jsonl`,
`corpus/BUILD_V145_LOG.md`, `corpus/manifest_v145_addendum.json`,
`verify_v145_rs.py`, `verify_v145_holdout.py`,
`verify_v145_common.py`.

Baseline (verified 2026-12-07 by line count / manifest accounting):
corpus total **143,312 train**, dev (incl. base) 7,558, holdouts
total 22,281 (manifest accounting). Coverage after v144 (strict,
v3_coverage.py): **75,134 raw / 39,775 normalized** of 154,052 /
68,248 eligible (goal 77,026 raw = 50%; 75,134 = 97.5% of the
goal). This is a DEPTH tranche over leaves already evidenced in
v144, so coverage is expected to stay flat — the gain is RS depth,
reported as such. The full-corpus training run on the corrected
v143 snapshot was launched at Avinash's word on 2026-12-07 and
proceeds separately; this tranche launches NO training, spends $0,
and publishes nothing to Hugging Face — its records land in later
snapshots.

## 1. Source paths (pyang facts, re-verified 2026-12-07)

All 24 train rule leaves were re-checked in the v144 probe result
(checked 2026-12-07 this run: exactly 111 interface-native GO
classes, 84 range / 27 enumeration — matching the v144 plan §1
probe counts; every path present, type/range identical to the
v135 values after list-type normalization, `must=[]` / `when=[]`
on every leaf by the v144 class filter). The 24 leaves are the
v135 TwoHundredGigE set with TwoHundredGigE → FourHundredGigE,
including the disclosed substitution:

Access / carrier (4): access-session/limit/max-limit 1..65535;
carrier-delay/msec 0..1000; carrier-delay/seconds 0..60;
channel-group/link 1..4.

Security / energy / EVPN (4): mpls/traffic-eng/administrative-weight
0..4294967295 (SUBSTITUTED for cts/manual/policy/static/sgt, absent
under FourHundredGigE — see header); energywise/level/range 0..10;
evpn/ethernet-segment/df-election-new/df-wait-time/msec 1..999;
evpn/ethernet-segment/df-election-new/preempt-time 1..3600.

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
first segment, as in v94/v105/v115/v125/v135); switchport-config/
switchport/trunk/native/vlan/vlan-id 1..4094; xconnect/vcid
1..4294967295.

All paths are prefixed `/native/interface/FourHundredGigE/`.
Profiles: P495–P500 train (6 profiles × 4 rules × 15 questions =
360 records), P501/P502 holdout (2 profiles × 4 rules × 15 = 120
records). Profile ids continue the global sequence (…P493/P494
v143 holdout; v144 authored no RS profiles). Every profile targets
four DISTINCT leaves (the v23 P32 collision lesson); no leaf is
reused anywhere in train. All question values lie inside the leaf's
base schema range, so every verdict is decided by the profile
predicate alone. The remaining 60 v144 range classes and all
enumeration classes keep their v144 IV/SR/TE depth only. Rule
predicates, thresholds and question values are carried from v135
unchanged (the ranges are identical, incl. the substituted leaf's
cap rule); only the interface list type in the paths and the
profile titles/ids change, so no prompt can collide with a v135
record (gated by the dedupe check against every earlier file, as
always).

## 2. Reservations (holdout first)

Holdout-v145 is generated BEFORE any train part, from profiles
P501/P502 only (plan §1); their profile ids never appear in
train/dev (asserted in-generator). Reserved holdout pools from
earlier tranches (the 20,220 reserved-list interface facts, the
2,300 reserved-hash non-interface facts) stay holdout-only and are
NOT used here — holdout-v145 reservations are the fresh P501/P502
profile material.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v145** — RS from P501/P502 only, split `held_out_v145`,
   zero prompt overlap against every v1–v144 file, gated
   in-generator.
2. **RS FourHundredGigE** — profiles P495–P500 (part `rs_400g`).
3. **Finalize** — additions assembly, manifest_v145_addendum with
   strict coverage before/after, BUILD_V145_LOG.md completion, git
   freeze check on v1–v144 files.

Split quota: RS tranches v23–v143 used quota 24 for the 360-record
RS part (realized train 335 / dev 25); carried unchanged.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V145_LOG.md entry → commit, direct
to main. No "Co-Authored-By: Muse" trailer. Publishing: push to
origin + coverage Pages refresh is authorized (Avinash, 2026-12-02);
the slm.aag1091.com public-log clone is NOT touched in this tranche.
Hugging Face publishing still waits.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for the modules/classes
  documented in v61/v65/v72/v76/v78/v80/v84/v86/v88/v90/v92/v93/v104
  and the 61 NO-GO FourHundredGigE classes of the v144 plan §1.
  Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v145

With v145 the FourHundredGigE interface-native subtrees have full
IV/SR/TE/RS depth over the v144 probe map (RS over 24 of the
84 range leaves; the remaining 60 range leaves and the enumeration
classes keep IV/SR/TE depth only). Next frontiers: the deferred
protocol-under-FourHundredGigE subtrees (ospfv3 first, the
v95/v106/v116/v126/v136 order), the remaining interface list
types, cross-family compositions tranche 2+, or the held B1
library extension. No new training is launched by this tranche:
the full-corpus run on the corrected v143 snapshot was launched
at Avinash's word on 2026-12-07 and proceeds separately; v145
records land in later snapshots.
