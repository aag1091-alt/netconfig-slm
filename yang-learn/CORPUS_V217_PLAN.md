# Corpus v217 plan — DEPTH tranche 214 (RS, Vlan interface-native profiles)

Status: written 2026-12-11 BEFORE any v217 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v216 supplied IV/SR/TE depth over
the 94 Vlan interface-native GO classes of the v216 probe
and explicitly deferred RS to this tranche (the v206→v207 pattern).
This tranche supplies that RS: hand-authored deployment profiles
embedded in the prompt, each rule a simple declarative predicate over
one v216-ground range leaf, 15 questions per rule, verdicts computed
by the predicate in the generator and re-evaluated independently by
fresh checker code that parses the rule text and the tested value
back out of the prompt. RS records carry `validation: {tool: none}` —
no yangson arbitration applies to profile rules (v23/v25/v27/v29/
v31/v33/v36/v38/v40/v42/v44/v46/v48/v50/v54/v56/v58/v60/v62/v64/v66/
v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/v91/v94/v96/v99/v101/
v103/v105/v107/v109/v111/v113/v115/v117/v119/v121/v123/v125/v127/
v129/v131/v133/v135/v137/v139/v141/v143/v145/v147/v149/v151/v153/
v155/v157/v159/v161/v163/v165/v167/v169/v171/v173/v175/v177/v179/
v181/v183/v185/v187/v189/v191/v193/v195/v197/v199/v201/v203/v205/
v207/v209/v211/v213/v215 precedent); the
base schema facts (ranges) come from pyang only, via
`gen_corpus_v4.wide_facts` / the v216 generator's `classes()` table,
and every rule's source path is a real constrained fact in that
supply (re-verified 2026-12-11, §1 — the v216 derivation re-run this
run: exactly 94 classes, 71 range / 23 enumeration, 0 PRE_EXCLUDED;
all 24 chosen paths present in the v216 classes() table AND in the
v216 train/dev/holdout records, ranges identical to the v216 §1
values, every class must/when-free by the v216 class filter;
derive_v217.py + derive_out.txt in hidden_files/v217probe/).
Supply note: the v216 GO set carries **71 range classes** (the other
23 GO classes are enumerations), so the standard 6-profile × 4-rule
train shape is filled with **24 leaf-disjoint train rules** over
**24 of the 71 range leaves** (the v40/v187/v203/v207 pattern: RS over a
subset, the rest keep their IV/SR/TE depth only). The 47 leaves not
RS-targeted include the backup MFR leaf, the cos-value3–cos-value8
leaves (6), the precedence-value4–precedence-value8 leaves (5), the
l2protocol-tunnel threshold leaves (14), the glbp timers/weighting
leaves, the srr-queue weights, and the uplink-extension leaves.
Substitution disclosed: three leaves targeted in v207
(lacp/port-priority, pagp/port-priority, pagp/timer) do not exist
under Vlan; P785/P790 use the three glbp range leaves instead
(priority, range, preempt delay minimum), all verified in §1.
Holdout profiles re-predicate train leaves with different
predicates, thresholds and question values (the v23 precedent), so
holdout prompts are disjoint from train prompts by construction as
well as by the zero-overlap gate. No Codex gate.
Corpus v1–v216 files are FROZEN. All v217 work lands as new files:
`gen_corpus_v217.py`, `corpus/parts_v217/`,
`corpus/train_v217_additions.jsonl`,
`corpus/dev_v217_additions.jsonl`, `corpus/holdout_v217.jsonl`,
`corpus/BUILD_V217_LOG.md`, `corpus/manifest_v217_addendum.json`,
`verify_v217_rs.py`, `verify_v217_holdout.py`,
`verify_v217_common.py`. This tranche launches NO training, spends
$0, and publishes nothing to Hugging Face — its records land in
later snapshots.

Baseline (verified 2026-12-11 by line count / manifest accounting):
corpus total **178,022 train**, dev 10,375, holdouts total 32,627.
Coverage after v216 (strict, v3_coverage.py): **75,175 raw /
39,775 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw =
50%; 75,175 = 97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v216,
so coverage is expected to stay flat — the gain is RS depth,
reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-11)

All 24 RS-targeted range classes of the v216 `classes()` table
(the v216 plan §1 derivation: exactly 94 classes, 71
range / 23 enumeration — matching the v216 probe counts;
every path present in transparent form, type/range identical to
the v216 §1 values, `must=[]` / `when=[]` on every leaf by the v216
class filter):

Backup / carrier-delay down (P783 train):

- `/native/interface/Vlan/backup/interface/CEM-ACR` — uint8 0..255
- `/native/interface/Vlan/backup/interface/Loopback` — uint32 0..2147483647
- `/native/interface/Vlan/carrier-delay/down/msec` — uint16 0..1000
- `/native/interface/Vlan/carrier-delay/down/seconds` — uint8 0..60

Carrier-delay (P784 train):

- `/native/interface/Vlan/carrier-delay/msec` — uint16 0..1000
- `/native/interface/Vlan/carrier-delay/seconds` — uint8 0..60
- `/native/interface/Vlan/carrier-delay/up/msec` — uint16 0..1000
- `/native/interface/Vlan/carrier-delay/up/seconds` — uint8 0..60

CTS / GLBP (P785 train):

- `/native/interface/Vlan/cts/manual/policy/static/sgt` — uint16 2..65521
- `/native/interface/Vlan/glbp/range/priority` — uint8 1..255
- `/native/interface/Vlan/glbp/range/range` — uint16 0..1023
- `/native/interface/Vlan/glbp/range/preempt/delay/minimum` — uint16 0..3600

PLIM CoS (P786 train):

- `/native/interface/Vlan/plim/qos/input/map/cos/cos-list/cos-value1` — uint8 0..7
- `/native/interface/Vlan/plim/qos/input/map/cos/cos-list/cos-value2` — uint8 0..7
- `/native/interface/Vlan/plim/qos/input/map/cos/cos-range/start-range-val` — uint8 0..7
- `/native/interface/Vlan/plim/qos/input/map/cos/cos-range/end-range-val` — uint8 0..7

PLIM precedence / EXP (P787 train):

- `/native/interface/Vlan/plim/qos/input/map/ip/precedence/precedence-value1` — uint8 0..7
- `/native/interface/Vlan/plim/qos/input/map/ip/precedence/precedence-value2` — uint8 0..7
- `/native/interface/Vlan/plim/qos/input/map/ip/precedence/precedence-value3` — uint8 0..7
- `/native/interface/Vlan/plim/qos/input/map/mpls/exp/exp` — uint8 0..7

PLIM policer / queue (P788 train):

- `/native/interface/Vlan/plim/qos/input/policer/bandwidth/bandwidth-value` — uint32 150000..100000000
- `/native/interface/Vlan/plim/qos/input/queue_new/strict-priority/pause/threshold` — uint8 0..99
- `/native/interface/Vlan/plim/qos/input/queue_new/zero/pause/threshold` — uint8 0..99
- `/native/interface/Vlan/plim/qos/input/weight` — uint16 40..10000

Profiles: P783–P788 train (6 profiles × 4 rules × 15 questions =
360 records), P789/P790 holdout (2 profiles × 4 rules × 15 = 120
records). Profile ids continue the global sequence (…P781/P782
v215 holdout; v216 authored no RS profiles — verified by a
corpus-wide profile-id scan this run, highest in use = P782). Every profile
targets four DISTINCT leaves (the v23 P32 collision lesson); no leaf
is reused anywhere in train. All question values lie inside the
leaf's base schema range, so every verdict is decided by the profile
predicate alone.

Profile definitions:

- **P783 backup and carrier-delay down standard**: (1) backup
  interface CEM-ACR cap 200; (2) backup interface Loopback floor
  1000; (3) carrier-delay down msec multiple of 100; (4)
  carrier-delay down seconds exactly 30.
- **P784 carrier-delay standard**: (1) carrier-delay msec cap 800;
  (2) carrier-delay seconds floor 10; (3) carrier-delay up msec
  multiple of 250; (4) carrier-delay up seconds exactly 20.
- **P785 cts and glbp standard**: (1) cts static sgt cap
  60000; (2) glbp priority floor 100; (3) glbp range multiple
  of 16; (4) glbp preempt delay minimum exactly 60.
- **P786 plim cos standard**: (1) plim cos-value1 cap 5; (2) plim
  cos-value2 floor 2; (3) plim cos-range start-range-val multiple
  of 2; (4) plim cos-range end-range-val exactly 7.
- **P787 plim precedence and exp standard**: (1) plim
  precedence-value1 cap 6; (2) plim precedence-value2 floor 1;
  (3) plim precedence-value3 multiple of 3; (4) plim mpls exp
  exactly 4.
- **P788 plim policer and queue standard**: (1) plim policer
  bandwidth-value cap 50000000; (2) plim strict-priority pause
  threshold floor 10; (3) plim zero pause threshold multiple of 5;
  (4) plim weight exactly 100.

Holdout profiles (4 rules × 15 = 60 each, 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold — the v23 precedent):

- **P789 holdout standard**: (1) backup interface CEM-ACR floor 50;
  (2) carrier-delay msec multiple of 200; (3) cts static sgt floor
  1000; (4) plim policer bandwidth-value floor 1000000.
- **P790 holdout relation standard**: (1) glbp preempt delay
  minimum cap 75; (2) plim weight multiple of 25; (3) carrier-delay
  seconds exactly 45; (4) glbp range floor 32.

## 2. Reservations (holdout first)

Holdout-v217 is generated BEFORE any train part, from profiles
P789/P790 only (§1); their profile ids never appear in train/dev
(asserted in-generator). Reserved holdout pools from earlier
tranches (the 20,220 reserved-list interface facts, the 2,300
reserved-hash non-interface facts) stay holdout-only and are NOT
used here — holdout-v217 reservations are the fresh P789/P790
profile material.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v217** — RS from P789/P790 only, split
   `held_out_v217`, zero prompt overlap against every v1–v216
   file, gated in-generator.
2. **RS Vlan** — profiles P783–P788 (part
   `rs_vlan`).
3. **Finalize** — additions assembly, manifest_v217_addendum
   with strict coverage before/after, BUILD_V217_LOG
   completion, git freeze check on v1–v216 files.

Split quota: RS tranches v23–v215 used quota 24 for the
360-record RS part (realized train 335 / dev 25); carried
unchanged.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V217_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

Generator: `gen_corpus_v217.py` (adapted from gen_corpus_v207.py;
disclosed adaptations: scope Virtual-Template → Vlan, version
v207 → v217 throughout, supply references v206 → v216, profile ids P743–P748/P749/P750
→ P783–P788 train / P789/P790 holdout, part name
rs_virtualtemplate → rs_vlan, the three aggregation leaves
(lacp/port-priority, pagp/port-priority, pagp/timer — absent under
Vlan) are replaced by the three glbp range leaves of §1 with
question values re-ranged to their base ranges (priority 1..255,
range 0..1023, preempt delay minimum 0..3600), all other profile
definitions carried from v207 unchanged (their leaves' Vlan ranges
are identical), finalize base-file set extended through v216, coverage dir v207cov → v217cov, tranche 204 → 214, and the finalize blocker text
updated for the v216 Vlan supply (94 GO / 56 NO-GO of the v216
probe)).
The adapted generator is diffed against gen_corpus_v207.py
(normalizing the renamed tokens) before any generation; the
only differences are the intended version/scope/profile changes
above.
Verifiers: `verify_v217_common.py`, `verify_v217_holdout.py`,
`verify_v217_rs.py` (adapted from the v207 verifiers, same token
changes; part name updated).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for the modules/classes
  documented in v61/v65/v72/v76/v78/v80/v84/v86/v88/v90/v92/v93/v104
  and the 56 NO-GO Vlan classes of the v216 plan §1 (excluded in
  v216 via NO_GO). Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v217

With v217 the Vlan interface-native subtrees have full IV/SR/TE/RS
depth over the v216 probe map (94 GO classes; the one lisp
nbr-proxy-reply/requests class keeps no v216 depth after its
yangson drops, disclosed in BUILD_V216_LOG). What remains: the
deferred Vlan protocol subtrees (ospfv3 first — 191 GO
classes), the other non-reserved interface list types,
cross-family compositions tranche 2+, or the held B1 library
extension. This tranche launches NO training; v217 records land
in later snapshots.
