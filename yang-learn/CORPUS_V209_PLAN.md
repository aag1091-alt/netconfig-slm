# Corpus v209 plan — DEPTH tranche 206 (RS, ospfv3-under-Virtual-Template profiles)

Status: written 2026-12-10 BEFORE any v209 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v208 supplied IV/SR/TE depth over
the 103 ospfv3-under-Virtual-Template GO classes of the v206 probe
and explicitly deferred RS to this tranche (the v196→v197 /
v198→v199 pattern). This tranche supplies that RS: hand-authored
deployment profiles embedded in the prompt, each rule a simple
declarative predicate over one v208-ground range leaf, 15 questions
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
v201/v203/v205/v207 precedent); the
base schema facts (ranges) come from pyang only, via
`gen_corpus_v4.wide_facts` / the v208 generator's `classes()` table,
and every rule's source path is a real constrained fact in that
supply (re-verified 2026-12-10, §1 — the v208 derivation re-run this
run: exactly 103 classes, 99 range / 4 enumeration, 0 PRE_EXCLUDED;
all 24 chosen paths present in the v208 classes() table AND in the
v208 train/dev/holdout records, ranges identical to the v199 §1
values after list-type normalization, every class must/when-free by
the v208 class filter; derive_v209.py + derive_out.txt in
hidden_files/v209probe/).
Supply note: the v208 GO set carries **99 range classes** (the
other 4 GO classes are enumerations), so the standard 6-profile ×
4-rule train shape is filled with **24 leaf-disjoint train rules**
over **24 of the 99 range leaves** (the v199 pattern: RS over a
subset, the rest keep their IV/SR/TE depth only). Holdout profiles
re-predicate train leaves with different predicates, thresholds and
question values (the v23 precedent), so holdout prompts are disjoint
from train prompts by construction as well as by the zero-overlap
gate. No Codex gate.
Corpus v1–v208 files are FROZEN. All v209 work lands as new files:
`gen_corpus_v209.py`, `corpus/parts_v209/`,
`corpus/train_v209_additions.jsonl`,
`corpus/dev_v209_additions.jsonl`, `corpus/holdout_v209.jsonl`,
`corpus/BUILD_V209_LOG.md`, `corpus/manifest_v209_addendum.json`,
`verify_v209_rs.py`, `verify_v209_holdout.py`,
`verify_v209_common.py`. This tranche launches NO
training, spends $0, and publishes nothing to Hugging Face — its
records land in later snapshots.

Baseline (verified 2026-12-10 by line count / manifest accounting):
corpus total **174,900 train**, dev 10,070, holdouts
total 31,641. Coverage after v208 (strict, v3_coverage.py):
**75,175 raw / 39,775 normalized** of 154,052 / 68,248 eligible
(goal 77,026 raw = 50%; 75,175 = 97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v208,
so coverage is expected to stay flat — the gain is RS depth,
reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-10)

All 24 RS-targeted range classes of the v208 `classes()` table
(the v208 plan §1 derivation: exactly 103 classes, 99
range / 4 enumeration — matching the v206 probe counts;
every path present in transparent form, type/range identical to
the v199 §1 values after list-type normalization, `must=[]` /
`when=[]` on every leaf by the v208 class filter). The 24 leaves
are the v199 ospfv3-under-Tunnel set with Tunnel →
Virtual-Template:

Cost-config (4 range classes used):

- `/native/interface/Virtual-Template/ospfv3/cost-config/dynamic/default` — 0..65535
- `/native/interface/Virtual-Template/ospfv3/cost-config/dynamic/hysteresis/percent` — 1..100
- `/native/interface/Virtual-Template/ospfv3/cost-config/value` — 1..65535
- `/native/interface/Virtual-Template/ospfv3/cost/value` — 1..65535

Timers / priority (4 range classes used):

- `/native/interface/Virtual-Template/ospfv3/dead-interval` — 1..65535
- `/native/interface/Virtual-Template/ospfv3/hello-interval` — 1..65535
- `/native/interface/Virtual-Template/ospfv3/priority` — 0..255
- `/native/interface/Virtual-Template/ospfv3/retransmit-interval` — 1..65535

Process cost (4 range classes used):

- `/native/interface/Virtual-Template/ospfv3/process-id/cost-config/dynamic/hysteresis/threshold` — 0..65535
- `/native/interface/Virtual-Template/ospfv3/process-id/cost-config/value` — 1..65535
- `/native/interface/Virtual-Template/ospfv3/process-id/cost/dynamic/weight/latency/value` — 0..100
- `/native/interface/Virtual-Template/ospfv3/process-id/dead-interval` — 1..65535

IPv4 process (4 range classes used):

- `/native/interface/Virtual-Template/ospfv3/process-id/ipv4/cost/value` — 1..65535
- `/native/interface/Virtual-Template/ospfv3/process-id/ipv4/hello-interval` — 1..65535
- `/native/interface/Virtual-Template/ospfv3/process-id/ipv4/packet-size` — 576..10000
- `/native/interface/Virtual-Template/ospfv3/process-id/ipv4/priority` — 0..255

IPv6 process (4 range classes used):

- `/native/interface/Virtual-Template/ospfv3/process-id/ipv6/cost-config/dynamic/default` — 0..65535
- `/native/interface/Virtual-Template/ospfv3/process-id/ipv6/multi-area/cost` — 1..65535
- `/native/interface/Virtual-Template/ospfv3/process-id/ipv6/packet-size` — 576..10000
- `/native/interface/Virtual-Template/ospfv3/process-id/ipv6/transmit-delay` — 1..65535

Process manet / packet (4 range classes used):

- `/native/interface/Virtual-Template/ospfv3/process-id/manet/peering/link-metrics-config/link-metrics-value` — 0..65535
- `/native/interface/Virtual-Template/ospfv3/process-id/multi-area/cost` — 1..65535
- `/native/interface/Virtual-Template/ospfv3/process-id/packet-size` — 576..10000
- `/native/interface/Virtual-Template/ospfv3/process-id/priority` — 0..255

Profiles: P751–P756 train (6 profiles × 4 rules × 15 questions =
360 records), P757/P758 holdout (2 profiles × 4 rules × 15 = 120
records). Profile ids continue the global sequence (…P749/P750
v207 holdout; v208 authored no RS profiles — verified by a corpus-
wide profile-id scan this run, highest in use = P750). Every profile
targets four DISTINCT leaves (the v23 P32 collision lesson); no leaf
is reused anywhere in train. All question values lie inside the
leaf's base schema range, so every verdict is decided by the profile
predicate alone. Rule predicates, thresholds and question values are
carried from v199 unchanged (the ranges are identical); only the
interface list type in the paths and the profile ids change, so no
prompt can collide with a v199 record (gated by the dedupe check
against every earlier file, as always).

Profile definitions:

- **P751 ospfv3 cost-config standard**: (1) ospfv3 cost-config
  dynamic default cap 32768; (2) ospfv3 cost-config hysteresis
  percent floor 10; (3) ospfv3 cost-config value multiple of
  1000; (4) ospfv3 cost value exactly 100.
- **P752 ospfv3 timers and priority standard**: (1) ospfv3
  dead-interval cap 3600; (2) ospfv3 hello-interval floor 10;
  (3) ospfv3 priority multiple of 10; (4) ospfv3
  retransmit-interval exactly 5.
- **P753 process ospfv3 cost standard**: (1) process ospfv3
  cost-config hysteresis threshold cap 10000; (2) process ospfv3
  cost-config value floor 1000; (3) process ospfv3 latency weight
  multiple of 5; (4) process ospfv3 dead-interval exactly 40.
- **P754 ipv4 ospfv3 process standard**: (1) ipv4 ospfv3 cost
  value cap 10000; (2) ipv4 ospfv3 hello-interval floor 5;
  (3) ipv4 ospfv3 packet-size multiple of 100; (4) ipv4 ospfv3
  priority exactly 1.
- **P755 ipv6 ospfv3 process standard**: (1) ipv6 ospfv3
  cost-config dynamic default cap 32768; (2) ipv6 ospfv3
  multi-area cost floor 500; (3) ipv6 ospfv3 packet-size cap
  9000; (4) ipv6 ospfv3 transmit-delay multiple of 5.
- **P756 process ospfv3 manet and packet standard**: (1) process
  ospfv3 link-metrics value cap 60000; (2) process ospfv3
  multi-area cost floor 100; (3) process ospfv3 packet-size
  multiple of 200; (4) process ospfv3 priority exactly 10.

Holdout profiles (4 rules × 15 = 60 each, 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold — the v23 precedent):

- **P757 holdout standard**: (1) ospfv3 cost-config dynamic
  default floor 1000; (2) ospfv3 hello-interval exactly 30;
  (3) ipv4 ospfv3 packet-size cap 8000; (4) ospfv3 priority
  multiple of 5.
- **P758 holdout relation standard**: (1) ipv4 ospfv3 cost value
  cap 20000; (2) ipv6 ospfv3 packet-size floor 1500; (3) process
  ospfv3 link-metrics value exactly 1000; (4) process ospfv3
  priority cap 100.

## 2. Reservations (holdout first)

Holdout-v209 is generated BEFORE any train part, from profiles
P757/P758 only (plan §1); their profile ids never appear in
train/dev (asserted in-generator). Reserved holdout pools from
earlier tranches (the 20,220 reserved-list interface facts, the
2,300 reserved-hash non-interface facts) stay holdout-only and are
NOT used here — holdout-v209 reservations are the fresh P757/P758
profile material.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v209** — RS from P757/P758 only, split `held_out_v209`,
   zero prompt overlap against every v1–v208 file, gated
   in-generator.
2. **RS Virtual-Template/ospfv3** — profiles P751–P756 (part
   `rs_virtualtemplateospf`).
3. **Finalize** — additions assembly, manifest_v209_addendum with
   strict coverage before/after, BUILD_V209_LOG completion, git
   freeze check on v1–v208 files.

Split quota: RS tranches v23–v207 used quota 24 for the 360-record
RS part (realized train 335 / dev 25); carried unchanged.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V209_LOG.md entry → commit, direct
to main. No "Co-Authored-By: Muse" trailer. Publishing: push to
origin + coverage Pages refresh is authorized (Avinash, 2026-12-02);
the slm.aag1091.com public-log clone is NOT touched in this tranche.
Hugging Face publishing still waits.

Generator: `gen_corpus_v209.py` (adapted from gen_corpus_v199.py;
disclosed adaptations: scope Tunnel → Virtual-Template, version
v199 → v209 throughout, supply references v198 → v208, profile ids
P711–P716/P717/P718 → P751–P756 train / P757/P758 holdout, part name
rs_tunnelospf → rs_virtualtemplateospf, finalize base-file set
extended through v208, coverage dir v199cov → v209cov, tranche
196 → 206, and the finalize blocker text updated for the 101
NO-GO Virtual-Template classes of the v206 probe with v208 added
to the multi-area-id-cost precedent list). The adapted generator is
diffed against gen_corpus_v199.py (normalizing the renamed tokens)
before any generation; the only differences are the intended
version/scope/profile changes above.
Verifiers: `verify_v209_common.py`, `verify_v209_holdout.py`,
`verify_v209_rs.py` (adapted from the v199 verifiers, same token
changes; part name updated).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for the modules/classes
  documented in v61/v65/v72/v76/v78/v80/v84/v86/v88/v90/v92/v93/
  v104/v174/v176/v178/v186/v196/v206 and the 101 NO-GO
  Virtual-Template classes of the v206 plan §1, and the four ospfv3
  multi-area-id-cost classes' leaf-omitted SR/TE states
  (v95/v106/v116/v126/v136/v146/v156/v166/v180/v188/v198/v208).
  Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v209

With v209 the ospfv3-under-Virtual-Template subtree has full
IV/SR/TE/RS depth over the v206 probe map (RS over 24 of the 99
range classes, mirroring v199's ospfv3-under-Tunnel RS tranche).
What remains: the remaining deferred Virtual-Template protocol
subtrees (isis 42, ip 18, ipv6 3 GO classes), the other
non-reserved interface list types, cross-family compositions
tranche 2+, or the held B1 library extension. This tranche
launches NO training; v209 records land in later snapshots.
