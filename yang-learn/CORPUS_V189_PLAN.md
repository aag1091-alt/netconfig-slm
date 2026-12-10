# Corpus v189 plan — DEPTH tranche 186 (RS, ospfv3-under-Port-channel profiles)

Status: written 2026-12-09 BEFORE any v189 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v188 supplied IV/SR/TE depth over
the 103 ospfv3-under-Port-channel GO classes of the v186 probe and
explicitly deferred RS to this tranche (the v186→v187 pattern, as
v180→v181). This tranche supplies that RS: hand-authored deployment
profiles embedded in the prompt, each rule a simple declarative
predicate over one v188-ground range leaf, 15 questions per rule,
verdicts computed by the predicate in the generator and re-evaluated
independently by fresh checker code that parses the rule text and
the tested value back out of the prompt. RS records carry
`validation: {tool: none}` — no yangson arbitration applies to
profile rules (v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v48/
v50/v54/v56/v58/v60/v62/v64/v66/v68/v70/v73/v75/v77/v79/v81/v83/
v85/v87/v89/v91/v94/v96/v99/v101/v103/v105/v107/v109/v111/v113/
v115/v117/v119/v121/v123/v125/v127/v129/v131/v133/v135/v137/v139/
v141/v143/v145/v147/v149/v151/v153/v155/v157/v159/v161/v163/v165/
v167/v169/v171/v173/v175/v177/v179/v181/v183/v185/v187 precedent);
the base schema facts (ranges) come from pyang only, via
`gen_corpus_v4.wide_facts` / the v188 generator's `classes()` table,
and every rule's source path is a real constrained fact in that
supply (re-verified 2026-12-09, §1 — the v188 derivation re-run this
run: exactly 103 classes, 99 range / 4 enumeration; all 24 chosen
paths present in the v188 classes() table, ranges identical to the
v181 §1 values after list-type normalization, every class
must/when-free by the v188 class filter; derive_v189.py +
derive_out.txt in hidden_files/v189probe/).
Supply note: the v188 GO set carries **99 range classes** (the
other 4 GO classes are enumerations, which are NOT RS targets —
numeric predicates only, the v38/v40/v75/v81/v85/v87/v89/v94/v96/
v99/v101/v103/v113/v163/v181 convention), so the standard 6-profile
× 4-rule train shape is filled with **24 leaf-disjoint train rules**
(24 distinct leaves, no leaf reused anywhere in train). Holdout
profiles re-predicate train leaves with different predicates,
thresholds and question values (the v23 precedent), so holdout
prompts are disjoint from train prompts by construction as well as
by the zero-overlap gate. No Codex gate.
Corpus v1–v188 files are FROZEN. All v189 work lands as new
files: `gen_corpus_v189.py`, `corpus/parts_v189/`,
`corpus/train_v189_additions.jsonl`,
`corpus/dev_v189_additions.jsonl`, `corpus/holdout_v189.jsonl`,
`corpus/BUILD_V189_LOG.md`, `corpus/manifest_v189_addendum.json`,
`verify_v189_rs.py`, `verify_v189_holdout.py`,
`verify_v189_common.py`. This tranche launches NO training, spends
$0, and publishes nothing to Hugging Face — its records land in
later snapshots.

Baseline (verified 2026-12-09 by line count / manifest
accounting): corpus total **165,783 train**, dev 9,259, holdouts
total 28,889. Coverage after v188 (strict, v3_coverage.py):
**75,161 raw / 39,775 normalized** of 154,052 / 68,248 eligible
(goal 77,026 raw = 50%; 75,161 = 97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v188,
so coverage is expected to stay flat — the gain is RS depth,
reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-09)

All 24 train rule leaves were re-checked against the v188
classes() derivation this run (exactly 103 classes, 99 range /
4 enumeration — matching the v186 probe and the v156/v166/v180
ospfv3 sets; every path present in the derivation, type/range
identical to the v181 values after list-type normalization,
`must=[]` / `when=[]` on every leaf by the v188 class filter).
The 24 leaves are the v181 ospfv3-under-Dialer set with
Dialer → Port-channel:

Cost-config (4 range classes used):

- `/native/interface/Port-channel/ospfv3/cost-config/dynamic/default` — 0..65535
- `/native/interface/Port-channel/ospfv3/cost-config/dynamic/hysteresis/percent` — 1..100
- `/native/interface/Port-channel/ospfv3/cost-config/value` — 1..65535
- `/native/interface/Port-channel/ospfv3/cost/value` — 1..65535

Timers / priority (4 range classes used):

- `/native/interface/Port-channel/ospfv3/dead-interval` — 1..65535
- `/native/interface/Port-channel/ospfv3/hello-interval` — 1..65535
- `/native/interface/Port-channel/ospfv3/priority` — 0..255
- `/native/interface/Port-channel/ospfv3/retransmit-interval` — 1..65535

Process cost (4 range classes used):

- `/native/interface/Port-channel/ospfv3/process-id/cost-config/dynamic/hysteresis/threshold` — 0..65535
- `/native/interface/Port-channel/ospfv3/process-id/cost-config/value` — 1..65535
- `/native/interface/Port-channel/ospfv3/process-id/cost/dynamic/weight/latency/value` — 0..100
- `/native/interface/Port-channel/ospfv3/process-id/dead-interval` — 1..65535

IPv4 process (4 range classes used):

- `/native/interface/Port-channel/ospfv3/process-id/ipv4/cost/value` — 1..65535
- `/native/interface/Port-channel/ospfv3/process-id/ipv4/hello-interval` — 1..65535
- `/native/interface/Port-channel/ospfv3/process-id/ipv4/packet-size` — 576..10000
- `/native/interface/Port-channel/ospfv3/process-id/ipv4/priority` — 0..255

IPv6 process (4 range classes used):

- `/native/interface/Port-channel/ospfv3/process-id/ipv6/cost-config/dynamic/default` — 0..65535
- `/native/interface/Port-channel/ospfv3/process-id/ipv6/multi-area/cost` — 1..65535
- `/native/interface/Port-channel/ospfv3/process-id/ipv6/packet-size` — 576..10000
- `/native/interface/Port-channel/ospfv3/process-id/ipv6/transmit-delay` — 1..65535

Process manet / packet (4 range classes used):

- `/native/interface/Port-channel/ospfv3/process-id/manet/peering/link-metrics-config/link-metrics-value` — 0..65535
- `/native/interface/Port-channel/ospfv3/process-id/multi-area/cost` — 1..65535
- `/native/interface/Port-channel/ospfv3/process-id/packet-size` — 576..10000
- `/native/interface/Port-channel/ospfv3/process-id/priority` — 0..255

Profiles: P671–P676 train (6 profiles × 4 rules × 15 questions =
360 records), P677/P678 holdout (2 profiles × 4 rules × 15 = 120
records). Profile ids continue the global sequence (…P669/P670
v187 holdout; v188 authored no RS profiles — verified by a corpus-
wide profile-id scan this run, highest in use = P670). Every
profile targets four DISTINCT leaves (the v23 P32 collision
lesson); no leaf is reused anywhere in train. All question values
lie inside the leaf's base schema range, so every verdict is
decided by the profile predicate alone. The remaining 75 v188
range classes and all enumeration classes keep their v188
IV/SR/TE depth only. Rule predicates, thresholds and question
values are carried from v181 unchanged (the ranges are
identical); only the interface list type in the paths and the
profile ids change, so no prompt can collide with a v181 record
(gated by the dedupe check against every earlier file, as
always).

Train profiles (rule predicates):

- **P671 ospfv3 cost-config standard**: (1) ospfv3 cost-config
  dynamic default cap 32768; (2) ospfv3 cost-config hysteresis
  percent floor 10; (3) ospfv3 cost-config value multiple of
  1000; (4) ospfv3 cost value exactly 100.
- **P672 ospfv3 timers and priority standard**: (1) ospfv3
  dead-interval cap 3600; (2) ospfv3 hello-interval floor 10;
  (3) ospfv3 priority multiple of 10; (4) ospfv3
  retransmit-interval exactly 5.
- **P673 process ospfv3 cost standard**: (1) process ospfv3
  cost-config hysteresis threshold cap 10000; (2) process ospfv3
  cost-config value floor 1000; (3) process ospfv3 latency weight
  multiple of 5; (4) process ospfv3 dead-interval exactly 40.
- **P674 ipv4 ospfv3 process standard**: (1) ipv4 ospfv3 cost
  value cap 10000; (2) ipv4 ospfv3 hello-interval floor 5;
  (3) ipv4 ospfv3 packet-size multiple of 100; (4) ipv4 ospfv3
  priority exactly 1.
- **P675 ipv6 ospfv3 process standard**: (1) ipv6 ospfv3
  cost-config dynamic default cap 32768; (2) ipv6 ospfv3
  multi-area cost floor 500; (3) ipv6 ospfv3 packet-size cap
  9000; (4) ipv6 ospfv3 transmit-delay multiple of 5.
- **P676 process ospfv3 manet and packet standard**: (1) process
  ospfv3 link-metrics value cap 60000; (2) process ospfv3
  multi-area cost floor 100; (3) process ospfv3 packet-size
  multiple of 200; (4) process ospfv3 priority exactly 10.

Holdout profiles (4 rules × 15 = 60 each, 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold — the v23 precedent):

- **P677 holdout standard**: (1) ospfv3 cost-config dynamic
  default floor 1000; (2) ospfv3 hello-interval exactly 30;
  (3) ipv4 ospfv3 packet-size cap 8000; (4) ospfv3 priority
  multiple of 5.
- **P678 holdout relation standard**: (1) ipv4 ospfv3 cost value
  cap 20000; (2) ipv6 ospfv3 packet-size floor 1500; (3) process
  ospfv3 link-metrics value exactly 1000; (4) process ospfv3
  priority cap 100.

Leaf accounting: train rules touch 24 leaf-slots over 24
distinct range leaves; no leaf is reused within or across train
profiles. Holdout rules touch 8 leaf-slots over 8 leaves, each
with a different predicate and threshold from its train rules.
Within-profile leaf-disjointness holds for all eight profiles
(P671–P678, 4 distinct leaves each).

## 2. Reservations (holdout first)

Holdout-v189 is generated BEFORE any train part, from profiles
P677/P678 only (§1); their profile ids never appear in train/dev
(asserted in-generator). Reserved holdout pools from earlier
tranches (the 20,220 reserved-list interface facts, the 2,300
reserved-hash non-interface facts) stay holdout-only and are NOT
used here — holdout-v189 reservations are the fresh P677/P678
profile material.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v189** — RS from P677/P678 only, split
   `held_out_v189`, zero prompt overlap against every v1–v188
   file, gated in-generator.
2. **RS ospfv3-Port-channel** — profiles P671–P676 (part
   `rs_portchannelospf`).
3. **Finalize** — additions assembly, manifest_v189_addendum
   with strict coverage before/after, BUILD_V189_LOG
   completion, git freeze check on v1–v188 files.

Split quota: RS tranches v23–v187 used quota 24 for the
360-record RS part (realized train 335 / dev 25); carried
unchanged.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V189_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for the modules/classes
  documented in v61/v65/v72/v76/v78/v80/v84/v86/v88/v90/v92/v93/v104/
  v174/v176/v178/v186 and the 67 NO-GO Port-channel classes of
  the v186 plan §1 (the four ospfv3 ones excluded at plan time in
  v188), and the four ospfv3 multi-area-id-cost classes'
  leaf-omitted SR/TE states (v95/v106/v116/v126/v136/v146/v156/
  v166/v180/v188). Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v189

With v189 the ospfv3-under-Port-channel subtree has full
IV/SR/TE/RS depth over the v186 probe map (RS over 24 of the 99
range classes, mirroring v157/v167/v181's ospfv3 RS tranches).
What remains: the remaining deferred Port-channel protocol
subtrees (isis, then ip, then ipv6 — 88 GO classes), the other
non-reserved interface list types, cross-family compositions
tranche 2+, or the held B1 library extension. Training stays
held until Avinash says run it in chat; v189 records land in
later snapshots.
