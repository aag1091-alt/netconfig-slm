# Corpus v215 plan — DEPTH tranche 212 (RS, ipv6-under-Virtual-Template profiles)

Status: written 2026-12-10 BEFORE any v215 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v214 supplied IV/SR/TE depth over
the 3 ipv6-under-Virtual-Template GO classes of the v206 probe
and explicitly deferred RS to this tranche (the v212→v213 pattern).
This tranche supplies that RS: hand-authored deployment profiles
embedded in the prompt, each rule a simple declarative predicate over
one v214-ground leaf, 15 questions per rule, verdicts computed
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
v207/v209/v211/v213 precedent); the
base schema facts (ranges) come from pyang only, via
`gen_corpus_v4.wide_facts` / the v214 generator's `classes()` table,
and every rule's source path is a real constrained fact in that
supply (re-verified 2026-12-10, §1 — the v214 derivation re-run this
run: exactly 3 classes, 2 range / 1 enumeration; all 3 chosen
paths present in the v214 classes() table AND in the v214 train/dev/
holdout records, ranges identical to the v214 §1 values, every class
must/when-free by the v214 class filter; derive_v215.py +
derive_out.txt in hidden_files/v215probe/).
Supply note: the v214 GO set carries only **3 classes — 2 range
leaves and 1 enumeration leaf** — so the standard 6-profile × 4-rule
train shape cannot be filled with four distinct leaves per profile;
this tranche follows the v83/v103 small-supply pattern, extended and
disclosed here rather than padded: every profile carries four rules
over the **3 distinct leaves** — one single-leaf rule per leaf (the
two range leaves plus the enumeration leaf, the v23 P33/P35 enum-rule
precedent: RS predicates over an enumeration are stated as
"must be one of …" / "must not be …", the forms the independent
verifier re-evaluates) plus one pair rule over the two range leaves
(the v205 P740 / v23 P35 relation-rule precedent). No profile reuses
a leaf in two SINGLE-leaf rules (the v23 guard, held in full); the
pair rule's phrasing ("configured with X and Y") cannot collide with
any single-leaf question, so the v23 P32 identical-prompt collision
cannot recur. Leaves are reused ACROSS profiles, each reuse with a
DIFFERENT predicate (and different thresholds / question values)
from every other rule touching the same leaf; the pair rule's
direction is interval-below-lifetime in every train profile and
lifetime-below-interval in both holdout profiles. Holdout profiles
re-predicate train leaves with different predicates, thresholds and
question values (the v23 precedent; for the enumeration leaf the
holdout predicates are the singleton "must be one of High" /
"must be one of Low" forms, distinct from every train enum
predicate), so holdout prompts are disjoint
from train prompts by construction as well as by the zero-overlap
gate. No Codex gate.
Corpus v1–v214 files are FROZEN. All v215 work lands as new files:
`gen_corpus_v215.py`, `corpus/parts_v215/`,
`corpus/train_v215_additions.jsonl`,
`corpus/dev_v215_additions.jsonl`, `corpus/holdout_v215.jsonl`,
`corpus/BUILD_V215_LOG.md`, `corpus/manifest_v215_addendum.json`,
`verify_v215_rs.py`, `verify_v215_holdout.py`,
`verify_v215_common.py`. This tranche launches NO training, spends
$0, and publishes nothing to Hugging Face — its records land in
later snapshots.

Baseline (verified 2026-12-10 by line count / manifest accounting):
corpus total **176,535 train**, dev 10,297, holdouts total 32,205.
Coverage after v214 (strict, v3_coverage.py): **75,175 raw /
39,775 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw =
50%; 75,175 = 97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v214,
so coverage is expected to stay flat — the gain is RS depth,
reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-10)

All 3 classes of the v214 `classes()` table
(the v214 plan §1 derivation: exactly 3 classes, 2
range / 1 enumeration — matching the v206 probe counts;
every path present in transparent form, type/range identical to
the v214 §1 values, `must=[]` / `when=[]` on every leaf by the v214
class filter, all 3 SR/TE-eligible in v214):

- `/native/interface/Virtual-Template/ipv6/nd/ra/interval/interval_sec` — uint16 4..65535 (range)
- `/native/interface/Virtual-Template/ipv6/nd/ra/specific-route/lifetime` — uint32 0..4294967295 (range)
- `/native/interface/Virtual-Template/ipv6/nd/ra/specific-route/preference` — enumeration {High, Medium, Low}

There are no other ipv6-under-Virtual-Template GO classes; the 8
ipv6 NO-GO classes of the v206 probe stay excluded.

Profiles: P775–P780 train (6 profiles × 4 rules × 15 questions =
360 records), P781/P782 holdout (2 profiles × 4 rules × 15 = 120
records). Profile ids continue the global sequence (…P773/P774
v213 holdout; v214 authored no RS profiles — verified by a
corpus-wide profile-id scan this run, highest in use = P774).
Every profile targets the 3 distinct leaves (plan header supply
note); leaves are reused across profiles only, each time with a
different predicate. All question values lie inside the
leaf's base schema range, so every verdict is decided by the profile
predicate alone.

Train profiles (rule predicates; rule order as listed):

- **P775 ipv6 nd ra basic standard**: (1) ipv6 nd ra interval
  cap 3600; (2) ipv6 nd ra specific-route lifetime floor 1000;
  (3) ipv6 nd ra specific-route preference one of High, Medium;
  (4) pair — ipv6 nd ra interval below ipv6 nd ra
  specific-route lifetime.
- **P776 ipv6 nd ra second standard**: (1) ipv6 nd ra interval
  floor 60; (2) ipv6 nd ra specific-route lifetime cap 86400;
  (3) ipv6 nd ra specific-route preference must not be Low;
  (4) pair — interval below lifetime.
- **P777 ipv6 nd ra interval standard**: (1) ipv6 nd ra interval
  multiple of 100; (2) ipv6 nd ra specific-route lifetime
  multiple of 1000; (3) ipv6 nd ra specific-route preference
  one of Medium, Low; (4) pair — interval below lifetime.
- **P778 ipv6 nd ra lifetime standard**: (1) ipv6 nd ra interval
  exactly 600; (2) ipv6 nd ra specific-route lifetime exactly
  86400; (3) ipv6 nd ra specific-route preference must not be
  High; (4) pair — interval below lifetime.
- **P779 ipv6 nd ra preference standard**: (1) ipv6 nd ra
  interval cap 10000; (2) ipv6 nd ra specific-route lifetime
  floor 10000; (3) ipv6 nd ra specific-route preference one of
  High, Low; (4) pair — interval below lifetime.
- **P780 ipv6 nd ra relation standard**: (1) pair — interval
  below lifetime; (2) ipv6 nd ra interval floor 1000; (3) ipv6
  nd ra specific-route lifetime cap 100000; (4) ipv6 nd ra
  specific-route preference must not be Medium.

Holdout profiles (4 rules × 15 = 60 each, 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold from every train rule — the v23 precedent;
the pair rule's direction is reversed vs train):

- **P781 holdout standard**: (1) ipv6 nd ra interval multiple
  of 15; (2) ipv6 nd ra specific-route lifetime multiple of
  100; (3) ipv6 nd ra specific-route preference one of High;
  (4) pair — ipv6 nd ra specific-route lifetime below ipv6 nd
  ra interval.
- **P782 holdout second standard**: (1) ipv6 nd ra interval
  floor 500; (2) ipv6 nd ra specific-route lifetime cap 5000;
  (3) ipv6 nd ra specific-route preference one of Low;
  (4) pair — lifetime below interval.

Leaf accounting: train rules touch 30 leaf-slots over the 3
distinct leaves (each profile: interval ×2 slots counting the
pair, lifetime ×2, preference ×1); every single-leaf predicate
is distinct across all train profiles. Holdout rules touch 10
further leaf-slots over the same 3 leaves, each with a different
predicate and threshold from its train rules (pair direction
reversed). Within-profile single-leaf disjointness holds for
all eight profiles (P775–P782).

## 2. Reservations (holdout first)

Holdout-v215 is generated BEFORE any train part, from profiles
P781/P782 only (§1); their profile ids never appear in train/dev
(asserted in-generator). Reserved holdout pools from earlier
tranches (the 20,220 reserved-list interface facts, the 2,300
reserved-hash non-interface facts) stay holdout-only and are NOT
used here — holdout-v215 reservations are the fresh P781/P782
profile material.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v215** — RS from P781/P782 only, split
   `held_out_v215`, zero prompt overlap against every v1–v214
   file, gated in-generator.
2. **RS ipv6-Virtual-Template** — profiles P775–P780 (part
   `rs_virtualtemplateipv6`).
3. **Finalize** — additions assembly, manifest_v215_addendum
   with strict coverage before/after, BUILD_V215_LOG
   completion, git freeze check on v1–v214 files.

Split quota: RS tranches v23–v213 used quota 24 for the
360-record RS part (realized train 335 / dev 25); carried
unchanged.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V215_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

Generator: `gen_corpus_v215.py` (adapted from gen_corpus_v213.py;
disclosed adaptations: scope ip → ipv6, version
v213 → v215 throughout, probe references v206 stays (the v214
supply is the v206 probe's ipv6 slice), prior-tranche references
v212 → v214, profile ids P767–P772/P773/P774
→ P775–P780 train / P781/P782 holdout, part name
rs_virtualtemplateip → rs_virtualtemplateipv6, the 12 igmp source
paths and nouns are replaced by the 3 ipv6 nd/ra paths and nouns
of §1, the enum question builders (_enum_oneofq / _enum_notq,
adapted from gen_corpus_v23.py's _enum_inq / _enum_notq) and the
pair question builder are added, all profile definitions are
authored this run (plan §1, the extended small-supply pattern),
finalize base-file set extended through v214, coverage dir v213cov → v215cov, tranche 210 → 212, and the finalize blocker text
updated for the v214 ipv6 supply (3 GO / 8 ipv6 NO-GO of the v206
probe)).
The adapted generator is diffed against gen_corpus_v213.py
(normalizing the renamed tokens) before any generation; the
only differences are the intended version/scope/profile changes
above.
Verifiers: `verify_v215_common.py`, `verify_v215_holdout.py`,
`verify_v215_rs.py` (adapted from the v213 verifiers, same token
changes; part name updated).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for the modules/classes
  documented in v61/v65/v72/v76/v78/v80/v84/v86/v88/v90/v92/v93/v104
  and the 101 NO-GO Virtual-Template classes of the v206 plan §1 (the 8
  ipv6 ones via NO_GO in v214). Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v215

With v215 the ipv6-under-Virtual-Template subtree has full IV/SR/TE/RS
depth over the v206 probe map, completing all four deferred
Virtual-Template protocol subtrees (ospfv3 v208/v209, isis
v210/v211, ip v212/v213, ipv6 v214/v215) at full depth. What remains:
the other non-reserved interface list types,
cross-family compositions tranche 2+, or the held B1 library
extension. This tranche launches NO training; v215 records land
in later snapshots.
