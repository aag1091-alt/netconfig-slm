# Corpus v113 plan — DEPTH tranche 110 (RS, ipv6-under-TenGigabitEthernet profiles)

Status: written 2026-12-06 BEFORE any v113 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v112 supplied IV/SR/TE depth over
the 11 ipv6-under-TenGigabitEthernet GO classes deferred in v104 and
explicitly deferred RS to this tranche (the v110→v111 pattern).
This tranche supplies that RS: hand-authored deployment profiles
embedded in the prompt, each rule a simple declarative predicate over
one v112-ground range leaf, 15 questions per rule, verdicts computed
by the predicate in the generator and re-evaluated independently by
fresh checker code that parses the rule text and the tested value
back out of the prompt. RS records carry `validation: {tool: none}` —
no yangson arbitration applies to profile rules (v23/v25/v27/v29/
v31/v33/v36/v38/v40/v42/v44/v46/v48/v50/v54/v56/v58/v60/v62/v64/v66/
v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/v91/v94/v96/v99/v101/
v103/v105/v107/v109/v111 precedent); the base schema facts (ranges)
come from pyang only, via `gen_corpus_v4.wide_facts` / the v112
generator's `classes()` table, and every rule's source path is a real
constrained fact in that supply (re-verified 2026-12-06, §1 — the
v112 derivation confirmed exactly 11 classes, 9 range / 2
enumeration, all chosen paths present, ranges identical to the v103
GigabitEthernet values after list-type normalization, every class
must/when-free by the v112 class filter). Supply note: the v112 GO
set carries **9 range classes** (the other 2 GO classes are
enumerations, which are NOT RS targets — numeric predicates only,
the v38/v40/v75/v81/v85/v87/v89/v94/v96/v99/v101/v103 convention).
9 distinct leaves cannot fill the 24 train rule slots of the
standard 6-profile × 4-rule train shape with leaf-disjoint profiles,
so this tranche follows the v83/v103 small-supply pattern, disclosed
here rather than padded: every profile targets at least four
DISTINCT leaves and no profile reuses the same leaf in two of its
rules (the v23 guard, held in full); leaves are reused ACROSS
profiles, each reuse with a DIFFERENT predicate (and different
thresholds / question values) from every other rule touching the
same leaf. Train rules touch 25 leaf-slots over the 9 distinct range
leaves (the P372 pair counts two slots); seven leaves appear three
times and two (retransmit-interval, transmit-delay) twice. Holdout
profiles re-predicate train leaves with different predicates,
thresholds and question values (the v23 precedent), so holdout
prompts are disjoint from train prompts by construction as well as
by the zero-overlap gate. No Codex gate. Corpus v1–v112 files are
FROZEN. All v113 work lands as new files: `gen_corpus_v113.py`,
`corpus/parts_v113/`, `corpus/train_v113_additions.jsonl`,
`corpus/dev_v113_additions.jsonl`, `corpus/holdout_v113.jsonl`,
`corpus/BUILD_V113_LOG.md`, `corpus/manifest_v113_addendum.json`,
`verify_v113_rs.py`, `verify_v113_holdout.py`,
`verify_v113_common.py`.

Baseline (verified 2026-12-06 by manifest accounting in
BUILD_V112_LOG): corpus total **125,079 train**, dev (incl. base)
6,296, holdouts total 16,969. Coverage after v112 (strict,
v3_coverage.py): **75,125 raw / 39,775 normalized** of 154,052 /
68,248 eligible (goal 77,026 raw = 50%; 75,125 = 97.5% of the goal).
This is a DEPTH tranche over leaves already evidenced in v112, so
coverage is expected to stay flat — the gain is RS depth, reported
as such.

## 1. Source paths (pyang facts, re-verified 2026-12-06)

All 9 range classes of the v112 `classes()` table (derived
2026-12-06 with the repo venv python: exactly 11 classes, 9
range / 2 enumeration — matching the v112 plan §1 probe counts;
every path present in transparent form, type/range identical to
the v112 yangson-probed values, `must=[]` / `when=[]` on every leaf
by the v112 class filter):

ND / RA (P367/P369/P371/P373 train/holdout):

- `/native/interface/TenGigabitEthernet/ipv6/nd/ra/interval/interval_sec` — uint16 4..65535
- `/native/interface/TenGigabitEthernet/ipv6/nd/ra/specific-route/lifetime` — uint32 0..4294967295

OSPFv3 basic (P367 train):

- `/native/interface/TenGigabitEthernet/ipv6/ospf/cost` — uint16 1..65535
- `/native/interface/TenGigabitEthernet/ipv6/ospf/dead-interval` — uint16 1..65535
- `/native/interface/TenGigabitEthernet/ipv6/ospf/hello-interval` — uint32 1..65535

OSPFv3 packet / priority (P368 train):

- `/native/interface/TenGigabitEthernet/ipv6/ospf/packet-size` — uint32 576..10000
- `/native/interface/TenGigabitEthernet/ipv6/ospf/priority` — uint8 0..255
- `/native/interface/TenGigabitEthernet/ipv6/ospf/retransmit-interval` — uint32 1..65535
- `/native/interface/TenGigabitEthernet/ipv6/ospf/transmit-delay` — uint32 1..65535

NOT RS targets (enumerations, IV/SR/TE depth only in v112, per the
numeric-predicates-only convention): nd/ra/specific-route
preference {High, Medium, Low}, ospf database-filter/all {out}
(also choice-ancestor, IV only).

Predicate vocabulary (v38/v40/v42/v44/v68/v70/v73/v75/v81/v83/v103
style): cap, floor, multiple, exactly, and one pair comparison per
profile at most ("X must be below Y", both values in the question;
pair nouns carry no standalone digits). Every tested value lies
inside the leaf's base schema range — the profile is always the
stricter constraint. Rule predicates, thresholds and question values
are carried from v103 unchanged (the ranges are identical); only the
interface list type in the paths and the profile ids change, so no
prompt can collide with a v103 record (gated by the dedupe check
against every earlier file, as always).

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P365/P366 v111 holdout;
v112 authored no RS profiles). v113 train = **P367–P372**; v113
holdout = **P373/P374** (reserved — never in any train/dev record;
the generator asserts this). Train profiles (4 rules × 15 = 60
each, 360 total):

- **P367 ipv6 nd and ospf basic standard**: (1) ipv6 nd ra
  interval cap 3600; (2) ipv6 ospf cost floor 100; (3) ipv6 ospf
  dead-interval multiple of 10; (4) ipv6 ospf hello-interval
  exactly 30.
- **P368 ipv6 ospf packet and priority standard**: (1) ipv6 ospf
  packet-size cap 9000; (2) ipv6 ospf priority floor 10; (3) ipv6
  ospf retransmit-interval multiple of 5; (4) ipv6 ospf
  transmit-delay exactly 5.
- **P369 ipv6 ra standard**: (1) ipv6 nd ra specific-route
  lifetime cap 86400; (2) ipv6 nd ra interval floor 60; (3) ipv6
  ospf cost multiple of 10; (4) ipv6 ospf priority exactly 100.
- **P370 ipv6 ospf interval standard**: (1) ipv6 ospf
  dead-interval cap 120; (2) ipv6 ospf hello-interval floor 10;
  (3) ipv6 ospf transmit-delay multiple of 2; (4) ipv6 ospf
  packet-size exactly 1500.
- **P371 ipv6 ospf priority and cost standard**: (1) ipv6 ospf
  priority cap 200; (2) ipv6 ospf retransmit-interval floor 5;
  (3) ipv6 nd ra specific-route lifetime multiple of 1000;
  (4) ipv6 nd ra interval exactly 600.
- **P372 ipv6 relation standard**: (1) pair — ipv6 ospf
  hello-interval must be below ipv6 ospf dead-interval; (2) ipv6
  ospf packet-size floor 1000; (3) ipv6 ospf cost exactly 500;
  (4) ipv6 nd ra specific-route lifetime floor 1000.

Holdout profiles (4 rules × 15 = 60 each, 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold — the v23 precedent):

- **P373 ipv6 holdout standard**: (1) ipv6 nd ra interval multiple
  of 15; (2) ipv6 ospf dead-interval floor 40; (3) ipv6 ospf
  priority multiple of 5; (4) ipv6 nd ra specific-route lifetime
  exactly 3600.
- **P374 ipv6 holdout relation standard**: (1) pair — ipv6 ospf
  transmit-delay must be below ipv6 ospf retransmit-interval;
  (2) ipv6 ospf hello-interval cap 60; (3) ipv6 ospf packet-size
  multiple of 8; (4) ipv6 ospf cost floor 1000.

Leaf accounting: train rules touch 25 leaf-slots over the 9
distinct range leaves (the P372 pair counts two slots); interval,
lifetime, cost, dead-interval, hello-interval, packet-size and
priority appear three times each, retransmit-interval and
transmit-delay twice, each time with a different predicate;
holdout rules touch 9 further leaf-slots over 8 leaves (all but
transmit-delay as a standalone — it appears in the P374 pair),
each with a different predicate and threshold from its train
rules. Within-profile leaf-disjointness holds for all eight
profiles (P367–P371 4 distinct each, P372 5 counting the pair's
two leaves, P373 4, P374 5 counting the pair's two leaves).

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v113** — RS from P373/P374 only, split `held_out_v113`,
   zero prompt overlap against every v1–v112 file, gated
   in-generator.
2. **RS ipv6-TenGig** — profiles P367–P372.
3. **Finalize** — additions assembly, manifest_v113_addendum with
   strict coverage before/after, BUILD_V113_LOG completion, git
   freeze check on v1–v112 files.

Split quota: RS tranches v23–v111 used quota 24 for the 360-record
RS part (realized train 335 / dev 25); carried unchanged.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V113_LOG.md entry → commit, direct
to main. No "Co-Authored-By: Muse" trailer. Publishing: push to
origin + coverage Pages refresh is authorized (Avinash, 2026-12-02);
the slm.aag1091.com public-log clone is NOT touched in this tranche.
Hugging Face publishing still waits.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for the modules/classes
  documented in v61/v65/v72/v76/v78/v80/v84/v86/v88/v90/v92/v93
  and the 63 NO-GO TenGigabitEthernet classes of the v104 plan §1.
  Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v113

With v113 the ipv6-under-TenGigabitEthernet subtree has full
IV/SR/TE/RS depth over the v112 probe map (RS over all 9 range
leaves; the 2 enumeration classes keep their v112 IV/SR/TE depth
only), and with it every protocol subtree deferred in v104
(ospfv3, isis, ip, ipv6 under TenGigabitEthernet) is complete.
What remains: the other interface list types, cross-family
compositions tranche 2+, or the held B1 library extension.
Training stays held until Avinash says run it in chat (the
candidate-v98 Tinker run launched at his word is separate work,
observed and left untouched by this job).
