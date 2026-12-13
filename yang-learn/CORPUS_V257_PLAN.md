# Corpus v257 plan — DEPTH tranche 254 (RS, LISP ipv6 profiles)

Status: written 2026-12-13 BEFORE any v257 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v256 supplied IV/SR/TE depth
over the 3 ipv6-under-LISP GO classes of the v252 fresh probe
and explicitly deferred RS to this tranche (the v252→v253 /
v254→v255 pattern), flagging the supply as very thin. This tranche
supplies that RS: hand-authored deployment profiles embedded in
the prompt, each rule a simple declarative predicate over one
v256-ground leaf, 15 questions per rule, verdicts computed by the
predicate in the generator and re-evaluated independently by fresh
checker code that parses the rule text and the tested value back
out of the prompt. RS records carry `validation: {tool: none}` —
no yangson arbitration applies to profile rules (v23–v255 RS
precedent); the base schema facts (ranges) come from pyang only,
via `gen_corpus_v4.wide_facts` / the v256 generator's `classes()`
table, and every rule's source path is a real constrained fact in
that supply (re-verified 2026-12-13, §1 — the v256 derivation
re-run this run: exactly 3 classes, 2 range / 1 enumeration; all
3 chosen paths present in the v256 classes() table AND in the
v256 train/dev/holdout records, ranges identical to the §1
values below, every class must/when-free by the v256 class
filter; derive_v257.py + derive_out.txt in
hidden_files/v257probe/: DERIVED 3, ALL_LEAVES_OK True).
Supply note: the v256 GO set carries only **3 classes — 2 range
leaves and 1 enumeration leaf** — so the standard 6-profile ×
4-rule train shape cannot be filled with four distinct leaves per
profile; this tranche follows the v215/v241/v245 extended
small-supply pattern, disclosed here rather than padded: every
profile carries four rules over the **3 distinct leaves** — one
single-leaf rule per leaf (the two range leaves plus the
enumeration leaf, the v23 P33/P35 enum-rule precedent: RS
predicates over an enumeration are stated as "must be one of …" /
"must not be …", the forms the independent verifier
re-evaluates) plus one pair rule over the two range leaves (the
v205 P740 / v23 P35 relation-rule precedent). No profile reuses
a leaf in two SINGLE-leaf rules (the v23 guard, held in full);
the pair rule's phrasing ("configured with X and Y") cannot
collide with any single-leaf question, so the v23 P32
identical-prompt collision cannot recur. Leaves are reused
ACROSS profiles, each reuse with a DIFFERENT predicate (and
different thresholds / question values) from every other rule
touching the same leaf; the pair rule's direction is
interval-below-lifetime in every train profile and
lifetime-below-interval in both holdout profiles. The profile
definitions are the v245 ipv6 profile definitions carried over
unchanged except for the profile ids, the LISP source paths and
LISP-prefixed profile titles — the 3 leaves, their ranges and
the predicate vocabulary are identical between the
ipv6-under-ucse (v244/v245) and ipv6-under-LISP (v256) supplies,
verified in §1. Holdout profiles re-predicate train leaves with
different predicates, thresholds and question values (the v23
precedent; for the enumeration leaf the holdout predicates are
the singleton "must be one of High" / "must be one of Low"
forms, distinct from every train enum predicate), so holdout
prompts are disjoint from train prompts by construction as well
as by the zero-overlap gate. No Codex gate.
Corpus v1–v256 files are FROZEN. All v257 work lands as new
files: `gen_corpus_v257.py`, `corpus/parts_v257/`,
`corpus/train_v257_additions.jsonl`,
`corpus/dev_v257_additions.jsonl`, `corpus/holdout_v257.jsonl`,
`corpus/BUILD_V257_LOG.md`, `corpus/manifest_v257_addendum.json`,
`verify_v257_rs.py`, `verify_v257_holdout.py`,
`verify_v257_common.py`. This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots.

Baseline (verified 2026-12-13 by line count / manifest
accounting): corpus total **192,603 train**, dev 11,891,
holdouts total 37,171. Coverage after v256 (strict,
v3_coverage.py): **75,189 raw / 39,775 normalized** of
154,052 / 68,250 eligible (goal 77,026 raw = 50%; 75,189 =
97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v256,
so coverage is expected to stay flat — the gain is RS depth,
reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-13)

All 3 classes of the v256 `classes()` table
(the v256 plan §1 derivation: exactly 3 classes, 2
range / 1 enumeration — matching the v252 probe counts;
every path present in transparent form, type/range identical to
the v256 §1 values, `must=[]` / `when=[]` on every leaf by the
v256 class filter, all 3 SR/TE-eligible in v256):

- `/native/interface/LISP/ipv6/nd/ra/interval/interval_sec` — uint16 4..65535 (range)
- `/native/interface/LISP/ipv6/nd/ra/specific-route/lifetime` — uint32 0..4294967295 (range)
- `/native/interface/LISP/ipv6/nd/ra/specific-route/preference` — enumeration {High, Medium, Low}

There are no other ipv6-under-LISP GO classes; the 22 NO-GO
classes of the v252 probe stay excluded.

Profiles: P935–P940 train (6 profiles × 4 rules × 15 questions =
360 records), P941/P942 holdout (2 profiles × 4 rules × 15 = 120
records). Profile ids continue the global sequence (…P933/P934
v255 holdout; v256 authored no RS profiles — verified by a
corpus-wide profile-id scan this run, highest in use = P934).
Every profile targets the 3 distinct leaves (plan header supply
note); leaves are reused across profiles only, each time with a
different predicate. All question values lie inside the
leaf's base schema range, so every verdict is decided by the
profile predicate alone.

Train profiles (rule predicates; rule order as listed):

- **P935 LISP ipv6 nd ra basic standard**: (1) ipv6 nd ra
  interval cap 3600; (2) ipv6 nd ra specific-route lifetime
  floor 1000; (3) ipv6 nd ra specific-route preference one of
  High, Medium; (4) pair — ipv6 nd ra interval below ipv6 nd ra
  specific-route lifetime.
- **P936 LISP ipv6 nd ra second standard**: (1) ipv6 nd ra
  interval floor 60; (2) ipv6 nd ra specific-route lifetime cap
  86400; (3) ipv6 nd ra specific-route preference must not be
  Low; (4) pair — interval below lifetime.
- **P937 LISP ipv6 nd ra interval standard**: (1) ipv6 nd ra
  interval multiple of 100; (2) ipv6 nd ra specific-route
  lifetime multiple of 1000; (3) ipv6 nd ra specific-route
  preference one of Medium, Low; (4) pair — interval below
  lifetime.
- **P938 LISP ipv6 nd ra lifetime standard**: (1) ipv6 nd ra
  interval exactly 600; (2) ipv6 nd ra specific-route lifetime
  exactly 86400; (3) ipv6 nd ra specific-route preference must
  not be High; (4) pair — interval below lifetime.
- **P939 LISP ipv6 nd ra preference standard**: (1) ipv6 nd ra
  interval cap 10000; (2) ipv6 nd ra specific-route lifetime
  floor 10000; (3) ipv6 nd ra specific-route preference one of
  High, Low; (4) pair — interval below lifetime.
- **P940 LISP ipv6 nd ra relation standard**: (1) pair —
  interval below lifetime; (2) ipv6 nd ra interval floor 1000;
  (3) ipv6 nd ra specific-route lifetime cap 100000; (4) ipv6
  nd ra specific-route preference must not be Medium.

Holdout profiles (4 rules × 15 = 60 each, 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold from every train rule — the v23 precedent;
the pair rule's direction is reversed vs train):

- **P941 LISP ipv6 nd ra holdout standard**: (1) ipv6 nd ra
  interval multiple of 15; (2) ipv6 nd ra specific-route
  lifetime multiple of 100; (3) ipv6 nd ra specific-route
  preference one of High; (4) pair — ipv6 nd ra specific-route
  lifetime below ipv6 nd ra interval.
- **P942 LISP ipv6 nd ra holdout second standard**: (1) ipv6 nd
  ra interval floor 500; (2) ipv6 nd ra specific-route lifetime
  cap 5000; (3) ipv6 nd ra specific-route preference one of Low;
  (4) pair — lifetime below interval.

Leaf accounting: train rules touch 30 leaf-slots over the 3
distinct leaves (each profile: interval ×2 slots counting the
pair, lifetime ×2, preference ×1); every single-leaf predicate
is distinct across all train profiles. Holdout rules touch 10
further leaf-slots over the same 3 leaves, each with a different
predicate and threshold from its train rules (pair direction
reversed). Within-profile single-leaf disjointness holds for
all eight profiles (P935–P942).

## 2. Reservations (holdout first)

Holdout-v257 is generated BEFORE any train part, from profiles
P941/P942 only (§1); their profile ids never appear in train/dev
(asserted in-generator). Reserved holdout pools from earlier
tranches (the 20,220 reserved-list interface facts, the 2,300
reserved-hash non-interface facts) stay holdout-only and are NOT
used here — holdout-v257 reservations are the fresh P941/P942
profile material.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v257** — RS from P941/P942 only, split
   `held_out_v257`, zero prompt overlap against every v1–v256
   file, gated in-generator.
2. **RS LISP ipv6** — profiles P935–P940 (part `rs_lispipv6`).
3. **Finalize** — additions assembly, manifest_v257_addendum
   with strict coverage before/after, BUILD_V257_LOG
   completion, git freeze check on v1–v256 files.

Split quota: RS tranches v23–v255 used quota 24 for the
360-record RS part (realized train 335 / dev 25); carried
unchanged.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V257_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

Generator: `gen_corpus_v257.py` (adapted from
gen_corpus_v245.py; disclosed adaptations: scope ucse → LISP,
version v245 → v257 throughout, supply v244 → v256,
profile ids P887–P892/P893/P894 → P935–P940 train / P941/P942
holdout, part name rs_ucseipv6 → rs_lispipv6, profile titles
prefixed "LISP " (the v245 titles carried, LISP context added;
rule texts, nouns, predicates and question values unchanged —
the 3 leaves, ranges and vocabulary are identical between the
v244 and v256 supplies), the 3 ipv6 nd/ra source paths'
interface segment ucse → LISP, finalize base-file set extended
through v256, coverage dir v245cov → v257cov, tranche 242 →
254, RS precedent lists extended through v255, denominator_
normalized set to 68250 (the v250–v256 manifest value; v245
carried a drifted 68248), and the finalize blocker text updated
for the v252 LISP probe (78 candidates, 56 GO / 22 NO-GO; the
3 ipv6 GO classes built in v256) plus the PCS_PARENT_MUST
blocker carried since v235).
The adapted generator is diffed against gen_corpus_v245.py
(normalizing the renamed tokens) before any generation; the
only differences are the intended version/scope/profile changes
above.
Verifiers: `verify_v257_common.py`, `verify_v257_holdout.py`,
`verify_v257_rs.py` (adapted from the v245 verifiers, same token
changes; part name updated).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson
  library → PM-only. The same absence holds for the
  modules/classes documented in v61/v65/v72/v76/v78/v80/v84/
  v86/v88/v90/v92/v93 and the 22 NO-GO LISP classes of the
  v252 probe. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST** (v235): Port-channel-subinterface ground
  stays blocked under the chain-only method, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v257

With v257 the LISP ipv6 ground has full IV/SR/TE/RS depth and
the whole LISP tree is complete on the v252 probe map
(interface-native v252/v253, isis v254/v255, ipv6 v256/v257).
What remains: the other remaining non-reserved single-level
interface list types (Multilink, Vif, overlay and smaller
types, same method), cross-family compositions, or a planned
companion-state methodology extension for the
Port-channel-subinterface ground. This tranche launches NO
training; v257 records land in later snapshots.
