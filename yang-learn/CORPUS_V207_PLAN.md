# Corpus v207 plan — DEPTH tranche 204 (RS, Virtual-Template interface-native profiles)

Status: written 2026-12-10 BEFORE any v207 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v206 supplied IV/SR/TE depth over
the 60 Virtual-Template interface-native GO classes of the v206 probe
and explicitly deferred RS to this tranche (the v196→v197 /
v202→v203 pattern). This tranche supplies that RS: hand-authored
deployment profiles embedded in the prompt, each rule a simple
declarative predicate over one v206-ground range leaf, 15 questions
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
v201/v203/v205 precedent); the
base schema facts (ranges) come from pyang only, via
`gen_corpus_v4.wide_facts` / the v206 generator's `classes()` table,
and every rule's source path is a real constrained fact in that
supply (re-verified 2026-12-10, §1 — the v206 derivation re-run this
run: exactly 60 classes, 39 range / 21 enumeration, 0 PRE_EXCLUDED;
all 24 chosen paths present in the v206 classes() table AND in the
v206 train/dev/holdout records, ranges identical to the v206 §1
values, every class must/when-free by the v206 class filter;
derive_v207.py + derive_out.txt in hidden_files/v207probe/).
Supply note: the v206 GO set carries **39 range classes** (the other
21 GO classes are enumerations), so the standard 6-profile × 4-rule
train shape is filled with **24 leaf-disjoint train rules** over
**24 of the 39 range leaves** (the v40/v187/v203 pattern: RS over a
subset, the rest keep their IV/SR/TE depth only). The 15 leaves not
RS-targeted are the backup MFR leaf, the cos-value3–cos-value8 leaves
(6), the precedence-value4–precedence-value8 leaves (5), and the
three uplink-extension interface leaves. Holdout profiles
re-predicate train leaves with different predicates, thresholds and
question values (the v23 precedent), so holdout prompts are disjoint
from train prompts by construction as well as by the zero-overlap
gate. No Codex gate.
Corpus v1–v206 files are FROZEN. All v207 work lands as new files:
`gen_corpus_v207.py`, `corpus/parts_v207/`,
`corpus/train_v207_additions.jsonl`,
`corpus/dev_v207_additions.jsonl`, `corpus/holdout_v207.jsonl`,
`corpus/BUILD_V207_LOG.md`, `corpus/manifest_v207_addendum.json`,
`verify_v207_rs.py`, `verify_v207_holdout.py`,
`verify_v207_common.py`. This tranche launches NO
training, spends $0, and publishes nothing to Hugging Face — its
records land in later snapshots.

Baseline (verified 2026-12-10 by line count / manifest accounting):
corpus total **173,211 train**, dev 9,992, holdouts
total 31,189. Coverage after v206 (strict, v3_coverage.py):
**75,175 raw / 39,775 normalized** of 154,052 / 68,248 eligible
(goal 77,026 raw = 50%; 75,175 = 97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v206, so
coverage is expected to stay flat — the gain is RS depth, reported
as such.

## 1. Source paths (pyang facts, re-verified 2026-12-10)

All 24 RS-targeted range classes of the v206 `classes()` table
(the v206 plan §1 derivation: exactly 60 classes, 39
range / 21 enumeration — matching the v206 probe counts;
every path present in transparent form, type/range identical to
the v206 §1 values, `must=[]` / `when=[]` on every leaf by the v206
class filter):

Backup / carrier-delay down (P743 train):

- `/native/interface/Virtual-Template/backup/interface/CEM-ACR` — uint8 0..255
- `/native/interface/Virtual-Template/backup/interface/Loopback` — uint32 0..2147483647
- `/native/interface/Virtual-Template/carrier-delay/down/msec` — uint16 0..1000
- `/native/interface/Virtual-Template/carrier-delay/down/seconds` — uint8 0..60

Carrier-delay (P744 train):

- `/native/interface/Virtual-Template/carrier-delay/msec` — uint16 0..1000
- `/native/interface/Virtual-Template/carrier-delay/seconds` — uint8 0..60
- `/native/interface/Virtual-Template/carrier-delay/up/msec` — uint16 0..1000
- `/native/interface/Virtual-Template/carrier-delay/up/seconds` — uint8 0..60

CTS / aggregation (P745 train):

- `/native/interface/Virtual-Template/cts/manual/policy/static/sgt` — uint16 2..65521
- `/native/interface/Virtual-Template/lacp/port-priority` — uint32 0..65535
- `/native/interface/Virtual-Template/pagp/port-priority` — uint8 0..255
- `/native/interface/Virtual-Template/pagp/timer` — uint8 45..90

PLIM CoS (P746 train):

- `/native/interface/Virtual-Template/plim/qos/input/map/cos/cos-list/cos-value1` — uint8 0..7
- `/native/interface/Virtual-Template/plim/qos/input/map/cos/cos-list/cos-value2` — uint8 0..7
- `/native/interface/Virtual-Template/plim/qos/input/map/cos/cos-range/start-range-val` — uint8 0..7
- `/native/interface/Virtual-Template/plim/qos/input/map/cos/cos-range/end-range-val` — uint8 0..7

PLIM precedence / EXP (P747 train):

- `/native/interface/Virtual-Template/plim/qos/input/map/ip/precedence/precedence-value1` — uint8 0..7
- `/native/interface/Virtual-Template/plim/qos/input/map/ip/precedence/precedence-value2` — uint8 0..7
- `/native/interface/Virtual-Template/plim/qos/input/map/ip/precedence/precedence-value3` — uint8 0..7
- `/native/interface/Virtual-Template/plim/qos/input/map/mpls/exp/exp` — uint8 0..7

PLIM policer / queue (P748 train):

- `/native/interface/Virtual-Template/plim/qos/input/policer/bandwidth/bandwidth-value` — uint32 150000..100000000
- `/native/interface/Virtual-Template/plim/qos/input/queue_new/strict-priority/pause/threshold` — uint8 0..99
- `/native/interface/Virtual-Template/plim/qos/input/queue_new/zero/pause/threshold` — uint8 0..99
- `/native/interface/Virtual-Template/plim/qos/input/weight` — uint16 40..10000

Profiles: P743–P748 train (6 profiles × 4 rules × 15 questions =
360 records), P749/P750 holdout (2 profiles × 4 rules × 15 = 120
records). Profile ids continue the global sequence (…P741/P742
v205 holdout; v206 authored no RS profiles — verified by a corpus-
wide profile-id scan this run, highest in use = P742). Every profile
targets four DISTINCT leaves (the v23 P32 collision lesson); no leaf
is reused anywhere in train. All question values lie inside the
leaf's base schema range, so every verdict is decided by the profile
predicate alone.

Profile definitions:

- **P743 backup and carrier-delay down standard**: (1) backup
  interface CEM-ACR cap 200; (2) backup interface Loopback floor
  1000; (3) carrier-delay down msec multiple of 100; (4)
  carrier-delay down seconds exactly 30.
- **P744 carrier-delay standard**: (1) carrier-delay msec cap 800;
  (2) carrier-delay seconds floor 10; (3) carrier-delay up msec
  multiple of 250; (4) carrier-delay up seconds exactly 20.
- **P745 cts and aggregation standard**: (1) cts static sgt cap
  60000; (2) lacp port-priority floor 100; (3) pagp port-priority
  multiple of 16; (4) pagp timer exactly 60.
- **P746 plim cos standard**: (1) plim cos-value1 cap 5; (2) plim
  cos-value2 floor 2; (3) plim cos-range start-range-val multiple
  of 2; (4) plim cos-range end-range-val exactly 7.
- **P747 plim precedence and exp standard**: (1) plim
  precedence-value1 cap 6; (2) plim precedence-value2 floor 1;
  (3) plim precedence-value3 multiple of 3; (4) plim mpls exp
  exactly 4.
- **P748 plim policer and queue standard**: (1) plim policer
  bandwidth-value cap 50000000; (2) plim strict-priority pause
  threshold floor 10; (3) plim zero pause threshold multiple of 5;
  (4) plim weight exactly 100.

Holdout profiles (4 rules × 15 = 60 each, 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold — the v23 precedent):

- **P749 holdout standard**: (1) backup interface CEM-ACR floor 50;
  (2) carrier-delay msec multiple of 200; (3) cts static sgt floor
  1000; (4) plim policer bandwidth-value floor 1000000.
- **P750 holdout relation standard**: (1) pagp timer cap 75;
  (2) plim weight multiple of 25; (3) carrier-delay seconds exactly
  45; (4) pagp port-priority floor 32.

## 2. Reservations (holdout first)

Holdout-v207 is generated BEFORE any train part, from profiles
P749/P750 only (plan §1); their profile ids never appear in
train/dev (asserted in-generator). Reserved holdout pools from
earlier tranches (the 20,220 reserved-list interface facts, the
2,300 reserved-hash non-interface facts) stay holdout-only and are
NOT used here — holdout-v207 reservations are the fresh P749/P750
profile material.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v207** — RS from P749/P750 only, split `held_out_v207`,
   zero prompt overlap against every v1–v206 file, gated
   in-generator.
2. **RS Virtual-Template** — profiles P743–P748 (part
   `rs_virtualtemplate`).
3. **Finalize** — additions assembly, manifest_v207_addendum with
   strict coverage before/after, BUILD_V207_LOG completion, git
   freeze check on v1–v206 files.

Split quota: RS tranches v23–v205 used quota 24 for the 360-record
RS part (realized train 335 / dev 25); carried unchanged.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V207_LOG.md entry → commit, direct
to main. No "Co-Authored-By: Muse" trailer. Publishing: push to
origin + coverage Pages refresh is authorized (Avinash, 2026-12-02);
the slm.aag1091.com public-log clone is NOT touched in this tranche.
Hugging Face publishing still waits.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for the modules/classes
  documented in v61/v65/v72/v76/v78/v80/v84/v86/v88/v90/v92/v93/
  v104/v174/v176/v178/v186/v196 and the 101 NO-GO
  Virtual-Template classes of the v206 plan §1.
  Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v207

With v207 the Virtual-Template interface-native subtrees have full
IV/SR/TE/RS depth over the v206 probe map (RS over 24 of 39 range
leaves; the other 15 range leaves and the 21 enumeration classes
keep their v206 IV/SR/TE depth only). What remains: the deferred
Virtual-Template protocol subtrees (ospfv3 first — 166 GO classes),
the other non-reserved interface list types,
cross-family compositions tranche 2+, or the held B1 library
extension. This tranche launches NO training; v207 records land in
later snapshots.
