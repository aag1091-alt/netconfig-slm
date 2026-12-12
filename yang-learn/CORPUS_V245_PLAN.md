# Corpus v245 plan — DEPTH tranche 242 (RS, ucse/ipv6 profiles)

Status: written 2026-12-12 BEFORE any v245 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v244 supplied IV/SR/TE depth over
the 3 ipv6-under-ucse GO classes of the v242 probe
and explicitly deferred RS to this tranche (the v242→v243 /
v240→v241 pattern), flagging the supply as very thin. This tranche supplies that RS: hand-authored deployment profiles embedded in the prompt, each rule a simple
declarative predicate over one v244-ground leaf, 15 questions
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
v227/v229/v232/v234/v237/v239/v241/v243 precedent); the
base schema facts (ranges) come from pyang only, via
`gen_corpus_v4.wide_facts` / the v244 generator's `classes()` table,
and every rule's source path is a real constrained fact in that
supply (re-verified 2026-12-12, §1 — the v244 derivation re-run this
run: exactly 3 classes, 2 range / 1 enumeration; all 3 chosen
paths present in the v244 classes() table AND in the v244 train/dev/
holdout records, ranges identical to the §1 values below, every class
must/when-free by the v244 class filter; derive_v245.py +
derive_out.txt in hidden_files/v245probe/).
Supply note: the v244 GO set carries only **3 classes — 2 range
leaves and 1 enumeration leaf** — so the standard 6-profile × 4-rule
train shape cannot be filled with four distinct leaves per profile;
this tranche follows the v215/v241 extended small-supply pattern, disclosed here rather than padded: every profile carries four rules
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
v241 ipv6 profile definitions carried over unchanged except for the
profile ids and the ucse source paths — the 3 leaves, their ranges
and the predicate vocabulary are identical between the
ipv6-under-VirtualPortGroup (v240/v241) and ipv6-under-ucse
(v244) supplies, verified in §1. Holdout profiles
re-predicate train leaves with different predicates, thresholds and
question values (the v23 precedent; for the enumeration leaf the
holdout predicates are the singleton "must be one of High" /
"must be one of Low" forms, distinct from every train enum
predicate), so holdout prompts are disjoint from train prompts by
construction as well as by the zero-overlap gate. No Codex gate.
Corpus v1–v244 files are FROZEN. All v245 work lands as new files:
`gen_corpus_v245.py`, `corpus/parts_v245/`,
`corpus/train_v245_additions.jsonl`,
`corpus/dev_v245_additions.jsonl`, `corpus/holdout_v245.jsonl`,
`corpus/BUILD_V245_LOG.md`, `corpus/manifest_v245_addendum.json`,
`verify_v245_rs.py`, `verify_v245_holdout.py`,
`verify_v245_common.py`. This tranche launches NO
training, spends $0, and publishes nothing to Hugging Face — its
records land in later snapshots.

Baseline (verified 2026-12-12 by line count / manifest accounting):
corpus total **188,375 train**, dev 11,451, holdouts
total 35,837. Coverage after v244 (strict, v3_coverage.py):
**75,189 raw / 39,775 normalized** of 154,052 / 68,248 eligible
(goal 77,026 raw = 50%; 75,189 = 97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v244, so
coverage is expected to stay flat — the gain is RS depth, reported
as such.

## 1. Source paths (pyang facts, re-verified 2026-12-12)

All 3 classes of the v244 `classes()` table
(the v244 plan §1 derivation: exactly 3 classes, 2
range / 1 enumeration — matching the v242 probe counts;
every path present in transparent form, type/range identical to
the v244 §1 values, `must=[]` / `when=[]` on every leaf by the v244
class filter, all 3 SR/TE-eligible in v244):

- `/native/interface/ucse/ipv6/nd/ra/interval/interval_sec` — uint16 4..65535 (range)
- `/native/interface/ucse/ipv6/nd/ra/specific-route/lifetime` — uint32 0..4294967295 (range)
- `/native/interface/ucse/ipv6/nd/ra/specific-route/preference` — enumeration {High, Medium, Low}

There are no other ipv6-under-ucse GO classes; the 3
ipv6 NO-GO classes of the v242 probe stay excluded.

Profiles: P887–P892 train (6 profiles × 4 rules × 15 questions =
360 records), P893/P894 holdout (2 profiles × 4 rules × 15 = 120
records). Profile ids continue the global sequence (…P885/P886
v243 holdout; v244 authored no RS profiles — verified by a corpus-
wide profile-id scan this run, highest in use = P886).
Every profile targets the 3 distinct leaves (plan header supply
note); leaves are reused across profiles only, each time with a
different predicate. All question values lie inside the
leaf's base schema range, so every verdict is decided by the profile
predicate alone.

Train profiles (rule predicates; rule order as listed):

- **P887 ipv6 nd ra basic standard**: (1) ipv6 nd ra interval
  cap 3600; (2) ipv6 nd ra specific-route lifetime floor 1000;
  (3) ipv6 nd ra specific-route preference one of High, Medium;
  (4) pair — ipv6 nd ra interval below ipv6 nd ra
  specific-route lifetime.
- **P888 ipv6 nd ra second standard**: (1) ipv6 nd ra interval
  floor 60; (2) ipv6 nd ra specific-route lifetime cap 86400;
  (3) ipv6 nd ra specific-route preference must not be Low;
  (4) pair — interval below lifetime.
- **P889 ipv6 nd ra interval standard**: (1) ipv6 nd ra interval
  multiple of 100; (2) ipv6 nd ra specific-route lifetime
  multiple of 1000; (3) ipv6 nd ra specific-route preference
  one of Medium, Low; (4) pair — interval below lifetime.
- **P890 ipv6 nd ra lifetime standard**: (1) ipv6 nd ra interval
  exactly 600; (2) ipv6 nd ra specific-route lifetime exactly
  86400; (3) ipv6 nd ra specific-route preference must not be
  High; (4) pair — interval below lifetime.
- **P891 ipv6 nd ra preference standard**: (1) ipv6 nd ra
  interval cap 10000; (2) ipv6 nd ra specific-route lifetime
  floor 10000; (3) ipv6 nd ra specific-route preference one of
  High, Low; (4) pair — interval below lifetime.
- **P892 ipv6 nd ra relation standard**: (1) pair — interval
  below lifetime; (2) ipv6 nd ra interval floor 1000; (3) ipv6
  nd ra specific-route lifetime cap 100000; (4) ipv6 nd ra
  specific-route preference must not be Medium.

Holdout profiles (4 rules × 15 = 60 each, 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold from every train rule — the v23 precedent;
the pair rule's direction is reversed vs train):

- **P893 holdout standard**: (1) ipv6 nd ra interval multiple
  of 15; (2) ipv6 nd ra specific-route lifetime multiple of
  100; (3) ipv6 nd ra specific-route preference one of High;
  (4) pair — ipv6 nd ra specific-route lifetime below ipv6 nd
  ra interval.
- **P894 holdout second standard**: (1) ipv6 nd ra interval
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
all eight profiles (P887–P894).

## 2. Reservations (holdout first)

Holdout-v245 is generated BEFORE any train part, from profiles
P893/P894 only (§1); their profile ids never appear in train/dev
(asserted in-generator). Reserved holdout pools from earlier
tranches (the 20,220 reserved-list interface facts, the 2,300
reserved-hash non-interface facts) stay holdout-only and are NOT
used here — holdout-v245 reservations are the fresh P893/P894
profile material.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v245** — RS from P893/P894 only, split
   `held_out_v245`, zero prompt overlap against every v1–v244
   file, gated in-generator.
2. **RS ipv6-ucse** — profiles P887–P892 (part
   `rs_ucseipv6`).
3. **Finalize** — additions assembly, manifest_v245_addendum
   with strict coverage before/after, BUILD_V245_LOG
   completion, git freeze check on v1–v244 files.

Split quota: RS tranches v23–v243 used quota 24 for the
360-record RS part (realized train 335 / dev 25); carried
unchanged.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V245_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

Generator: `gen_corpus_v245.py` (adapted from gen_corpus_v241.py;
disclosed adaptations: scope VirtualPortGroup → ucse, version
v241 → v245 throughout, supply v240 → v244, prior-tranche references
v239 → v243, profile ids P871–P876/P877/P878
→ P887–P892 train / P893/P894 holdout, part name
rs_vpgipv6 → rs_ucseipv6, the 3 ipv6 nd/ra source
paths' interface segment VirtualPortGroup → ucse (leaf suffixes, ranges, nouns,
predicates and question values unchanged — the v241 definitions
carried over, the v234 precedent), finalize base-file set extended through v244 (base loop covers
through v234, v235 added no files, then the
v236–v244 additions
explicitly), coverage dir v241cov → v245cov, tranche 238 → 242, RS precedent lists extended through v243, and the finalize blocker text
updated for the v242 ucse/ipv6 supply (11 NO-GO ucse classes of the v242
probe, the 3 ipv6 ones via NO_GO in v244)).
The adapted generator is diffed against gen_corpus_v241.py
(normalizing the renamed tokens) before any generation; the
only differences are the intended version/scope/profile changes
above.
Verifiers: `verify_v245_common.py`, `verify_v245_holdout.py`,
`verify_v245_rs.py` (adapted from the v241 verifiers, same token
changes; part name updated).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for the modules/classes
  documented in v61/v65/v72/v76/v78/v80/v84/v86/v88/v90/v92/v93
  and the 11 NO-GO ucse classes of the v242 probe
  (the 3 ipv6 ones via NO_GO in v244). Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST** (v235): Port-channel-subinterface ground
  stays blocked under the chain-only method, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v245

With v245 the ipv6-under-ucse subtree has full IV/SR/TE/RS
depth over the v242 probe map, completing all deferred
ucse protocol subtrees (interface-native v242/v243, ipv6 v244/v245) — the ucse map is complete. What remains:
the other remaining non-reserved single-level interface list
types (Serial, vmi, LISP, Multilink, Vif, overlay and
smaller types), cross-family compositions, or a planned companion-state
methodology extension for the Port-channel-subinterface ground.
This tranche launches NO training; v245 records land
in later snapshots.
