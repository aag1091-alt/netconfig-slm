# Corpus v165 plan — DEPTH tranche 162 (RS, AppGigabitEthernet interface-native profiles)

Status: written 2026-12-08 BEFORE any v165 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v164 supplied IV/SR/TE depth over
the 113 interface-native GO classes of the AppGigabitEthernet slice
and explicitly deferred RS to this tranche (the v154→v155 pattern).
This tranche supplies that RS: hand-authored deployment profiles
embedded in the prompt, each rule a simple declarative predicate over
one v164-ground range leaf, 15 questions per rule, verdicts computed
by the predicate in the generator and re-evaluated independently by
fresh checker code that parses the rule text and the tested value
back out of the prompt. RS records carry `validation: {tool: none}` —
no yangson arbitration applies to profile rules (v23/v25/v27/v29/
v31/v33/v36/v38/v40/v42/v44/v46/v48/v50/v54/v56/v58/v60/v62/v64/v66/
v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/v91/v94/v96/v99/v101/
v103/v105/v107/v109/v111/v113/v115/v117/v119/v121/v123/v125/v127/
v129/v131/v133/v135/v137/v139/v141/v143/v145/v147/v149/v151/v153/
v155/v157/v159/v161/v163 precedent); the base schema facts (ranges)
come from pyang only, via `gen_corpus_v4.wide_facts` / the v164
generator's `classes()` table, and every rule's source path is a
real constrained fact in that supply (re-verified 2026-12-08, §1 —
the v164 probe result checked this run: exactly 113 interface-native
GO classes, 86 range / 27 enumeration, all 24 chosen paths present,
ranges as listed in §1, every class must/when-free by the v164 class
filter; the full v164 GO/NO-GO sets and every native type/range text
are identical to the v154 FastEthernet probe's after list-type
normalization, verified by direct set comparison this run: GO diff
∅, NO-GO diff ∅, type diff ∅). Supply note: the v164 GO set carries
**86 range classes** (the other GO classes are enumerations, which
are NOT RS targets — numeric predicates only, the
v38/v40/v75/v81/v101/v105/v115/v125/v135/v145/v155 convention), so
the standard 6-profile × 4-rule train shape is filled with **24
leaf-disjoint train rules** (24 distinct leaves, no leaf reused
anywhere in train). Holdout profiles re-predicate train leaves with
different predicates, thresholds and question values (the v23
precedent), so holdout prompts are disjoint from train prompts by
construction as well as by the zero-overlap gate. The 24 leaves are
the v155 FastEthernet set with FastEthernet → AppGigabitEthernet,
including `cts/manual/policy/static/sgt` (uint16 2..65521), which is
present under AppGigabitEthernet (v164 plan §1: cts subtree 2 GO /
1 NO-GO), so no substitution is needed. No Codex gate. Corpus
v1–v164 files are FROZEN. All v165 work lands as new files:
`gen_corpus_v165.py`, `corpus/parts_v165/`,
`corpus/train_v165_additions.jsonl`,
`corpus/dev_v165_additions.jsonl`, `corpus/holdout_v165.jsonl`,
`corpus/BUILD_V165_LOG.md`, `corpus/manifest_v165_addendum.json`,
`verify_v165_rs.py`, `verify_v165_holdout.py`,
`verify_v165_common.py`.

Baseline (verified 2026-12-08 by line count / manifest accounting):
corpus total **154,325 train**, dev (incl. base) 8,344, holdouts
total 25,501 (manifest accounting). Coverage after v164 (strict,
v3_coverage.py): **75,147 raw / 39,775 normalized** of 154,052 /
68,248 eligible (goal 77,026 raw = 50%; 75,147 = 97.5% of the
goal). This is a DEPTH tranche over leaves already evidenced in
v164, so coverage is expected to stay flat — the gain is RS depth,
reported as such. No training is launched by this tranche; v165
records land in later snapshots.

## 1. Source paths (pyang facts, re-verified 2026-12-08)

All 24 train rule leaves were re-checked in the v164 probe result
(checked 2026-12-08 this run: exactly 113 interface-native GO
classes, 86 range / 27 enumeration — matching the v164 plan §1
probe counts; every path present, type/range identical to the
v155 values after list-type normalization, `must=[]` / `when=[]`
on every leaf by the v164 class filter). The 24 leaves are the
v155 FastEthernet set with FastEthernet → AppGigabitEthernet:

Access / carrier (4): access-session/limit/max-limit 1..65535;
carrier-delay/msec 0..1000; carrier-delay/seconds 0..60;
channel-group/link 1..4.

Security / energy / EVPN (4): cts/manual/policy/static/sgt
2..65521; energywise/level/range 0..10;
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
first segment, as in v94/v105/v115/v125/v135/v145/v155);
switchport-config/switchport/trunk/native/vlan/vlan-id 1..4094;
xconnect/vcid 1..4294967295.

All paths are prefixed `/native/interface/AppGigabitEthernet/`.
Profiles: P575–P580 train (6 profiles × 4 rules × 15 questions =
360 records), P581/P582 holdout (2 profiles × 4 rules × 15 = 120
records). Profile ids continue the global sequence (…P573/P574
v163 holdout; v164 authored no RS profiles). Every profile targets
four DISTINCT leaves (the v23 P32 collision lesson); no leaf is
reused anywhere in train. All question values lie inside the leaf's
base schema range, so every verdict is decided by the profile
predicate alone. The remaining 62 v164 range classes and all
enumeration classes keep their v164 IV/SR/TE depth only. Rule
predicates, thresholds and question values are carried from v155
unchanged (the ranges are identical); only the interface list
type in the paths and the profile titles/ids change, so no prompt
can collide with a v155 record (gated by the dedupe check against
every earlier file, as always).

## 2. Reservations (holdout first)

Holdout-v165 is generated BEFORE any train part, from profiles
P581/P582 only (plan §1); their profile ids never appear in
train/dev (asserted in-generator). Reserved holdout pools from
earlier tranches (the 20,220 reserved-list interface facts, the
2,300 reserved-hash non-interface facts) stay holdout-only and are
NOT used here — holdout-v165 reservations are the fresh P581/P582
profile material.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v165** — RS from P581/P582 only, split `held_out_v165`,
   zero prompt overlap against every v1–v164 file, gated
   in-generator.
2. **RS AppGigabitEthernet** — profiles P575–P580 (part `rs_age`).
3. **Finalize** — additions assembly, manifest_v165_addendum with
   strict coverage before/after, BUILD_V165_LOG.md completion, git
   freeze check on v1–v164 files.

Split quota: RS tranches v23–v163 used quota 24 for the 360-record
RS part (realized train 335 / dev 25); carried unchanged.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V165_LOG.md entry → commit, direct
to main. No "Co-Authored-By: Muse" trailer. Publishing: push to
origin + coverage Pages refresh is authorized (Avinash, 2026-12-02);
the slm.aag1091.com public-log clone is NOT touched in this tranche.
Hugging Face publishing still waits.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for the modules/classes
  documented in v61/v65/v72/v76/v78/v80/v84/v86/v88/v90/v92/v93/v104
  and the 63 NO-GO AppGigabitEthernet classes of the v164 plan §1.
  Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v165

With v165 the AppGigabitEthernet interface-native subtrees have full
IV/SR/TE/RS depth over the v164 probe map (RS over 24 of the
86 range leaves; the remaining 62 range leaves and the enumeration
classes keep IV/SR/TE depth only). Next frontiers: the deferred
protocol-under-AppGigabitEthernet subtrees (ospfv3 first, the
v95/v106/v116/v126/v136/v146/v156 order), the remaining interface
list types, cross-family compositions tranche 2+, or the held B1
library extension. No new training is launched by this tranche;
v165 records land in later snapshots.
