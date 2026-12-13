# Corpus v263 plan — DEPTH tranche 260 (RS, Multilink ipv6 profiles)

Status: written 2026-12-13 BEFORE any v263 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v262 supplied IV/SR/TE depth
over the 3 ipv6-under-Multilink GO classes of the v258 fresh probe
and explicitly deferred RS to this tranche (the v260→v261 /
v256→v257 pattern), flagging the supply as very thin. This tranche
supplies that RS: hand-authored deployment profiles embedded in
the prompt, each rule a simple declarative predicate over one
v262-ground leaf, 15 questions per rule, verdicts computed by the
predicate in the generator and re-evaluated independently by fresh
checker code that parses the rule text and the tested value back
out of the prompt. RS records carry `validation: {tool: none}` —
no yangson arbitration applies to profile rules (v23–v261 RS
precedent); the base schema facts (ranges) come from pyang only,
via `gen_corpus_v4.wide_facts` / the v262 generator's `classes()`
table, and every rule's source path is a real constrained fact in
that supply (re-verified 2026-12-13, §1 — the v262 derivation
re-run this run: exactly 3 classes, 2 range / 1 enumeration; all
3 chosen paths present in the v262 classes() table AND in the
v262 train/dev/holdout records, ranges identical to the §1
values below, every class must/when-free by the v262 class
filter; derive_v263.py + derive_out.txt in
hidden_files/v263probe/).
Supply note: the v262 GO set carries only **3 classes — 2 range
leaves and 1 enumeration leaf** — so the standard 6-profile ×
4-rule train shape cannot be filled with four distinct leaves per
profile; this tranche follows the v215/v241/v245/v257 extended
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
definitions are the v257 ipv6 profile definitions carried over
unchanged except for the profile ids, the Multilink source paths
and Multilink-prefixed profile titles — the 3 leaves, their
ranges and the predicate vocabulary are identical between the
ipv6-under-LISP (v256/v257) and ipv6-under-Multilink (v262)
supplies, verified in §1. Holdout profiles re-predicate train
leaves with different predicates, thresholds and question values
(the v23 precedent; for the enumeration leaf the holdout
predicates are the singleton "must be one of High" / "must be
one of Low" forms, distinct from every train enum predicate),
so holdout prompts are disjoint from train prompts by
construction as well as by the zero-overlap gate. No Codex gate.
Corpus v1–v262 files are FROZEN. All v263 work lands as new
files: `gen_corpus_v263.py`, `corpus/parts_v263/`,
`corpus/train_v263_additions.jsonl`,
`corpus/dev_v263_additions.jsonl`, `corpus/holdout_v263.jsonl`,
`corpus/BUILD_V263_LOG.md`, `corpus/manifest_v263_addendum.json`,
`verify_v263_rs.py`, `verify_v263_holdout.py`,
`verify_v263_common.py`. This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots.

Baseline (verified 2026-12-13 by line count / manifest
accounting): corpus total **193,838 train**, dev 12,093,
holdouts total 37,615. Coverage after v262 (strict,
v3_coverage.py): **75,189 raw / 39,775 normalized** of
154,052 / 68,250 eligible (goal 77,026 raw = 50%; 75,189 =
97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v262,
so coverage is expected to stay flat — the gain is RS depth,
reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-13)

All 3 classes of the v262 `classes()` table
(the v262 plan §1 derivation: exactly 3 classes, 2
range / 1 enumeration — matching the v258 probe counts;
every path present in transparent form, type/range identical to
the v262 §1 values, `must=[]` / `when=[]` on every leaf by the
v262 class filter, all 3 SR/TE-eligible in v262):

- `/native/interface/Multilink/ipv6/nd/ra/interval/interval_sec` — uint16 4..65535 (range)
- `/native/interface/Multilink/ipv6/nd/ra/specific-route/lifetime` — uint32 0..4294967295 (range)
- `/native/interface/Multilink/ipv6/nd/ra/specific-route/preference` — enumeration {High, Medium, Low}

There are no other ipv6-under-Multilink GO classes; the 9 NO-GO
classes of the v258 probe stay excluded.

Profiles: P959–P964 train (6 profiles × 4 rules × 15 questions =
360 records), P965/P966 holdout (2 profiles × 4 rules × 15 = 120
records). Profile ids continue the global sequence (…P957/P958
v261 holdout; v262 authored no RS profiles — verified by a
corpus-wide profile-id scan this run, highest in use = P958).
Every profile targets the 3 distinct leaves (plan header supply
note); leaves are reused across profiles only, each time with a
different predicate. All question values lie inside the
leaf's base schema range, so every verdict is decided by the
profile predicate alone.

Train profiles (rule predicates; rule order as listed):

- **P959 Multilink ipv6 nd ra basic standard**: (1) ipv6 nd ra
  interval cap 3600; (2) ipv6 nd ra specific-route lifetime
  floor 1000; (3) ipv6 nd ra specific-route preference one of
  High, Medium; (4) pair — ipv6 nd ra interval below ipv6 nd ra
  specific-route lifetime.
- **P960 Multilink ipv6 nd ra second standard**: (1) ipv6 nd ra
  interval floor 60; (2) ipv6 nd ra specific-route lifetime cap
  86400; (3) ipv6 nd ra specific-route preference must not be
  Low; (4) pair — interval below lifetime.
- **P961 Multilink ipv6 nd ra interval standard**: (1) ipv6 nd ra
  interval multiple of 100; (2) ipv6 nd ra specific-route
  lifetime multiple of 1000; (3) ipv6 nd ra specific-route
  preference one of Medium, Low; (4) pair — interval below
  lifetime.
- **P962 Multilink ipv6 nd ra lifetime standard**: (1) ipv6 nd ra
  interval exactly 600; (2) ipv6 nd ra specific-route lifetime
  exactly 86400; (3) ipv6 nd ra specific-route preference must
  not be High; (4) pair — interval below lifetime.
- **P963 Multilink ipv6 nd ra preference standard**: (1) ipv6 nd ra
  interval cap 10000; (2) ipv6 nd ra specific-route lifetime
  floor 10000; (3) ipv6 nd ra specific-route preference one of
  High, Low; (4) pair — interval below lifetime.
- **P964 Multilink ipv6 nd ra relation standard**: (1) pair —
  interval below lifetime; (2) ipv6 nd ra interval floor 1000;
  (3) ipv6 nd ra specific-route lifetime cap 100000; (4) ipv6
  nd ra specific-route preference must not be Medium.

Holdout profiles (4 rules × 15 = 60 each, 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold from every train rule — the v23 precedent;
the pair rule's direction is reversed vs train):

- **P965 Multilink ipv6 nd ra holdout standard**: (1) ipv6 nd ra
  interval multiple of 15; (2) ipv6 nd ra specific-route
  lifetime multiple of 100; (3) ipv6 nd ra specific-route
  preference one of High; (4) pair — ipv6 nd ra specific-route
  lifetime below ipv6 nd ra interval.
- **P966 Multilink ipv6 nd ra holdout second standard**: (1) ipv6 nd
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
all eight profiles (P959–P966).

## 2. Reservations (holdout first)

Holdout-v263 is generated BEFORE any train part, from profiles
P965/P966 only (§1); their profile ids never appear in train/dev
(asserted in-generator). Reserved holdout pools from earlier
tranches (the 20,220 reserved-list interface facts, the 2,300
reserved-hash non-interface facts) stay holdout-only and are NOT
used here — holdout-v263 reservations are the fresh P965/P966
profile material.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v263** — RS from P965/P966 only, split
   `held_out_v263`, zero prompt overlap against every v1–v262
   file, gated in-generator.
2. **RS Multilink ipv6** — profiles P959–P964 (part `rs_multilinkipv6`).
3. **Finalize** — additions assembly, manifest_v263_addendum
   with strict coverage before/after, BUILD_V263_LOG
   completion, git freeze check on v1–v262 files.

Split quota: RS tranches v23–v261 used quota 24 for the
360-record RS part (realized train 335 / dev 25); carried
unchanged.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V263_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

Generator: `gen_corpus_v263.py` (adapted from
gen_corpus_v257.py; disclosed adaptations: scope LISP → Multilink,
version v257 → v263 throughout, supply v256 → v262,
profile ids P935–P940/P941/P942 → P959–P964 train / P965/P966
holdout, part name rs_lispipv6 → rs_multilinkipv6, profile titles
prefixed "Multilink " (the v257 titles carried, Multilink context
added; rule texts, nouns, predicates and question values unchanged —
the 3 leaves, ranges and vocabulary are identical between the
v256 and v262 supplies), the 3 ipv6 nd/ra source paths'
interface segment LISP → Multilink, finalize base-file set extended
through v262, coverage dir v257cov → v263cov, tranche 254 →
260, RS precedent lists extended through v261, and the finalize
blocker text updated for the v258 Multilink probe (36 candidates,
27 GO / 9 NO-GO; the 3 ipv6 GO classes built in v262) plus the
PCS_PARENT_MUST blocker carried since v235).
The adapted generator is diffed against gen_corpus_v257.py
(normalizing the renamed tokens) before any generation; the
only differences are the intended version/scope/profile changes
above.
Verifiers: `verify_v263_common.py`, `verify_v263_holdout.py`,
`verify_v263_rs.py` (adapted from the v257 verifiers, same token
changes; part name updated).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson
  library → PM-only. The same absence holds for the
  modules/classes documented in v61/v65/v72/v76/v78/v80/v84/
  v86/v88/v90/v92/v93 and the 9 NO-GO classes of the v258
  probe. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST** (v235): Port-channel-subinterface ground
  stays blocked under the chain-only method, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v263

With v263 the Multilink ipv6 ground has full IV/SR/TE/RS depth
and the whole Multilink tree is complete on the v258 probe map
(interface-native v258/v259, ip v260/v261, ipv6 v262/v263).
What remains: the other remaining non-reserved single-level
interface list types (Vif, overlay and smaller types, same
method), cross-family compositions, or a planned
companion-state methodology extension for the
Port-channel-subinterface ground. This tranche launches NO
training; v263 records land in later snapshots.
