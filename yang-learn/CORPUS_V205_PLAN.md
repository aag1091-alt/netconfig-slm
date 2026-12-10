# Corpus v205 plan — DEPTH tranche 202 (RS, ipv6-under-Tunnel profiles)

Status: written 2026-12-10 BEFORE any v205 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v204 supplied IV/SR/TE depth over
the 11 ipv6-under-Tunnel GO classes of the v196 probe
and explicitly deferred RS to this tranche (the v202→v203 pattern).
This tranche supplies that RS: hand-authored deployment profiles embedded in the prompt, each rule a simple
declarative predicate over one v204-ground range leaf, 15 questions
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
v201/v203 precedent); the
base schema facts (ranges) come from pyang only, via
`gen_corpus_v4.wide_facts` / the v204 generator's `classes()` table,
and every rule's source path is a real constrained fact in that
supply (re-verified 2026-12-10, §1 — the v204 derivation re-run this
run: exactly 11 classes, 9 range / 2 enumeration; all 9 chosen
paths present in the v204 classes() table AND in the v204 train/dev/
holdout records, ranges identical to the v204 §1 values, every class
must/when-free by the v204 class filter; derive_v205.py +
derive_out.txt in hidden_files/v205probe/).
Supply note: the v204 GO set carries **9 range classes** (the other 2 GO classes are
enumerations), so the standard 6-profile × 4-rule train shape cannot be filled leaf-disjointly; this tranche follows the
v83/v103 small-supply pattern, disclosed here rather than padded: every
profile targets at least four DISTINCT leaves and no profile reuses
the same leaf in two of its rules (the v23 guard, held in full);
leaves are reused ACROSS profiles, each reuse with a DIFFERENT
predicate (and different thresholds / question values) from every
other rule touching the same leaf. The profile definitions are the
v103 ipv6 profile definitions carried over unchanged except for the
profile ids and the Tunnel source paths — the 9 leaves, their ranges
and the predicate vocabulary are identical between the
ipv6-under-GigabitEthernet (v102/v103) and ipv6-under-Tunnel
(v204) supplies, verified in §1. Train rules touch 25 leaf-slots over 9 distinct
range leaves (the P740 pair counts two slots). Holdout profiles re-predicate train leaves
with different predicates, thresholds and question values (the v23
precedent), so holdout prompts are disjoint from train prompts by
construction as well as by the zero-overlap gate. No Codex gate.
Corpus v1–v204 files are FROZEN. All v205 work lands as new files:
`gen_corpus_v205.py`, `corpus/parts_v205/`,
`corpus/train_v205_additions.jsonl`,
`corpus/dev_v205_additions.jsonl`, `corpus/holdout_v205.jsonl`,
`corpus/BUILD_V205_LOG.md`, `corpus/manifest_v205_addendum.json`,
`verify_v205_rs.py`, `verify_v205_holdout.py`,
`verify_v205_common.py`. This tranche launches NO
training, spends $0, and publishes nothing to Hugging Face — its
records land in later snapshots.

Baseline (verified 2026-12-10 by line count / manifest accounting):
corpus total **172,224 train**, dev 9,911, holdouts
total 30,885. Coverage after v204 (strict, v3_coverage.py):
**75,175 raw / 39,775 normalized** of 154,052 / 68,248 eligible
(goal 77,026 raw = 50%; 75,175 = 97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v204, so
coverage is expected to stay flat — the gain is RS depth, reported
as such.

## 1. Source paths (pyang facts, re-verified 2026-12-10)

All 9 range classes of the v204 `classes()` table
(the v204 plan §1 derivation: exactly 11 classes, 9
range / 2 enumeration — matching the v196 probe counts;
every path present in transparent form, type/range identical to
the v204 §1 values, `must=[]` / `when=[]` on every leaf by the v204
class filter):

ND / RA:

- `/native/interface/Tunnel/ipv6/nd/ra/interval/interval_sec` — uint16 4..65535
- `/native/interface/Tunnel/ipv6/nd/ra/specific-route/lifetime` — uint32 0..4294967295

OSPFv3:

- `/native/interface/Tunnel/ipv6/ospf/cost` — uint16 1..65535
- `/native/interface/Tunnel/ipv6/ospf/dead-interval` — uint16 1..65535
- `/native/interface/Tunnel/ipv6/ospf/hello-interval` — uint32 1..65535
- `/native/interface/Tunnel/ipv6/ospf/packet-size` — uint32 576..10000
- `/native/interface/Tunnel/ipv6/ospf/priority` — uint8 0..255
- `/native/interface/Tunnel/ipv6/ospf/retransmit-interval` — uint32 1..65535
- `/native/interface/Tunnel/ipv6/ospf/transmit-delay` — uint32 1..65535

NOT RS targets (enumerations, IV/SR/TE depth only in v204, per the
numeric-predicates-only convention): nd/ra/specific-route
preference {High, Medium, Low}, ospf database-filter/all {out}
(also choice-ancestor, IV only).

Profiles: P735–P740 train (6 profiles × 4 rules × 15 questions =
360 records), P741/P742 holdout (2 profiles × 4 rules × 15 = 120
records). Profile ids continue the global sequence (…P733/P734
v203 holdout; v204 authored no RS profiles — verified by a corpus-
wide profile-id scan this run, highest in use = P734). Every profile
targets four DISTINCT leaves (the v23 P32 collision lesson); leaves
are reused across profiles only, each time with a different
predicate (the v83/v103 small-supply pattern). All question values lie inside the
leaf's base schema range, so every verdict is decided by the profile
predicate alone.

Profile definitions (the v103 definitions, renumbered; predicates
and question values unchanged):

- **P735 ipv6 nd and ospf basic standard**: (1) ipv6 nd ra
  interval cap 3600; (2) ipv6 ospf cost floor 100; (3) ipv6 ospf
  dead-interval multiple of 10; (4) ipv6 ospf hello-interval
  exactly 30.
- **P736 ipv6 ospf packet and priority standard**: (1) ipv6 ospf
  packet-size cap 9000; (2) ipv6 ospf priority floor 10; (3) ipv6
  ospf retransmit-interval multiple of 5; (4) ipv6 ospf
  transmit-delay exactly 5.
- **P737 ipv6 ra standard**: (1) ipv6 nd ra specific-route
  lifetime cap 86400; (2) ipv6 nd ra interval floor 60; (3) ipv6
  ospf cost multiple of 10; (4) ipv6 ospf priority exactly 100.
- **P738 ipv6 ospf interval standard**: (1) ipv6 ospf
  dead-interval cap 120; (2) ipv6 ospf hello-interval floor 10;
  (3) ipv6 ospf transmit-delay multiple of 2; (4) ipv6 ospf
  packet-size exactly 1500.
- **P739 ipv6 ospf priority and cost standard**: (1) ipv6 ospf
  priority cap 200; (2) ipv6 ospf retransmit-interval floor 5;
  (3) ipv6 nd ra specific-route lifetime multiple of 1000;
  (4) ipv6 nd ra interval exactly 600.
- **P740 ipv6 relation standard**: (1) pair — ipv6 ospf
  hello-interval must be below ipv6 ospf dead-interval; (2) ipv6
  ospf packet-size floor 1000; (3) ipv6 ospf cost exactly 500;
  (4) ipv6 nd ra specific-route lifetime floor 1000.

Holdout profiles (4 rules × 15 = 60 each, 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold — the v23 precedent):

- **P741 ipv6 holdout standard**: (1) ipv6 nd ra interval multiple
  of 15; (2) ipv6 ospf dead-interval floor 40; (3) ipv6 ospf
  priority multiple of 5; (4) ipv6 nd ra specific-route lifetime
  exactly 3600.
- **P742 ipv6 holdout relation standard**: (1) pair — ipv6 ospf
  transmit-delay must be below ipv6 ospf retransmit-interval;
  (2) ipv6 ospf hello-interval cap 60; (3) ipv6 ospf packet-size
  multiple of 8; (4) ipv6 ospf cost floor 1000.

Leaf accounting: train rules touch 25 leaf-slots over the 9
distinct range leaves (the P740 pair counts two slots); interval,
lifetime, cost, dead-interval, hello-interval, packet-size and
priority appear three times each, retransmit-interval and
transmit-delay twice, each time with a different predicate;
holdout rules touch 9 further leaf-slots over 8 leaves (all but
transmit-delay as a standalone — it appears in the P742 pair),
each with a different predicate and threshold from its train
rules. Within-profile leaf-disjointness holds for all eight
profiles.

## 2. Reservations (holdout first)

Holdout-v205 is generated BEFORE any train part, from profiles
P741/P742 only (plan §1); their profile ids never appear in
train/dev (asserted in-generator). Reserved holdout pools from
earlier tranches (the 20,220 reserved-list interface facts, the
2,300 reserved-hash non-interface facts) stay holdout-only and are
NOT used here — holdout-v205 reservations are the fresh P741/P742
profile material.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v205** — RS from P741/P742 only, split `held_out_v205`,
   zero prompt overlap against every v1–v204 file, gated
   in-generator.
2. **RS ipv6-Tunnel** — profiles P735–P740 (part `rs_tunnelipv6`).
3. **Finalize** — additions assembly, manifest_v205_addendum with
   strict coverage before/after, BUILD_V205_LOG completion, git
   freeze check on v1–v204 files.

Split quota: RS tranches v23–v203 used quota 24 for the 360-record
RS part (realized train 335 / dev 25); carried unchanged.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V205_LOG.md entry → commit, direct
to main. No "Co-Authored-By: Muse" trailer. Publishing: push to
origin + coverage Pages refresh is authorized (Avinash, 2026-12-02);
the slm.aag1091.com public-log clone is NOT touched in this tranche.
Hugging Face publishing still waits.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for the modules/classes
  documented in v61/v65/v72/v76/v78/v80/v84/v86/v88/v90/v92/v93
  and the 81 NO-GO Tunnel classes of the v196 plan §1
  (the 14 ipv6 ones via NO_GO in v204).
  Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v205

With v205 the ipv6-under-Tunnel subtree has full
IV/SR/TE/RS depth over the v196 probe map (RS over all 9 range
leaves; the 2 enumeration classes keep their v204 IV/SR/TE depth
only), completing all four deferred Tunnel protocol subtrees
(ospfv3 v198/v199, isis v200/v201, ip v202/v203, ipv6 v204/v205).
What remains: the other
non-reserved interface list types,
cross-family compositions tranche 2+, or the held B1 library
extension. This tranche launches NO training; v205 records land
in later snapshots.
