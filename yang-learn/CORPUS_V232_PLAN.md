# Corpus v232 plan — DEPTH tranche 229 (RS, ip-under-Loopback profiles)

Status: written 2026-12-11 BEFORE any v232 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v231 supplied IV/SR/TE depth over
the 35 ip-under-Loopback GO classes of the v226 probe
and explicitly deferred RS to this tranche (the v228→v229 pattern).
This tranche supplies that RS: hand-authored deployment profiles embedded in the prompt, each rule a simple
declarative predicate over one v231-ground range leaf, 15 questions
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
v201/v203/v205/v207/v209/v211/v213/v215/v217/v219/v221/v223/v225/v227/v229 precedent); the
base schema facts (ranges) come from pyang only, via
`gen_corpus_v4.wide_facts` / the v231 generator's `classes()` table,
and every rule's source path is a real constrained fact in that
supply (re-verified 2026-12-11, §1 — the v231 derivation re-run this
run: exactly 35 classes, 35 range / 0 enumeration, 0 PRE_EXCLUDED;
all 24 chosen paths present in the v231 classes() table AND in the
v231 train/dev/holdout records, ranges identical to the v223 §1
values after list-type normalization, every class must/when-free by
the v231 class filter; derive_v232.py + derive_out.txt in
hidden_files/v232probe/).
Supply note: the v231 GO set carries **35 range classes** (no
enumerations), so the standard 6-profile × 4-rule train shape is
filled with **24 leaf-disjoint train rules** over **24 of the 35
range leaves** (the v40/v187/v203/v223 pattern: RS over a subset, the rest keep
their IV/SR/TE depth only). The 11 leaves not RS-targeted are the
igmp helper-address udl leaves (3), the igmp mroute-proxy leaves (3),
the router-ospf authentication-key auth-type, the message-digest-key
id, the message-digest-key md5 auth-type, the resync-timeout, and the
ttl-security hops leaf. Holdout profiles re-predicate train leaves
with different predicates, thresholds and question values (the v23
precedent), so holdout prompts are disjoint from train prompts by
construction as well as by the zero-overlap gate. No Codex gate.
Corpus v1–v231 files are FROZEN. All v232 work lands as new files:
`gen_corpus_v232.py`, `corpus/parts_v232/`,
`corpus/train_v232_additions.jsonl`,
`corpus/dev_v232_additions.jsonl`, `corpus/holdout_v232.jsonl`,
`corpus/BUILD_V232_LOG.md`, `corpus/manifest_v232_addendum.json`,
`verify_v232_rs.py`, `verify_v232_holdout.py`,
`verify_v232_common.py`. This tranche launches NO
training, spends $0, and publishes nothing to Hugging Face — its
records land in later snapshots.

Baseline (verified 2026-12-11 by line count / manifest accounting):
corpus total **184,656 train**, dev 10,986, holdouts
total 34,607. Coverage after v231 (strict, v3_coverage.py):
**75,182 raw / 39,775 normalized** of 154,052 / 68,248 eligible
(goal 77,026 raw = 50%; 75,182 = 97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v231,
so coverage is expected to stay flat — the gain is RS depth,
reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-11)

All 24 RS-targeted range classes of the v231 `classes()` table
(the v231 plan §1 derivation: exactly 35 classes, 35
range / 0 enumeration — matching the v226 probe counts;
every path present in transparent form, type/range identical to
the v223 §1 values after list-type normalization,
`must=[]` / `when=[]` on every leaf by the v231 class filter):

IGMP query (P839 train):

- `/native/interface/Loopback/ip/igmp/last-member-query-count` — 1..7
- `/native/interface/Loopback/ip/igmp/last-member-query-interval` — 100..25500
- `/native/interface/Loopback/ip/igmp/query-interval` — 1..18000
- `/native/interface/Loopback/ip/igmp/query-max-response-time` — 1..25

IGMP limit / timeout (P840 train):

- `/native/interface/Loopback/ip/igmp/limit-container/limit` — 1..64000
- `/native/interface/Loopback/ip/igmp/proxy-report-interval` — 1..18000
- `/native/interface/Loopback/ip/igmp/querier-timeout` — 60..300
- `/native/interface/Loopback/ip/igmp/robustness-variable` — 1..7

IGMP TCN / version (P841 train):

- `/native/interface/Loopback/ip/igmp/tcn/query/count` — 1..10
- `/native/interface/Loopback/ip/igmp/tcn/query/interval` — 1..255
- `/native/interface/Loopback/ip/igmp/v3-query-max-response-time` — 1..3175
- `/native/interface/Loopback/ip/igmp/version` — 1..3

OSPF timers (P842 train):

- `/native/interface/Loopback/ip/router-ospf/ospf/cost` — 1..65535
- `/native/interface/Loopback/ip/router-ospf/ospf/dead-interval` — 1..65535
- `/native/interface/Loopback/ip/router-ospf/ospf/hello-interval` — 1..65535
- `/native/interface/Loopback/ip/router-ospf/ospf/priority` — 0..255

OSPF delay / packet (P843 train):

- `/native/interface/Loopback/ip/router-ospf/ospf/delay/normalize/interval` — 1..16777215
- `/native/interface/Loopback/ip/router-ospf/ospf/delay/normalize/offset` — 0..16777215
- `/native/interface/Loopback/ip/router-ospf/ospf/packet-size` — 576..10000
- `/native/interface/Loopback/ip/router-ospf/ospf/retransmit-interval` — 1..65535

OSPF multi-area (P844 train):

- `/native/interface/Loopback/ip/router-ospf/ospf/multi-area/multi-area-id-cost/cost` — 1..65535
- `/native/interface/Loopback/ip/router-ospf/ospf/multi-area/multi-area-id-delay/delay/normalize/interval` — 1..16777215
- `/native/interface/Loopback/ip/router-ospf/ospf/multi-area/multi-area-id-delay/delay/normalize/offset` — 0..16777215
- `/native/interface/Loopback/ip/router-ospf/ospf/transmit-delay` — 1..65535

Profiles: P839–P844 train (6 profiles × 4 rules × 15 questions =
360 records), P845/P846 holdout (2 profiles × 4 rules × 15 = 120
records). Profile ids continue the global sequence (…P837/P838
v229 holdout; v230/v231 authored no RS profiles — verified by a corpus-
wide profile-id scan this run, highest in use = P838).
Every profile targets four DISTINCT leaves (the v23 P32 collision
lesson); no leaf is reused anywhere in train. All question values
lie inside the leaf's base schema range, so every verdict is
decided by the profile predicate alone. Rule predicates,
thresholds and question values are carried from v223 unchanged
(the ranges are identical); only the interface list type in the
paths and the profile ids change, so no prompt can collide with a
v223 record (gated by the dedupe check against every earlier
file, as always).

Train profiles (rule predicates):

- **P839 igmp query standard**: (1) igmp last-member-query-count
  cap 5; (2) igmp last-member-query-interval floor 1000; (3) igmp
  query-interval multiple of 100; (4) igmp query-max-response-time
  exactly 10.
- **P840 igmp limit and timeout standard**: (1) igmp limit cap
  32000; (2) igmp proxy-report-interval floor 500; (3) igmp
  querier-timeout multiple of 10; (4) igmp robustness-variable
  exactly 3.
- **P841 igmp tcn and version standard**: (1) igmp tcn query count
  cap 8; (2) igmp tcn query interval floor 10; (3) igmp
  v3-query-max-response-time multiple of 25; (4) igmp version
  exactly 2.
- **P842 ospf timer standard**: (1) ospf cost cap 10000; (2) ospf
  dead-interval floor 20; (3) ospf hello-interval multiple of 5;
  (4) ospf priority exactly 64.
- **P843 ospf delay and packet standard**: (1) ospf
  delay-normalize interval cap 10000000; (2) ospf delay-normalize
  offset floor 1000; (3) ospf packet-size multiple of 16; (4) ospf
  retransmit-interval exactly 5.
- **P844 ospf multi-area standard**: (1) ospf multi-area cost cap
  20000; (2) ospf multi-area delay-normalize interval floor 5000;
  (3) ospf multi-area delay-normalize offset multiple of 1000;
  (4) ospf transmit-delay exactly 1.

Holdout profiles (4 rules × 15 = 60 each, 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold — the v23 precedent):

- **P845 holdout standard**: (1) igmp last-member-query-count
  floor 2; (2) igmp querier-timeout cap 240; (3) ospf cost
  multiple of 1000; (4) igmp version exactly 3.
- **P846 holdout relation standard**: (1) ospf delay-normalize
  interval cap 8000000; (2) ospf packet-size floor 1500; (3) igmp
  robustness-variable exactly 5; (4) ospf transmit-delay cap 10.

Leaf accounting: train rules touch 24 leaf-slots over 24
distinct range leaves; no leaf is reused within or across train
profiles. Holdout rules touch 8 leaf-slots over 8 leaves, each
with a different predicate and threshold from its train rules.
Within-profile leaf-disjointness holds for all eight profiles
(P839–P846, 4 distinct leaves each).

## 2. Reservations (holdout first)

Holdout-v232 is generated BEFORE any train part, from profiles
P845/P846 only (§1); their profile ids never appear in train/dev
(asserted in-generator). Reserved holdout pools from earlier
tranches (the 20,220 reserved-list interface facts, the 2,300
reserved-hash non-interface facts) stay holdout-only and are NOT
used here — holdout-v232 reservations are the fresh P845/P846
profile material.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v232** — RS from P845/P846 only, split
   `held_out_v232`, zero prompt overlap against every v1–v231
   file, gated in-generator.
2. **RS ip-Loopback** — profiles P839–P844 (part
   `rs_loopbackip`).
3. **Finalize** — additions assembly, manifest_v232_addendum
   with strict coverage before/after, BUILD_V232_LOG
   completion, git freeze check on v1–v231 files.

Split quota: RS tranches v23–v229 used quota 24 for the
360-record RS part (realized train 335 / dev 25); carried
unchanged.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V232_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

Generator: `gen_corpus_v232.py` (adapted from gen_corpus_v223.py;
disclosed adaptations: scope Vlan → Loopback, version v223 → v232
throughout, supply references v222 → v231, probe
references v216 → v226, profile ids P807–P812/P813/P814 → P839–P844 train /
P845/P846 holdout, part name rs_vlanip → rs_loopbackip, finalize
base-file set extended through v231, coverage dir v223cov →
v232cov, tranche 220 → 229, RS precedent lists extended through
v229, the finalize validation list's stray v223 (the v203-origin
entry in v223's list) restored to v203, and the finalize blocker
text updated for the v226 Loopback probe (33 NO-GO classes, the
7 ip ones via NO_GO in v231)).
The adapted generator is diffed against gen_corpus_v223.py
(normalizing the renamed tokens) before any generation; the
only differences are the intended version/scope/profile changes
above.
Verifiers: `verify_v232_common.py`, `verify_v232_holdout.py`,
`verify_v232_rs.py` (adapted from the v223 verifiers, same token
changes; part name updated).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for the modules/classes
  documented in v61/v65/v72/v76/v78/v80/v84/v86/v88/v90/v92/v93/v104
  and the 33 NO-GO Loopback classes of the v226 plan §1 (the 7
  ip ones via NO_GO in v231). Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v232

With v232 the ip-under-Loopback subtree has full IV/SR/TE/RS
depth over the v226 probe map (RS over 24 of 35 range
leaves; the other 11 range leaves keep their v231 IV/SR/TE depth
only). What remains: the last deferred Loopback protocol
subtree (ipv6 — 11 GO classes), the other
non-reserved interface list types,
cross-family compositions tranche 2+, or the held B1 library
extension. This tranche launches NO training; v232 records land
in later snapshots.
