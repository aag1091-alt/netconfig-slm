# Corpus v199 plan — DEPTH tranche 196 (RS, ospfv3-under-Tunnel profiles)

Status: written 2026-12-10 BEFORE any v199 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v198 supplied IV/SR/TE depth over
the 103 ospfv3-under-Tunnel GO classes of the v196 probe and
explicitly deferred RS to this tranche (the v196→v197 pattern, as
v188→v189). This tranche supplies that RS: hand-authored deployment
profiles embedded in the prompt, each rule a simple declarative
predicate over one v198-ground range leaf, 15 questions per rule,
verdicts computed by the predicate in the generator and re-evaluated
independently by fresh checker code that parses the rule text and
the tested value back out of the prompt. RS records carry
`validation: {tool: none}` — no yangson arbitration applies to
profile rules (v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v48/
v50/v54/v56/v58/v60/v62/v64/v66/v68/v70/v73/v75/v77/v79/v81/v83/
v85/v87/v89/v91/v94/v96/v99/v101/v103/v105/v107/v109/v111/v113/
v115/v117/v119/v121/v123/v125/v127/v129/v131/v133/v135/v137/v139/
v141/v143/v145/v147/v149/v151/v153/v155/v157/v159/v161/v163/v165/
v167/v169/v171/v173/v175/v177/v179/v181/v183/v185/v187/v189/v191/
v193/v195/v197 precedent); the base schema facts (ranges) come from
pyang only, via `gen_corpus_v4.wide_facts` / the v198 generator's
`classes()` table, and every rule's source path is a real
constrained fact in that supply (re-verified 2026-12-10, §1 — the
v198 derivation re-run this run: exactly 103 classes, 99 range /
4 enumeration; all 24 chosen paths present in the v198 classes()
table AND in the v198 train/dev/holdout records, ranges identical
to the v189 §1 values after list-type normalization, every class
must/when-free by the v198 class filter; derive_v199.py +
derive_out.txt in hidden_files/v199probe/).
Supply note: the v198 GO set carries **99 range classes** (the
other 4 GO classes are enumerations, which are NOT RS targets —
numeric predicates only, the v38/v40/v75/v81/v85/v87/v89/v94/v96/
v99/v101/v103/v113/v163/v181/v189 convention), so the standard
6-profile × 4-rule train shape is filled with **24 leaf-disjoint
train rules** (24 distinct leaves, no leaf reused anywhere in
train). Holdout profiles re-predicate train leaves with different
predicates, thresholds and question values (the v23 precedent), so
holdout prompts are disjoint from train prompts by construction as
well as by the zero-overlap gate. No Codex gate.
Corpus v1–v198 files are FROZEN. All v199 work lands as new files:
`gen_corpus_v199.py`, `corpus/parts_v199/`,
`corpus/train_v199_additions.jsonl`,
`corpus/dev_v199_additions.jsonl`, `corpus/holdout_v199.jsonl`,
`corpus/BUILD_V199_LOG.md`, `corpus/manifest_v199_addendum.json`,
`verify_v199_rs.py`, `verify_v199_holdout.py`,
`verify_v199_common.py`. This tranche launches NO training, spends
$0, and publishes nothing to Hugging Face — its records land in
later snapshots.

Baseline (verified 2026-12-10 by line count / manifest accounting):
corpus total **170,198 train**, dev 9,672, holdouts total 30,225.
Coverage after v198 (strict, v3_coverage.py): **75,168 raw /
39,775 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw =
50%; 75,168 = 97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v198,
so coverage is expected to stay flat — the gain is RS depth,
reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-10)

All 24 train rule leaves were re-checked against the v198
classes() derivation this run (exactly 103 classes, 99 range /
4 enumeration — matching the v196 probe and the v106/v156/v166/
v180/v188 ospfv3 sets; every path present in the derivation and
in the v198 records, type/range identical to the v189 values
after list-type normalization, `must=[]` / `when=[]` on every
leaf by the v198 class filter). The 24 leaves are the v189
ospfv3-under-Port-channel set with Port-channel → Tunnel:

Cost-config (4 range classes used):

- `/native/interface/Tunnel/ospfv3/cost-config/dynamic/default` — 0..65535
- `/native/interface/Tunnel/ospfv3/cost-config/dynamic/hysteresis/percent` — 1..100
- `/native/interface/Tunnel/ospfv3/cost-config/value` — 1..65535
- `/native/interface/Tunnel/ospfv3/cost/value` — 1..65535

Timers / priority (4 range classes used):

- `/native/interface/Tunnel/ospfv3/dead-interval` — 1..65535
- `/native/interface/Tunnel/ospfv3/hello-interval` — 1..65535
- `/native/interface/Tunnel/ospfv3/priority` — 0..255
- `/native/interface/Tunnel/ospfv3/retransmit-interval` — 1..65535

Process cost (4 range classes used):

- `/native/interface/Tunnel/ospfv3/process-id/cost-config/dynamic/hysteresis/threshold` — 0..65535
- `/native/interface/Tunnel/ospfv3/process-id/cost-config/value` — 1..65535
- `/native/interface/Tunnel/ospfv3/process-id/cost/dynamic/weight/latency/value` — 0..100
- `/native/interface/Tunnel/ospfv3/process-id/dead-interval` — 1..65535

IPv4 process (4 range classes used):

- `/native/interface/Tunnel/ospfv3/process-id/ipv4/cost/value` — 1..65535
- `/native/interface/Tunnel/ospfv3/process-id/ipv4/hello-interval` — 1..65535
- `/native/interface/Tunnel/ospfv3/process-id/ipv4/packet-size` — 576..10000
- `/native/interface/Tunnel/ospfv3/process-id/ipv4/priority` — 0..255

IPv6 process (4 range classes used):

- `/native/interface/Tunnel/ospfv3/process-id/ipv6/cost-config/dynamic/default` — 0..65535
- `/native/interface/Tunnel/ospfv3/process-id/ipv6/multi-area/cost` — 1..65535
- `/native/interface/Tunnel/ospfv3/process-id/ipv6/packet-size` — 576..10000
- `/native/interface/Tunnel/ospfv3/process-id/ipv6/transmit-delay` — 1..65535

Process manet / packet (4 range classes used):

- `/native/interface/Tunnel/ospfv3/process-id/manet/peering/link-metrics-config/link-metrics-value` — 0..65535
- `/native/interface/Tunnel/ospfv3/process-id/multi-area/cost` — 1..65535
- `/native/interface/Tunnel/ospfv3/process-id/packet-size` — 576..10000
- `/native/interface/Tunnel/ospfv3/process-id/priority` — 0..255

Profiles: P711–P716 train (6 profiles × 4 rules × 15 questions =
360 records), P717/P718 holdout (2 profiles × 4 rules × 15 = 120
records). Profile ids continue the global sequence (…P709/P710
v197 holdout; v198 authored no RS profiles — verified by a
corpus-wide profile-id scan this run, highest in use = P710).
Every profile targets four DISTINCT leaves (the v23 P32 collision
lesson); no leaf is reused anywhere in train. All question values
lie inside the leaf's base schema range, so every verdict is
decided by the profile predicate alone. The remaining 75 v198
range classes and all enumeration classes keep their v198
IV/SR/TE depth only. Rule predicates, thresholds and question
values are carried from v189 unchanged (the ranges are
identical); only the interface list type in the paths and the
profile ids change, so no prompt can collide with a v189 record
(gated by the dedupe check against every earlier file, as
always).

Train profiles (rule predicates):

- **P711 ospfv3 cost-config standard**: (1) ospfv3 cost-config
  dynamic default cap 32768; (2) ospfv3 cost-config hysteresis
  percent floor 10; (3) ospfv3 cost-config value multiple of
  1000; (4) ospfv3 cost value exactly 100.
- **P712 ospfv3 timers and priority standard**: (1) ospfv3
  dead-interval cap 3600; (2) ospfv3 hello-interval floor 10;
  (3) ospfv3 priority multiple of 10; (4) ospfv3
  retransmit-interval exactly 5.
- **P713 process ospfv3 cost standard**: (1) process ospfv3
  cost-config hysteresis threshold cap 10000; (2) process ospfv3
  cost-config value floor 1000; (3) process ospfv3 latency weight
  multiple of 5; (4) process ospfv3 dead-interval exactly 40.
- **P714 ipv4 ospfv3 process standard**: (1) ipv4 ospfv3 cost
  value cap 10000; (2) ipv4 ospfv3 hello-interval floor 5;
  (3) ipv4 ospfv3 packet-size multiple of 100; (4) ipv4 ospfv3
  priority exactly 1.
- **P715 ipv6 ospfv3 process standard**: (1) ipv6 ospfv3
  cost-config dynamic default cap 32768; (2) ipv6 ospfv3
  multi-area cost floor 500; (3) ipv6 ospfv3 packet-size cap
  9000; (4) ipv6 ospfv3 transmit-delay multiple of 5.
- **P716 process ospfv3 manet and packet standard**: (1) process
  ospfv3 link-metrics value cap 60000; (2) process ospfv3
  multi-area cost floor 100; (3) process ospfv3 packet-size
  multiple of 200; (4) process ospfv3 priority exactly 10.

Holdout profiles (4 rules × 15 = 60 each, 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold — the v23 precedent):

- **P717 holdout standard**: (1) ospfv3 cost-config dynamic
  default floor 1000; (2) ospfv3 hello-interval exactly 30;
  (3) ipv4 ospfv3 packet-size cap 8000; (4) ospfv3 priority
  multiple of 5.
- **P718 holdout relation standard**: (1) ipv4 ospfv3 cost value
  cap 20000; (2) ipv6 ospfv3 packet-size floor 1500; (3) process
  ospfv3 link-metrics value exactly 1000; (4) process ospfv3
  priority cap 100.

Leaf accounting: train rules touch 24 leaf-slots over 24
distinct range leaves; no leaf is reused within or across train
profiles. Holdout rules touch 8 leaf-slots over 8 leaves, each
with a different predicate and threshold from its train rules.
Within-profile leaf-disjointness holds for all eight profiles
(P711–P718, 4 distinct leaves each).

## 2. Reservations (holdout first)

Holdout-v199 is generated BEFORE any train part, from profiles
P717/P718 only (§1); their profile ids never appear in train/dev
(asserted in-generator). Reserved holdout pools from earlier
tranches (the 20,220 reserved-list interface facts, the 2,300
reserved-hash non-interface facts) stay holdout-only and are NOT
used here — holdout-v199 reservations are the fresh P717/P718
profile material.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v199** — RS from P717/P718 only, split
   `held_out_v199`, zero prompt overlap against every v1–v198
   file, gated in-generator.
2. **RS ospfv3-Tunnel** — profiles P711–P716 (part
   `rs_tunnelospf`).
3. **Finalize** — additions assembly, manifest_v199_addendum
   with strict coverage before/after, BUILD_V199_LOG
   completion, git freeze check on v1–v198 files.

Split quota: RS tranches v23–v197 used quota 24 for the
360-record RS part (realized train 335 / dev 25); carried
unchanged.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V199_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

Generator: `gen_corpus_v199.py` (adapted from gen_corpus_v189.py;
disclosed adaptations: scope Port-channel → Tunnel, version
v189 → v199 throughout, probe references v186 → v196, prior-
tranche references v188 → v198, profile ids P671–P676/P677/P678
→ P711–P716 train / P717/P718 holdout, part name
rs_portchannelospf → rs_tunnelospf, finalize base-file set
extended through v198, coverage dir v189cov → v199cov, tranche
186 → 196, and the finalize blocker text updated for the 81
NO-GO Tunnel classes of the v196 probe with v198 added to the
multi-area-id-cost precedent list). The adapted generator is
diffed against gen_corpus_v189.py (normalizing the renamed
tokens) before any generation; the only differences are the
intended version/scope/profile changes above.
Verifiers: `verify_v199_common.py`, `verify_v199_holdout.py`,
`verify_v199_rs.py` (adapted from the v189 verifiers, same token
changes; part name updated).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for the modules/classes
  documented in v61/v65/v72/v76/v78/v80/v84/v86/v88/v90/v92/v93/v104
  and the 81 NO-GO Tunnel classes of the v196 plan §1, and the
  four ospfv3 multi-area-id-cost classes' leaf-omitted SR/TE
  states (v95/v106/v116/v126/v136/v146/v156/v166/v180/v188/v198).
  Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v199

With v199 the ospfv3-under-Tunnel subtree has full IV/SR/TE/RS
depth over the v196 probe map (RS over 24 of the 99 range
classes, mirroring v157/v167/v181/v189's ospfv3 RS tranches).
What remains: the remaining deferred Tunnel protocol subtrees
(isis, then ip, then ipv6 — 87 GO classes), the other
non-reserved interface list types, cross-family compositions
tranche 2+, or the held B1 library extension. Training stays
held until Avinash says run it in chat; v199 records land in
later snapshots.
