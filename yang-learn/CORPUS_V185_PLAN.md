# Corpus v185 plan — DEPTH tranche 182 (RS, ipv6-under-Dialer profiles)

Status: written 2026-12-09 BEFORE any v185 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v184 supplied IV/SR/TE depth over
the 11 ipv6-under-Dialer GO classes of the v178 probe and explicitly
deferred RS to this tranche (the v182→v183 pattern). This tranche
supplies that RS: hand-authored deployment profiles embedded in the
prompt, each rule a simple declarative predicate over one v184-ground
range leaf, 15 questions per rule, verdicts computed by the predicate
in the generator and re-evaluated independently by fresh checker code
that parses the rule text and the tested value back out of the prompt.
RS records carry `validation: {tool: none}` — no yangson arbitration
applies to profile rules (v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/
v46/v48/v50/v54/v56/v58/v60/v62/v64/v66/v68/v70/v73/v75/v77/v79/v81/
v83/v85/v87/v89/v91/v94/v96/v99/v101/v103/v105/v107/v109/v111/v113/
v115/v117/v119/v121/v123/v125/v127/v129/v131/v133/v135/v137/v139/
v141/v143/v145/v147/v149/v151/v153/v155/v157/v159/v161/v163/v165/
v167/v169/v171/v173/v175/v177/v179/v181/v183 precedent); the base schema
facts (ranges) come from pyang only, via `gen_corpus_v4.wide_facts` /
the v184 generator's `classes()` table, and every rule's source path
is a real constrained fact in that supply (re-verified 2026-12-09,
§1 — the v184 derivation re-run this run: exactly 11 classes, 9
range / 2 enumeration; the 9 range paths all present in the v184
train/dev/holdout records, ranges identical to the v184 §1
values, every class must/when-free by the v184 class filter;
derive_v185.py + derive_out.txt in hidden_files/v185probe/).
Supply note: the v184 GO set carries **9 range classes** (2
enumerations: the specific-route preference, RS-ineligible as a
non-range leaf in this vocabulary, and the choice-ancestor
database-filter/all, IV-only in v184). With only 9 range
leaves in scope, the standard 6-profile × 4-rule train shape
necessarily reuses leaves ACROSS profiles — the v179 precedent,
whose 6 train profiles were authored over 6 leaves with every leaf
re-touched across profiles, each time with a DIFFERENT predicate
(different predicate kind, or the same kind at a different
threshold). That rule is held in full here: all 9 leaves are used
at least twice; train rules touch 25 leaf-slots over the 9 distinct
range leaves (the one pair rule counts two slots); no leaf is
reused within a profile, and no two rules touching the same leaf
share a predicate+threshold. Holdout profiles re-predicate train
leaves with different predicates, thresholds and question values
(the v23 precedent), so holdout prompts are disjoint from train
prompts by construction as well as by the zero-overlap gate. No
Codex gate.
Corpus v1–v184 files are FROZEN. All v185 work lands as new
files: `gen_corpus_v185.py`, `corpus/parts_v185/`,
`corpus/train_v185_additions.jsonl`,
`corpus/dev_v185_additions.jsonl`, `corpus/holdout_v185.jsonl`,
`corpus/BUILD_V185_LOG.md`, `corpus/manifest_v185_addendum.json`,
`verify_v185_rs.py`, `verify_v185_holdout.py`,
`verify_v185_common.py`. This tranche launches NO training, spends
$0, and publishes nothing to Hugging Face — its records land in
later snapshots.

Baseline (verified 2026-12-09 by line count / manifest
accounting): corpus total **162,426 train**, dev 9,103, holdouts
total 27,967. Coverage after v184 (strict, v3_coverage.py):
**75,161 raw / 39,775 normalized** of 154,052 / 68,248 eligible
(goal 77,026 raw = 50%; 75,161 = 97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v184,
so coverage is expected to stay flat — the gain is RS depth,
reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-09)

All 9 range classes of the v184 `classes()` table (derived
2026-12-09 with the repo venv python by running the v184
generator's `classes()` derivation: exactly 11 classes, 9
range / 2 enumeration — matching the v184 plan §1 counts; every
range path present in the v184 records, type/range identical to the
v184 §1 values, `must=[]` / `when=[]` on every leaf by the v184
class filter). All paths under
`/native/interface/Dialer/ipv6/`:

- `nd/ra/interval/interval_sec` — uint16 4..65535
- `nd/ra/specific-route/lifetime` — uint32 0..4294967295
- `ospf/cost` — uint16 1..65535
- `ospf/dead-interval` — uint16 1..65535
- `ospf/hello-interval` — uint32 1..65535
- `ospf/packet-size` — uint32 576..10000
- `ospf/priority` — uint8 0..255
- `ospf/retransmit-interval` — uint32 1..65535
- `ospf/transmit-delay` — uint32 1..65535

Predicate vocabulary (v38/v40/v42/v44/v68/v70/v73/v75/v81/v83/
v103/v113/v163/v177/v179/v183 style): cap, floor, multiple, exactly,
and one pair comparison per profile at most ("X must be below
Y", both values in the question; pair nouns carry no standalone
digits). Every tested value lies inside the leaf's base schema
range — the profile is always the stricter constraint. The
seven ospf leaves are shared with v183's ip-under-Dialer ospf
profiles (identical ranges); their predicate values are carried
from v183 unchanged where the predicate recurs, but every noun
and rule text here carries the `ipv6` qualifier and the profile
ids are new, so no prompt can collide with a v183 record (gated by
the dedupe check against every earlier file, as always). The two
nd/ra leaves (interval_sec, specific-route lifetime) get newly
authored rules in the same vocabulary, with question values
inside their ranges.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P653/P654 v183
holdout; v184 authored no RS profiles). v185 train =
**P655–P660**; v185 holdout = **P661/P662** (reserved — never in
any train/dev record; the generator asserts this). Train
profiles (4 rules × 15 = 60 each, 360 total):

- **P655 ipv6 ospf basic standard**: (1) ipv6 ospf cost cap 10000;
  (2) ipv6 ospf dead-interval multiple of 10; (3) ipv6 ospf
  hello-interval exactly 1000; (4) ipv6 ospf priority cap 200.
- **P656 ipv6 nd and packet standard**: (1) ipv6 nd ra interval
  cap 3600; (2) ipv6 nd specific-route lifetime floor 1000;
  (3) ipv6 ospf cost floor 100; (4) ipv6 ospf packet-size
  multiple of 8.
- **P657 ipv6 timers standard**: (1) ipv6 ospf retransmit-interval
  floor 100; (2) ipv6 ospf transmit-delay multiple of 5;
  (3) ipv6 nd ra interval multiple of 10; (4) ipv6 ospf priority
  multiple of 5.
- **P658 ipv6 relation standard**: (1) pair — ipv6 ospf
  dead-interval must be below ipv6 ospf hello-interval;
  (2) ipv6 nd specific-route lifetime exactly 86400; (3) ipv6 ospf
  packet-size floor 1000; (4) ipv6 ospf cost multiple of 10.
- **P659 ipv6 ospf advanced standard**: (1) ipv6 ospf dead-interval
  floor 100; (2) ipv6 ospf retransmit-interval multiple of 10;
  (3) ipv6 nd ra interval exactly 30; (4) ipv6 ospf transmit-delay
  cap 10000.
- **P660 ipv6 mixed standard**: (1) ipv6 nd specific-route lifetime
  cap 604800; (2) ipv6 ospf hello-interval multiple of 1000;
  (3) ipv6 ospf priority exactly 100; (4) ipv6 ospf packet-size
  exactly 1500.

Holdout profiles (4 rules × 15 = 60 each, 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold — the v23 precedent):

- **P661 ipv6 holdout standard**: (1) ipv6 ospf cost multiple
  of 1000; (2) ipv6 nd ra interval floor 100; (3) ipv6 nd
  specific-route lifetime multiple of 1000; (4) ipv6 ospf priority
  floor 50.
- **P662 ipv6 holdout relation standard**: (1) pair — ipv6 ospf
  retransmit-interval must be below ipv6 ospf transmit-delay;
  (2) ipv6 ospf dead-interval cap 10000; (3) ipv6 ospf
  hello-interval floor 100; (4) ipv6 nd ra interval exactly 60.

Leaf accounting: train rules touch 25 leaf-slots over the 9
distinct range leaves (the P658 pair counts two slots); cost,
dead-interval, hello-interval, priority, packet-size, ra interval
and lifetime appear three times each across train, retransmit-interval
and transmit-delay twice each, every time with a different
predicate+threshold. Holdout rules touch 9 further leaf-slots
over 8 leaves (the P662 pair counts two slots), each with a
different predicate and threshold from its train rules.
Within-profile leaf-disjointness holds for all eight profiles
(P655–P657, P659, P660, P661 4 distinct each, P658 5 counting the
pair's two leaves, P662 5 counting the pair's two leaves).

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v185** — RS from P661/P662 only, split
   `held_out_v185`, zero prompt overlap against every v1–v184
   file, gated in-generator.
2. **RS ipv6-Dialer** — profiles P655–P660 (part `rs_dialeripv6`).
3. **Finalize** — additions assembly, manifest_v185_addendum
   with strict coverage before/after, BUILD_V185_LOG
   completion, git freeze check on v1–v184 files.

Split quota: RS tranches v23–v183 used quota 24 for the
360-record RS part (realized train 335 / dev 25); carried
unchanged.

Every batch: generate → prompt dedupe → independent
verification (fresh checker per batch) → BUILD_V185_LOG.md
entry → commit, direct to main. No "Co-Authored-By: Muse"
trailer. Publishing: push to origin + coverage Pages refresh
is authorized (Avinash, 2026-12-02); the slm.aag1091.com
public-log clone is NOT touched in this tranche. Hugging Face
publishing still waits.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for the modules/classes
  documented in v61/v65/v72/v76/v78/v80/v84/v86/v88/v90/v92/v93/v104/
  v174/v176/v178 and the 20 NO-GO Dialer classes of the v178 plan §1.
  Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v185

With v185 the ipv6-under-Dialer subtree has full IV/SR/TE/RS
depth over the v178 probe map (RS over all 9 range classes), and
with it every Dialer protocol subtree (ospfv3 v180/v181, ip
v182/v183, ipv6 v184/v185) has full depth. What remains: the
other non-reserved interface list types, cross-family
compositions tranche 2+, or the held B1 library extension.
Training stays held until Avinash says run it in chat; v185
records land in later snapshots.
