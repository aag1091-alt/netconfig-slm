# Corpus v94 plan — DEPTH tranche 92 (RS, GigabitEthernet interface-native profiles)

Status: written 2026-12-05 BEFORE any v94 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v93 supplied IV/SR/TE depth over
the 113 interface-native GO classes of the GigabitEthernet slice and
explicitly deferred RS to this tranche (the v90→v91 pattern). This
tranche supplies that RS: hand-authored deployment profiles embedded
in the prompt, each rule a simple declarative predicate over one
v93-ground range leaf, 15 questions per rule, verdicts computed by
the predicate in the generator and re-evaluated independently by
fresh checker code that parses the rule text and the tested value
back out of the prompt. RS records carry `validation: {tool: none}` —
no yangson arbitration applies to profile rules (v23/v25/v27/v29/
v31/v33/v36/v38/v40/v42/v44/v46/v48/v50/v54/v56/v58/v60/v62/v64/
v66/v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/v91 precedent); the
base schema facts (ranges) come from pyang only, via
`gen_corpus_v4.wide_facts` / the v93 generator's `classes()` table,
and every rule's source path is a real constrained fact in that
supply (re-verified 2026-12-05, §1 — all chosen paths present,
ranges identical to the v93 §1 yangson-probed values, every class
must/when-free). Supply note: the v93 GO set carries **86 range
classes** (the other GO classes are enumerations, which are NOT RS
targets — numeric predicates only, the v38/v40/v75/v81/v85/v87/v89
convention), so the standard 6-profile × 4-rule train shape is
filled with **24 leaf-disjoint train rules** (24 distinct leaves,
no leaf reused anywhere in train). Holdout profiles re-predicate
train leaves with different predicates, thresholds and question
values (the v23 precedent), so holdout prompts are disjoint from
train prompts by construction as well as by the zero-overlap gate.
No Codex gate. Corpus v1–v93 files are FROZEN. All v94 work lands
as new files: `gen_corpus_v94.py`, `corpus/parts_v94/`,
`corpus/train_v94_additions.jsonl`, `corpus/dev_v94_additions.jsonl`,
`corpus/holdout_v94.jsonl`, `corpus/BUILD_V94_LOG.md`,
`corpus/manifest_v94_addendum.json`, `verify_v94_rs.py`,
`verify_v94_holdout.py`, `verify_v94_common.py`.

Baseline (verified 2026-12-05 by line count): corpus total
**115,472 train**, dev (incl. base) 5,546, holdouts total 14,133.
Coverage after v93 (strict, v3_coverage.py): **75,111 raw /
39,775 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 75,111 = 97.5% of the goal). This is a DEPTH tranche over
leaves already evidenced in v93, so coverage is expected to stay
flat — the gain is RS depth, reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-05)

All 24 train rule leaves were re-checked in the v93 `classes()`
table (which derives exactly the v93 §1 GO set from the wide pyang
supply): every path present (transparent form), type/range identical
to the v93 §1 yangson-probed values, `must=[]` / `when=[]` on every
leaf:

Access / carrier (4 range classes used):

- `/native/interface/GigabitEthernet/access-session/limit/max-limit` — 1..65535
- `/native/interface/GigabitEthernet/carrier-delay/msec` — 0..1000
- `/native/interface/GigabitEthernet/carrier-delay/seconds` — 0..60
- `/native/interface/GigabitEthernet/channel-group/link` — 1..4

Security / energy / EVPN (4 range classes used):

- `/native/interface/GigabitEthernet/cts/manual/policy/static/sgt` — 2..65521
- `/native/interface/GigabitEthernet/energywise/level/range` — 0..10
- `/native/interface/GigabitEthernet/evpn/ethernet-segment/df-election-new/df-wait-time/msec` — 1..999
- `/native/interface/GigabitEthernet/evpn/ethernet-segment/df-election-new/preempt-time` — 1..3600

Tunnel / aggregation / LISP (4 range classes used):

- `/native/interface/GigabitEthernet/l2protocol-tunnel/drop-threshold/cdp/pps_num` — 1..4096
- `/native/interface/GigabitEthernet/l2protocol-tunnel/shutdown-threshold/stp/pps_num` — 1..4096
- `/native/interface/GigabitEthernet/lacp/port-priority` — 0..65535
- `/native/interface/GigabitEthernet/lisp/mobility/liveness/ttl` — 2..255

MPLS / PAgP / PLIM (4 range classes used):

- `/native/interface/GigabitEthernet/mpls/ldp/igp/sync/delay` — 5..60
- `/native/interface/GigabitEthernet/pagp/timer` — 45..90
- `/native/interface/GigabitEthernet/plim/qos/input/policer/bandwidth/bandwidth-value` — 150000..100000000
- `/native/interface/GigabitEthernet/plim/qos/input/weight` — 40..10000

PnP / queue / port-security (4 range classes used):

- `/native/interface/GigabitEthernet/pnp/startup-vlan` — 2..4094
- `/native/interface/GigabitEthernet/srr-queue/bandwidth/share/weight1` — 1..255
- `/native/interface/GigabitEthernet/switchport-config/switchport/port-security-config/port-security/aging/time` — 1..1440
- `/native/interface/GigabitEthernet/switchport-config/switchport/port-security-config/port-security/maximum-address-config/maximum/maximum` — 1..4096

Switchport (4 range classes used):

- `/native/interface/GigabitEthernet/switchport-config/switchport/priority/extend/cos` — 0..7
- `/native/interface/GigabitEthernet/switchport-config/switchport/private-vlan/host-association/primary-range` — 2..1001
- `/native/interface/GigabitEthernet/switchport-config/switchport/trunk/native/vlan/vlan-id` — 1..4094
- `/native/interface/GigabitEthernet/xconnect/vcid` — 1..4294967295

Profiles: P295–P300 train (6 profiles × 4 rules × 15 questions =
360 records), P301/P302 holdout (2 profiles × 4 rules × 15 = 120
records). Every profile targets four DISTINCT leaves (the v23 P32
collision lesson); no leaf is reused anywhere in train. All question
values lie inside the leaf's base schema range, so every verdict is
decided by the profile predicate alone. The remaining 62 v93 range
classes and all enumeration classes keep their v93 IV/SR/TE depth
only.

## 2. Reservations (holdout first)

Holdout-v94 is generated BEFORE any train part, from profiles
P301/P302 only (plan §1); their profile ids never appear in
train/dev (asserted in-generator). Reserved holdout pools from
earlier tranches (the 20,220 reserved-list interface facts, the
2,300 reserved-hash non-interface facts) stay holdout-only and are
NOT used here — holdout-v94 reservations are the fresh P301/P302
profile material.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v94** — RS from P301/P302 only, split `held_out_v94`,
   zero prompt overlap against every v1–v93 file, gated
   in-generator.
2. **RS GigabitEthernet** — profiles P295–P300.
3. **Finalize** — additions assembly, manifest_v94_addendum with
   strict coverage before/after, BUILD_V94_LOG completion, git
   freeze check on v1–v93 files.

Split quota: RS tranches v23–v91 used quota 24 for the 360-record
RS part (realized train 335 / dev 25); carried unchanged.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V94_LOG.md entry → commit, direct
to main. No "Co-Authored-By: Muse" trailer. Publishing: push to
origin + coverage Pages refresh is authorized (Avinash, 2026-12-02);
the slm.aag1091.com public-log clone is NOT touched in this tranche.
Hugging Face publishing still waits.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for the modules/classes
  documented in v61/v65/v72/v76/v78/v80/v84/v86/v88/v90/v92 and
  the 64 NO-GO GigabitEthernet classes of the v93 plan §1.
  Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v94

With v94 the GigabitEthernet interface-native subtrees have full
IV/SR/TE/RS depth over the v93 probe map (RS over 24 of the 86
range leaves; the remaining 62 range leaves and the enumeration
classes keep IV/SR/TE depth only). What remains: the deferred
protocol-under-Gi subtrees (ospfv3 first), the other interface list
types, cross-family compositions, or the held B1 library extension.
Training stays held until Avinash says run it; the future run's
base model is NOT Qwen (US model, "Thinking Systems Inkling 2
Mini", name as he stated it). (The full-corpus Tinker run completed
2026-12-05 at Avinash's direct word in chat is separate work,
observed and left untouched by this job; this tranche does no
training, $0 spend.)
