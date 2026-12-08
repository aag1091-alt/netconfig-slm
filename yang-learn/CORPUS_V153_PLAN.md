# Corpus v153 plan — DEPTH tranche 150 (RS, ipv6-under-FourHundredGigE profiles)

Status: written 2026-12-08 BEFORE any v153 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v152 supplied IV/SR/TE depth over
the 12 ipv6-under-FourHundredGigE GO classes of the v144 probe
and explicitly deferred RS to this tranche (the v150→v151 /
v148→v149 pattern). This tranche supplies that RS: hand-authored
deployment profiles embedded in the prompt, each rule a simple
declarative predicate over one v152-ground range leaf, 15 questions
per rule, verdicts computed by the predicate in the generator and
re-evaluated independently by fresh checker code that parses the
rule text and the tested value back out of the prompt. RS records
carry `validation: {tool: none}` — no yangson arbitration applies to profile
rules (v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/v48/v50/v54/
v56/v58/v60/v62/v64/v66/v68/v70/v73/v75/v77/v79/v81/v83/v85/v87/v89/
v91/v94/v96/v99/v101/v103/v105/v107/v109/v111/v113/v115/v117/v119/
v121/v123/v125/v127/v129/v131/v133/v135/v137/v139/v141/v143/v145/v147/v149/v151 precedent); the base schema facts (ranges)
come from pyang only, via `gen_corpus_v4.wide_facts` / the v152
generator's `classes()` table, and every rule's source path is a real
constrained fact in that supply (re-verified 2026-12-08, §1 — the
v152 derivation re-run this run: exactly 12 classes, 10 range /
2 enumeration, all chosen paths present, ranges as listed in §1,
every class must/when-free by the v152 class filter). Supply note: the v152 GO
set carries **10 range classes** (the other 2 GO classes are enumerations,
which are NOT RS targets — numeric predicates only, the
v38/v40/v75/v81/v85/v87/v89/v94/v96/v99/v101/v103/v143 convention).
10 distinct leaves cannot fill the 24 train rule slots of the
standard 6-profile × 4-rule train shape with leaf-disjoint
profiles, so this tranche follows the v83/v103/v123/v133/v143 small-supply
pattern, disclosed here rather than padded: every profile targets
at least four DISTINCT leaves and no profile reuses the same leaf
in two of its rules (the v23 guard, held in full); leaves are
reused ACROSS profiles, each reuse with a DIFFERENT predicate (and
different thresholds / question values) from every other rule
touching the same leaf. Train rules touch 25 leaf-slots over the
10 distinct range leaves (the P532 pair counts two slots).
Holdout profiles re-predicate train leaves with different
predicates, thresholds and question values (the v23 precedent), so
holdout prompts are disjoint from train prompts by construction as
well as by the zero-overlap gate. **Instance incorporation
(carried from v133 via v143):** the v152 supply carries the same
`ospf/process/instance` range leaf (uint8 0..31) that v133/v143 gave RS
depth under FiftyGigabitEthernet / TwoHundredGigE; the rules targeting it are
carried unchanged — P528 rule (4) (exactly 1), P531 rule (2)
(at least 2) and P533 rule (3) (multiple of 5). Every tested
instance value lies inside 0..31; within-profile leaf-disjointness
is preserved in all three profiles. No Codex gate. Corpus v1–v152
files are FROZEN. All v153 work lands as new files:
`gen_corpus_v153.py`, `corpus/parts_v153/`,
`corpus/train_v153_additions.jsonl`,
`corpus/dev_v153_additions.jsonl`, `corpus/holdout_v153.jsonl`,
`corpus/BUILD_V153_LOG.md`, `corpus/manifest_v153_addendum.json`,
`verify_v153_rs.py`, `verify_v153_holdout.py`,
`verify_v153_common.py`. The full-corpus training run on the
corrected v143 snapshot was launched at Avinash's word on
2026-12-07 and proceeds separately; this tranche launches NO
training, spends $0, and publishes nothing to Hugging Face — its
records land in later snapshots.

Baseline (verified 2026-12-08 by line count / manifest accounting):
corpus total **147,031 train**, dev (incl. base) 7,874, holdouts
total 23,393 (manifest accounting). Coverage after v152 (strict,
v3_coverage.py): **75,134 raw / 39,775 normalized** of 154,052 /
68,248 eligible (goal 77,026 raw = 50%; 75,134 = 97.5% of the
goal). This is a DEPTH tranche over leaves already evidenced in
v152, so coverage is expected to stay flat — the gain is RS depth,
reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-08)

All 10 range classes of the v152 `classes()` table (derived
2026-12-08 with the repo venv python by running the v152
generator's `classes()` derivation: exactly 12 classes, 10
range / 2 enumeration — matching the v152 plan §1 probe counts;
every path present in transparent form, type/range as listed
below, `must=[]` / `when=[]` on every leaf by the v152 class
filter):

ND / RA:

- `/native/interface/FourHundredGigE/ipv6/nd/ra/interval/interval_sec` — uint16 4..65535
- `/native/interface/FourHundredGigE/ipv6/nd/ra/specific-route/lifetime` — uint32 0..4294967295

OSPFv3 basic:

- `/native/interface/FourHundredGigE/ipv6/ospf/cost` — uint16 1..65535
- `/native/interface/FourHundredGigE/ipv6/ospf/dead-interval` — uint16 1..65535
- `/native/interface/FourHundredGigE/ipv6/ospf/hello-interval` — uint32 1..65535

OSPFv3 packet / priority / process:

- `/native/interface/FourHundredGigE/ipv6/ospf/packet-size` — uint32 576..10000
- `/native/interface/FourHundredGigE/ipv6/ospf/priority` — uint8 0..255
- `/native/interface/FourHundredGigE/ipv6/ospf/process/instance` — uint8 0..31 (carried from v133/v143 — present in both supplies)
- `/native/interface/FourHundredGigE/ipv6/ospf/retransmit-interval` — uint32 1..65535
- `/native/interface/FourHundredGigE/ipv6/ospf/transmit-delay` — uint32 1..65535

NOT RS targets (enumerations, IV/SR/TE depth only in v152, per the
numeric-predicates-only convention): nd/ra/specific-route
preference {High, Medium, Low}, ospf database-filter/all {out}
(also choice-ancestor, IV only).

Predicate vocabulary (v38/v40/v42/v44/v68/v70/v73/v75/v81/v83/v103/v133/v143
style): cap, floor, multiple, exactly, and one pair comparison per
profile at most ("X must be below Y", both values in the question;
pair nouns carry no standalone digits). Every tested value lies
inside the leaf's base schema range — the profile is always the
stricter constraint. Rule predicates, thresholds and question
values are carried from v143 unchanged (the ranges are identical);
only the interface list type in the paths and the profile ids
change, so no prompt can collide with a v143 record (gated by the
dedupe check against every earlier file, as always).

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P525/P526 v151
holdout; v152 authored no RS profiles). v153 train = **P527–P532**; v153
holdout = **P533/P534** (reserved — never in any train/dev record;
the generator asserts this). Train profiles (4 rules × 15 = 60
each, 360 total):

- **P527 ipv6 nd and ospf basic standard**: (1) ipv6 nd ra
  interval cap 3600; (2) ipv6 ospf cost floor 100; (3) ipv6 ospf
  dead-interval multiple of 10; (4) ipv6 ospf hello-interval
  exactly 30.
- **P528 ipv6 ospf packet and priority standard**: (1) ipv6 ospf
  packet-size cap 9000; (2) ipv6 ospf priority floor 10; (3) ipv6
  ospf retransmit-interval multiple of 5; (4) ipv6 ospf process
  instance exactly 1. [Instance rule carried from v143 P488.]
- **P529 ipv6 ra standard**: (1) ipv6 nd ra specific-route
  lifetime cap 86400; (2) ipv6 nd ra interval floor 60; (3) ipv6
  ospf cost multiple of 10; (4) ipv6 ospf priority exactly 100.
- **P530 ipv6 ospf interval standard**: (1) ipv6 ospf
  dead-interval cap 120; (2) ipv6 ospf hello-interval floor 10;
  (3) ipv6 ospf transmit-delay multiple of 2; (4) ipv6 ospf
  packet-size exactly 1500.
- **P531 ipv6 ospf priority and cost standard**: (1) ipv6 ospf
  priority cap 200; (2) ipv6 ospf process instance floor 2;
  (3) ipv6 nd ra specific-route lifetime multiple of 1000;
  (4) ipv6 nd ra interval exactly 600. [Instance rule carried
  from v143 P491.]
- **P532 ipv6 relation standard**: (1) pair — ipv6 ospf
  hello-interval must be below ipv6 ospf dead-interval; (2) ipv6
  ospf packet-size floor 1000; (3) ipv6 ospf cost exactly 500;
  (4) ipv6 nd ra specific-route lifetime floor 1000.

Holdout profiles (4 rules × 15 = 60 each, 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold — the v23 precedent):

- **P533 ipv6 holdout standard**: (1) ipv6 nd ra interval multiple
  of 15; (2) ipv6 ospf dead-interval floor 40; (3) ipv6 ospf
  process instance multiple of 5; (4) ipv6 nd ra specific-route
  lifetime exactly 3600. [Instance rule carried from v143 P493.]
- **P534 ipv6 holdout relation standard**: (1) pair — ipv6 ospf
  transmit-delay must be below ipv6 ospf retransmit-interval;
  (2) ipv6 ospf hello-interval cap 60; (3) ipv6 ospf packet-size
  multiple of 8; (4) ipv6 ospf cost floor 1000.

Leaf accounting: train rules touch 25 leaf-slots over the 10
distinct range leaves (the P532 pair counts two slots); interval,
lifetime, cost, dead-interval, hello-interval, packet-size and
priority appear three times each, process/instance twice, and
retransmit-interval and transmit-delay once each, each time with a
different predicate; holdout rules touch 9 further leaf-slots over
9 leaves (all but priority), each with a different predicate and
threshold from its train rules. Within-profile leaf-disjointness
holds for all eight profiles (P527–P531 4 distinct each, P532 5
counting the pair's two leaves, P533 4, P534 5 counting the pair's
two leaves).

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v153** — RS from P533/P534 only, split `held_out_v153`,
   zero prompt overlap against every v1–v152 file, gated
   in-generator.
2. **RS ipv6-FourHundredGigE** — profiles P527–P532 (part `rs_400ipv6`).
3. **Finalize** — additions assembly, manifest_v153_addendum with
   strict coverage before/after, BUILD_V153_LOG.md completion, git
   freeze check on v1–v152 files.

Split quota: RS tranches v23–v151 used quota 24 for the 360-record
RS part (realized train 335 / dev 25); carried unchanged.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V153_LOG.md entry → commit, direct
to main. No "Co-Authored-By: Muse" trailer. Publishing: push to
origin + coverage Pages refresh is authorized (Avinash, 2026-12-02);
the slm.aag1091.com public-log clone is NOT touched in this tranche.
Hugging Face publishing still waits.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for the modules/classes
  documented in v61/v65/v72/v76/v78/v80/v84/v86/v88/v90/v92/v93/v104
  and the 61 NO-GO FourHundredGigE classes of the v144 plan §1.
  Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v153

With v153 the ipv6-under-FourHundredGigE subtree has full
IV/SR/TE/RS depth over the v144 probe map (RS over all 10 range
leaves; the 2 enumeration classes keep their v152 IV/SR/TE depth
only), and with it every protocol subtree deferred in v144
(ospfv3, isis, ip, ipv6 under FourHundredGigE) is complete, and the
FourHundredGigE interface-type map is at full depth. What remains:
the other interface list types, cross-family compositions
tranche 2+, or the held B1 library extension. Training stays held
until Avinash says run it in chat (the separately launched v143
full-corpus run proceeds on its own; v153 records land in later
snapshots).
