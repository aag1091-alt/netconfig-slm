# Corpus v241 plan — DEPTH tranche 238 (RS, VirtualPortGroup/ipv6 profiles)

Status: written 2026-12-12 BEFORE any v241 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v240 supplied IV/SR/TE depth over
the 3 ipv6-under-VirtualPortGroup GO classes of the v236 probe
and explicitly deferred RS to this tranche (the v238→v239 pattern),
flagging the supply as very thin. This tranche supplies that RS: hand-authored deployment profiles embedded in the prompt, each rule a simple
declarative predicate over one v240-ground leaf, 15 questions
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
v201/v203/v205/v207/v209/v211/v213/v215/v217/v219/v221/v223/v225/
v227/v229/v232/v234/v237/v239 precedent); the
base schema facts (ranges) come from pyang only, via
`gen_corpus_v4.wide_facts` / the v240 generator's `classes()` table,
and every rule's source path is a real constrained fact in that
supply (re-verified 2026-12-12, §1 — the v240 derivation re-run this
run: exactly 3 classes, 2 range / 1 enumeration; all 3 chosen
paths present in the v240 classes() table AND in the v240 train/dev/
holdout records, ranges identical to the §1 values below, every class
must/when-free by the v240 class filter; derive_v241.py +
derive_out.txt in hidden_files/v241probe/).
Supply note: the v240 GO set carries only **3 classes — 2 range
leaves and 1 enumeration leaf** — so the standard 6-profile × 4-rule
train shape cannot be filled with four distinct leaves per profile;
this tranche follows the v215 extended small-supply pattern, disclosed here rather than padded: every profile carries four rules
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
lifetime-below-interval in both holdout profiles. The profile definitions are the
v215 ipv6 profile definitions carried over unchanged except for the
profile ids and the VirtualPortGroup source paths — the 3 leaves, their ranges
and the predicate vocabulary are identical between the
ipv6-under-Virtual-Template (v214/v215) and ipv6-under-VirtualPortGroup
(v240) supplies, verified in §1. Holdout profiles
re-predicate train leaves with different predicates, thresholds and
question values (the v23 precedent; for the enumeration leaf the
holdout predicates are the singleton "must be one of High" /
"must be one of Low" forms, distinct from every train enum
predicate), so holdout prompts are disjoint from train prompts by
construction as well as by the zero-overlap gate. No Codex gate.
Corpus v1–v240 files are FROZEN. All v241 work lands as new files:
`gen_corpus_v241.py`, `corpus/parts_v241/`,
`corpus/train_v241_additions.jsonl`,
`corpus/dev_v241_additions.jsonl`, `corpus/holdout_v241.jsonl`,
`corpus/BUILD_V241_LOG.md`, `corpus/manifest_v241_addendum.json`,
`verify_v241_rs.py`, `verify_v241_holdout.py`,
`verify_v241_common.py`. This tranche launches NO
training, spends $0, and publishes nothing to Hugging Face — its
records land in later snapshots.

Baseline (verified 2026-12-12 by line count / manifest accounting):
corpus total **186,939 train**, dev 11,297, holdouts
total 35,375. Coverage after v240 (strict, v3_coverage.py):
**75,189 raw / 39,775 normalized** of 154,052 / 68,248 eligible
(goal 77,026 raw = 50%; 75,189 = 97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v240, so
coverage is expected to stay flat — the gain is RS depth, reported
as such.

## 1. Source paths (pyang facts, re-verified 2026-12-12)

All 3 classes of the v240 `classes()` table
(the v240 plan §1 derivation: exactly 3 classes, 2
range / 1 enumeration — matching the v236 probe counts;
every path present in transparent form, type/range identical to
the v240 §1 values, `must=[]` / `when=[]` on every leaf by the v240
class filter, all 3 SR/TE-eligible in v240):

- `/native/interface/VirtualPortGroup/ipv6/nd/ra/interval/interval_sec` — uint16 4..65535 (range)
- `/native/interface/VirtualPortGroup/ipv6/nd/ra/specific-route/lifetime` — uint32 0..4294967295 (range)
- `/native/interface/VirtualPortGroup/ipv6/nd/ra/specific-route/preference` — enumeration {High, Medium, Low}

There are no other ipv6-under-VirtualPortGroup GO classes; the 3
ipv6 NO-GO classes of the v236 probe stay excluded.

Profiles: P871–P876 train (6 profiles × 4 rules × 15 questions =
360 records), P877/P878 holdout (2 profiles × 4 rules × 15 = 120
records). Profile ids continue the global sequence (…P869/P870
v239 holdout; v240 authored no RS profiles — verified by a corpus-
wide profile-id scan this run, highest in use = P870).
Every profile targets the 3 distinct leaves (plan header supply
note); leaves are reused across profiles only, each time with a
different predicate. All question values lie inside the
leaf's base schema range, so every verdict is decided by the profile
predicate alone.

Train profiles (rule predicates; rule order as listed):

- **P871 ipv6 nd ra basic standard**: (1) ipv6 nd ra interval
  cap 3600; (2) ipv6 nd ra specific-route lifetime floor 1000;
  (3) ipv6 nd ra specific-route preference one of High, Medium;
  (4) pair — ipv6 nd ra interval below ipv6 nd ra
  specific-route lifetime.
- **P872 ipv6 nd ra second standard**: (1) ipv6 nd ra interval
  floor 60; (2) ipv6 nd ra specific-route lifetime cap 86400;
  (3) ipv6 nd ra specific-route preference must not be Low;
  (4) pair — interval below lifetime.
- **P873 ipv6 nd ra interval standard**: (1) ipv6 nd ra interval
  multiple of 100; (2) ipv6 nd ra specific-route lifetime
  multiple of 1000; (3) ipv6 nd ra specific-route preference
  one of Medium, Low; (4) pair — interval below lifetime.
- **P874 ipv6 nd ra lifetime standard**: (1) ipv6 nd ra interval
  exactly 600; (2) ipv6 nd ra specific-route lifetime exactly
  86400; (3) ipv6 nd ra specific-route preference must not be
  High; (4) pair — interval below lifetime.
- **P875 ipv6 nd ra preference standard**: (1) ipv6 nd ra
  interval cap 10000; (2) ipv6 nd ra specific-route lifetime
  floor 10000; (3) ipv6 nd ra specific-route preference one of
  High, Low; (4) pair — interval below lifetime.
- **P876 ipv6 nd ra relation standard**: (1) pair — interval
  below lifetime; (2) ipv6 nd ra interval floor 1000; (3) ipv6
  nd ra specific-route lifetime cap 100000; (4) ipv6 nd ra
  specific-route preference must not be Medium.

Holdout profiles (4 rules × 15 = 60 each, 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold from every train rule — the v23 precedent;
the pair rule's direction is reversed vs train):

- **P877 holdout standard**: (1) ipv6 nd ra interval multiple
  of 15; (2) ipv6 nd ra specific-route lifetime multiple of
  100; (3) ipv6 nd ra specific-route preference one of High;
  (4) pair — ipv6 nd ra specific-route lifetime below ipv6 nd
  ra interval.
- **P878 holdout second standard**: (1) ipv6 nd ra interval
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
all eight profiles (P871–P878).

## 2. Reservations (holdout first)

Holdout-v241 is generated BEFORE any train part, from profiles
P877/P878 only (§1); their profile ids never appear in train/dev
(asserted in-generator). Reserved holdout pools from earlier
tranches (the 20,220 reserved-list interface facts, the 2,300
reserved-hash non-interface facts) stay holdout-only and are NOT
used here — holdout-v241 reservations are the fresh P877/P878
profile material.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v241** — RS from P877/P878 only, split
   `held_out_v241`, zero prompt overlap against every v1–v240
   file, gated in-generator.
2. **RS ipv6-VirtualPortGroup** — profiles P871–P876 (part
   `rs_vpgipv6`).
3. **Finalize** — additions assembly, manifest_v241_addendum
   with strict coverage before/after, BUILD_V241_LOG
   completion, git freeze check on v1–v240 files.

Split quota: RS tranches v23–v239 used quota 24 for the
360-record RS part (realized train 335 / dev 25); carried
unchanged.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V241_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

Generator: `gen_corpus_v241.py` (adapted from gen_corpus_v215.py;
disclosed adaptations: scope Virtual-Template → VirtualPortGroup, version
v215 → v241 throughout, supply v214 → v240, prior-tranche references
v213 → v239, profile ids P775–P780/P781/P782
→ P871–P876 train / P877/P878 holdout, part name
rs_virtualtemplateipv6 → rs_vpgipv6, the 3 ipv6 nd/ra source
paths' interface segment Virtual-Template → VirtualPortGroup (leaf suffixes, ranges, nouns,
predicates and question values unchanged — the v215 definitions
carried over, the v234 precedent), finalize base-file set extended through v240 (base loop covers
through v234, v235 added no files, then the
v236, v237, v238, v239 and v240 additions
explicitly), coverage dir v215cov → v241cov, tranche 212 → 238, RS precedent lists extended through v239, and the finalize blocker text
updated for the v240 ipv6 supply (3 GO / 3 ipv6 NO-GO of the v236
probe)).
The adapted generator is diffed against gen_corpus_v215.py
(normalizing the renamed tokens) before any generation; the
only differences are the intended version/scope/profile changes
above.
Verifiers: `verify_v241_common.py`, `verify_v241_holdout.py`,
`verify_v241_rs.py` (adapted from the v215 verifiers, same token
changes; part name updated).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for the modules/classes
  documented in v61/v65/v72/v76/v78/v80/v84/v86/v88/v90/v92/v93
  and the 13 NO-GO VirtualPortGroup classes of the v236 probe
  (the 3 ipv6 ones via NO_GO in v240). Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST** (v235): Port-channel-subinterface ground
  stays blocked under the chain-only method, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v241

With v241 the ipv6-under-VirtualPortGroup subtree has full IV/SR/TE/RS
depth over the v236 probe map, completing all deferred
VirtualPortGroup protocol subtrees (interface-native v236/v237, ip
v238/v239, ipv6 v240/v241) — the VirtualPortGroup map is complete. What remains:
the other remaining non-reserved single-level interface list
types (ucse, Serial, vmi, LISP, Multilink, Vif, overlay and
smaller types), cross-family compositions, or a planned companion-state
methodology extension for the Port-channel-subinterface ground.
This tranche launches NO training; v241 records land
in later snapshots.
