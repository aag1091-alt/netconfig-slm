# Corpus v123 plan — DEPTH tranche 120 (RS, ipv6-under-FortyGigabitEthernet profiles)

Status: written 2026-12-06 BEFORE any v123 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v122 supplied IV/SR/TE depth over
the 11 ipv6-under-FortyGigabitEthernet GO classes deferred in v114 and
explicitly deferred RS to this tranche (the v120→v121 pattern).
This tranche supplies that RS: hand-authored deployment profiles
embedded in the prompt, each rule a simple declarative predicate over
one v122-ground range leaf, 15 questions per rule, verdicts computed
by the predicate in the generator and re-evaluated independently by
fresh checker code that parses the rule text and the tested value
back out of the prompt. RS records carry `validation: {tool: none}` —
no yangson arbitration applies to profile rules (v23/v25/v27/v29/
v31/v33/v36/v38/v40/v42/v44/v46/v48/v50/v54/v56/v58/v60/v62/v64/v66/
v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/v91/v94/v96/v99/v101/
v103/v105/v107/v109/v111/v113/v121 precedent); the base schema facts (ranges)
come from pyang only, via `gen_corpus_v4.wide_facts` / the v122
generator's `classes()` table, and every rule's source path is a real
constrained fact in that supply (re-verified 2026-12-06, §1 — the
v122 derivation confirmed exactly 11 classes, 9 range / 2
enumeration, all chosen paths present, ranges identical to the v113
TenGigabitEthernet values after list-type normalization, every class
must/when-free by the v122 class filter). Supply note: the v122 GO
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
leaves (the P412 pair counts two slots); seven leaves appear three
times and two (retransmit-interval, transmit-delay) twice. Holdout
profiles re-predicate train leaves with different predicates,
thresholds and question values (the v23 precedent), so holdout
prompts are disjoint from train prompts by construction as well as
by the zero-overlap gate. No Codex gate. Corpus v1–v122 files are
FROZEN. All v123 work lands as new files: `gen_corpus_v123.py`,
`corpus/parts_v123/`, `corpus/train_v123_additions.jsonl`,
`corpus/dev_v123_additions.jsonl`, `corpus/holdout_v123.jsonl`,
`corpus/BUILD_V123_LOG.md`, `corpus/manifest_v123_addendum.json`,
`verify_v123_rs.py`, `verify_v123_holdout.py`,
`verify_v123_common.py`.

Baseline (verified 2026-12-06 by line count / manifest
accounting): corpus total **130,564 train**, dev (incl. base)
6,685, holdouts total 18,573. Coverage after v122 (strict,
v3_coverage.py): **75,132 raw / 39,775 normalized** of 154,052 /
68,248 eligible (goal 77,026 raw = 50%; 75,132 = 97.5% of the goal).
This is a DEPTH tranche over leaves already evidenced in v122, so
coverage is expected to stay flat — the gain is RS depth, reported
as such.

## 1. Source paths (pyang facts, re-verified 2026-12-06)

All 9 range classes of the v122 `classes()` table (derived
2026-12-06 with the repo venv python: exactly 11 classes, 9
range / 2 enumeration — matching the v122 plan §1 probe counts;
every path present in transparent form, type/range identical to
the v122 yangson-probed values, `must=[]` / `when=[]` on every leaf
by the v122 class filter):

ND / RA (P407/P409/P411/P413 train/holdout):

- `/native/interface/FortyGigabitEthernet/ipv6/nd/ra/interval/interval_sec` — uint16 4..65535
- `/native/interface/FortyGigabitEthernet/ipv6/nd/ra/specific-route/lifetime` — uint32 0..4294967295

OSPFv3 basic (P407 train):

- `/native/interface/FortyGigabitEthernet/ipv6/ospf/cost` — uint16 1..65535
- `/native/interface/FortyGigabitEthernet/ipv6/ospf/dead-interval` — uint16 1..65535
- `/native/interface/FortyGigabitEthernet/ipv6/ospf/hello-interval` — uint32 1..65535

OSPFv3 packet / priority (P408 train):

- `/native/interface/FortyGigabitEthernet/ipv6/ospf/packet-size` — uint32 576..10000
- `/native/interface/FortyGigabitEthernet/ipv6/ospf/priority` — uint8 0..255
- `/native/interface/FortyGigabitEthernet/ipv6/ospf/retransmit-interval` — uint32 1..65535
- `/native/interface/FortyGigabitEthernet/ipv6/ospf/transmit-delay` — uint32 1..65535

NOT RS targets (enumerations, IV/SR/TE depth only in v122, per the
numeric-predicates-only convention): nd/ra/specific-route
preference {High, Medium, Low}, ospf database-filter/all {out}
(also choice-ancestor, IV only).

Predicate vocabulary (v38/v40/v42/v44/v68/v70/v73/v75/v81/v83/v103
style): cap, floor, multiple, exactly, and one pair comparison per
profile at most ("X must be below Y", both values in the question;
pair nouns carry no standalone digits). Every tested value lies
inside the leaf's base schema range — the profile is always the
stricter constraint. Rule predicates, thresholds and question values
are carried from v113 unchanged (the ranges are identical); only the
interface list type in the paths and the profile ids change, so no
prompt can collide with a v113 record (gated by the dedupe check
against every earlier file, as always).

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P405/P406 v121 holdout;
v122 authored no RS profiles). v123 train = **P407–P412**; v123
holdout = **P413/P414** (reserved — never in any train/dev record;
the generator asserts this). Train profiles (4 rules × 15 = 60
each, 360 total):

- **P407 ipv6 nd and ospf basic standard**: (1) ipv6 nd ra
  interval cap 3600; (2) ipv6 ospf cost floor 100; (3) ipv6 ospf
  dead-interval multiple of 10; (4) ipv6 ospf hello-interval
  exactly 30.
- **P408 ipv6 ospf packet and priority standard**: (1) ipv6 ospf
  packet-size cap 9000; (2) ipv6 ospf priority floor 10; (3) ipv6
  ospf retransmit-interval multiple of 5; (4) ipv6 ospf
  transmit-delay exactly 5.
- **P409 ipv6 ra standard**: (1) ipv6 nd ra specific-route
  lifetime cap 86400; (2) ipv6 nd ra interval floor 60; (3) ipv6
  ospf cost multiple of 10; (4) ipv6 ospf priority exactly 100.
- **P410 ipv6 ospf interval standard**: (1) ipv6 ospf
  dead-interval cap 120; (2) ipv6 ospf hello-interval floor 10;
  (3) ipv6 ospf transmit-delay multiple of 2; (4) ipv6 ospf
  packet-size exactly 1500.
- **P411 ipv6 ospf priority and cost standard**: (1) ipv6 ospf
  priority cap 200; (2) ipv6 ospf retransmit-interval floor 5;
  (3) ipv6 nd ra specific-route lifetime multiple of 1000;
  (4) ipv6 nd ra interval exactly 600.
- **P412 ipv6 relation standard**: (1) pair — ipv6 ospf
  hello-interval must be below ipv6 ospf dead-interval; (2) ipv6
  ospf packet-size floor 1000; (3) ipv6 ospf cost exactly 500;
  (4) ipv6 nd ra specific-route lifetime floor 1000.

Holdout profiles (4 rules × 15 = 60 each, 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold — the v23 precedent):

- **P413 ipv6 holdout standard**: (1) ipv6 nd ra interval multiple
  of 15; (2) ipv6 ospf dead-interval floor 40; (3) ipv6 ospf
  priority multiple of 5; (4) ipv6 nd ra specific-route lifetime
  exactly 3600.
- **P414 ipv6 holdout relation standard**: (1) pair — ipv6 ospf
  transmit-delay must be below ipv6 ospf retransmit-interval;
  (2) ipv6 ospf hello-interval cap 60; (3) ipv6 ospf packet-size
  multiple of 8; (4) ipv6 ospf cost floor 1000.

Leaf accounting: train rules touch 25 leaf-slots over the 9
distinct range leaves (the P412 pair counts two slots); interval,
lifetime, cost, dead-interval, hello-interval, packet-size and
priority appear three times each, retransmit-interval and
transmit-delay twice, each time with a different predicate;
holdout rules touch 9 further leaf-slots over 8 leaves (all but
transmit-delay as a standalone — it appears in the P414 pair),
each with a different predicate and threshold from its train
rules. Within-profile leaf-disjointness holds for all eight
profiles (P407–P411 4 distinct each, P412 5 counting the pair's
two leaves, P413 4, P414 5 counting the pair's two leaves).

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v123** — RS from P413/P414 only, split `held_out_v123`,
   zero prompt overlap against every v1–v122 file, gated
   in-generator.
2. **RS ipv6-FortyGig** — profiles P407–P412.
3. **Finalize** — additions assembly, manifest_v123_addendum with
   strict coverage before/after, BUILD_V123_LOG.md completion, git
   freeze check on v1–v122 files.

Split quota: RS tranches v23–v121 used quota 24 for the 360-record
RS part (realized train 335 / dev 25); carried unchanged.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V123_LOG.md entry → commit, direct
to main. No "Co-Authored-By: Muse" trailer. Publishing: push to
origin + coverage Pages refresh is authorized (Avinash, 2026-12-02);
the slm.aag1091.com public-log clone is NOT touched in this tranche.
Hugging Face publishing still waits.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for the modules/classes
  documented in v61/v65/v72/v76/v78/v80/v84/v86/v88/v90/v92/v93
  and the 63 NO-GO FortyGigabitEthernet classes of the v114 plan §1.
  Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v123

With v123 the ipv6-under-FortyGigabitEthernet subtree has full
IV/SR/TE/RS depth over the v122 probe map (RS over all 9 range
leaves; the 2 enumeration classes keep their v122 IV/SR/TE depth
only), and with it every protocol subtree deferred in v114
(ospfv3, isis, ip, ipv6 under FortyGigabitEthernet) is complete.
What remains: the other interface list types, cross-family
compositions tranche 2+, or the held B1 library extension.
Training stays held until Avinash says run it in chat (the
candidate-v98 Tinker run launched at his word is separate work,
observed and left untouched by this job).
