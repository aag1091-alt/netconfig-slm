# Corpus v179 plan — DEPTH tranche 176 (RS, Dialer profiles)

Status: written 2026-12-09 BEFORE any v179 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v178 supplied IV depth over
the 6 interface-native GO classes of the v178 fresh probe over the
Dialer tree (SR/TE empty by construction — every in-scope class is
a choice-ancestor leaf) and explicitly deferred RS to this tranche
(the v176→v177 pattern). This tranche supplies that RS: hand-authored
deployment profiles embedded in the prompt, each rule a simple
declarative predicate over one v178-ground range leaf, 15 questions
per rule, verdicts computed by the predicate in the generator and
re-evaluated independently by fresh checker code that parses the
rule text and the tested value back out of the prompt. RS records
carry `validation: {tool: none}` — no yangson arbitration applies
to profile rules (v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46/
v48/v50/v54/v56/v58/v60/v62/v64/v66/v68/v70/v73/v75/v77/v79/v81/
v83/v85/v87/v89/v91/v94/v96/v99/v101/v103/v105/v107/v109/v111/
v113/v115/v117/v119/v121/v123/v125/v127/v129/v131/v133/v135/v137/
v139/v141/v143/v145/v147/v149/v151/v153/v155/v157/v159/v161/v163/
v165/v167/v169/v171/v173/v175/v177 precedent); the base schema facts
(ranges) come from pyang only, via `gen_corpus_v4.wide_facts` /
the v178 generator's `classes()` table, and every rule's source
path is a real constrained fact in that supply (re-verified
2026-12-09, §1 — the v178 derivation re-run this run: exactly 6
classes, 6 range / 0 enumeration; all 6 chosen paths present,
ranges identical to the v178 §1 values, every class must/when-free
by the v178 class filter).
Supply note: the v178 in-scope GO set carries **6 range classes**
(the other 131 GO classes are the deferred protocol-subtree classes
— ospfv3 103, ip 17, ipv6 11 — which are NOT RS targets in this
tranche and keep their deferred status; the 20 NO-GO classes stay
excluded). With only 6 range leaves in scope, the standard
6-profile × 4-rule train shape necessarily reuses leaves ACROSS
profiles — the v23 precedent, whose 6 train profiles were authored
over 7 leaves (6 range + 1 enumeration) with every leaf re-touched
across profiles, each time with a DIFFERENT predicate (different
predicate kind, or the same kind at a different threshold). That
rule is held in full here: train rules touch 26 leaf-slots over
the 6 distinct range leaves (the two pair rules count two slots
each); every leaf appears 4–5 times across the train profiles and
no two rules touching the same leaf share a predicate+threshold;
no profile reuses the same leaf in two of its standalone rules
(the v23 guard, held in full — the pair rules' two leaves are
distinct from each other and from the profile's other rules).
Holdout profiles re-predicate train leaves with different
predicates, thresholds and question values (the v23 precedent),
so holdout prompts are disjoint from train prompts by
construction as well as by the zero-overlap gate. No Codex gate.
Corpus v1–v178 files are FROZEN. All v179 work lands as new
files: `gen_corpus_v179.py`, `corpus/parts_v179/`,
`corpus/train_v179_additions.jsonl`,
`corpus/dev_v179_additions.jsonl`, `corpus/holdout_v179.jsonl`,
`corpus/BUILD_V179_LOG.md`, `corpus/manifest_v179_addendum.json`,
`verify_v179_rs.py`, `verify_v179_holdout.py`,
`verify_v179_common.py`. This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots.

Baseline (verified 2026-12-09 by line count / manifest
accounting): corpus total **159,736 train**, dev 8,864, holdouts
total 27,169. Coverage after v178 (strict, v3_coverage.py):
**75,154 raw / 39,775 normalized** of 154,052 / 68,248 eligible
(goal 77,026 raw = 50%; 75,154 = 97.5% of the goal).
This is a DEPTH tranche over leaves already evidenced in v178,
so coverage is expected to stay flat — the gain is RS depth,
reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-09)

All 6 RS-targeted range classes of the v178 `classes()` table
(derived 2026-12-09 with the repo venv python by running the
v178 generator's `classes()` derivation: exactly 6 classes, 6
range / 0 enumeration — matching the v178 plan §1 in-scope
counts; every path present in transparent form, type/range
identical to the v178 §1 values, `must=[]` / `when=[]` on every
leaf by the v178 class filter):

- `/native/interface/Dialer/backup/interface/CEM-ACR` — uint8 0..255
- `/native/interface/Dialer/backup/interface/Loopback` — uint32 0..2147483647
- `/native/interface/Dialer/backup/interface/MFR` — uint32 0..2147483647
- `/native/interface/Dialer/uplink-extension/interface/CEM-ACR` — uint8 0..255
- `/native/interface/Dialer/uplink-extension/interface/Loopback` — uint32 0..2147483647
- `/native/interface/Dialer/uplink-extension/interface/MFR` — uint32 0..2147483647

NOT RS targets: the 131 deferred protocol-subtree GO classes
(ospfv3 / ip / ipv6 — they keep their deferred status for their
own later tranches, the v93/v178 pattern) and the 20 NO-GO
classes of the v178 plan §1, excluded at plan time there.

Predicate vocabulary (v38/v40/v42/v44/v68/v70/v73/v75/v81/v83/
v103/v113/v163/v177 style): cap, floor, multiple, exactly, and one
pair comparison per profile at most ("X must be below Y", both
values in the question; pair nouns carry no standalone digits).
Every tested value lies inside the leaf's base schema range —
the profile is always the stricter constraint.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P621/P622 v175
holdout, P623–P628 v177 train, P629/P630 v177 holdout; v178
authored no RS profiles). v179 train =
**P631–P636**; v179 holdout = **P637/P638** (reserved — never in
any train/dev record; the generator asserts this). Train
profiles (4 rules × 15 = 60 each, 360 total):

- **P631 dialer backup standard**: (1) backup interface
  CEM-ACR cap 200; (2) backup interface Loopback floor 100;
  (3) backup interface MFR multiple of 5; (4) uplink-extension
  interface CEM-ACR exactly 100.
- **P632 dialer uplink standard**: (1) uplink-extension
  interface CEM-ACR cap 200; (2) uplink-extension interface
  Loopback floor 100; (3) uplink-extension interface MFR
  multiple of 5; (4) backup interface CEM-ACR exactly 50.
- **P633 dialer loopback standard**: (1) backup interface
  Loopback cap 1000000; (2) uplink-extension interface Loopback
  multiple of 10; (3) backup interface CEM-ACR floor 10;
  (4) uplink-extension interface MFR exactly 1000.
- **P634 dialer mfr standard**: (1) backup interface MFR cap
  500000; (2) uplink-extension interface MFR floor 1000;
  (3) uplink-extension interface CEM-ACR multiple of 5;
  (4) uplink-extension interface Loopback exactly 5000.
- **P635 dialer relation standard**: (1) pair — backup
  interface CEM-ACR must be below uplink-extension interface
  CEM-ACR; (2) backup interface Loopback multiple of 100;
  (3) uplink-extension interface MFR cap 2000000; (4) backup
  interface MFR exactly 250.
- **P636 dialer strict standard**: (1) pair — backup interface
  Loopback must be below uplink-extension interface Loopback;
  (2) backup interface MFR floor 500; (3) backup interface
  CEM-ACR multiple of 10; (4) uplink-extension interface
  CEM-ACR cap 150.

Holdout profiles (4 rules × 15 = 60 each, 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold — the v23 precedent):

- **P637 dialer holdout standard**: (1) backup interface
  Loopback multiple of 1000; (2) uplink-extension interface
  CEM-ACR floor 50; (3) uplink-extension interface MFR
  multiple of 100; (4) backup interface CEM-ACR exactly 200.
- **P638 dialer holdout relation standard**: (1) pair — backup
  interface MFR must be below uplink-extension interface MFR;
  (2) uplink-extension interface Loopback cap 100000;
  (3) uplink-extension interface CEM-ACR multiple of 10;
  (4) backup interface Loopback exactly 10000.

Leaf accounting: train rules touch 26 leaf-slots over the 6
distinct range leaves (the P635/P636 pairs count two slots
each); backup CEM-ACR and uplink-extension CEM-ACR appear 5
times each, the other four leaves 4 times each, every time with
a different predicate+threshold. Holdout rules touch 9 further
leaf-slots over the 6 leaves (the P638 pair counts two slots),
each with a different predicate and threshold from its train
rules. Within-profile leaf-disjointness holds for all eight
profiles (P631–P634 4 distinct each, P635/P636 5 counting the
pair's two leaves, P637 4, P638 5 counting the pair's two
leaves).

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v179** — RS from P637/P638 only, split
   `held_out_v179`, zero prompt overlap against every v1–v178
   file, gated in-generator.
2. **RS Dialer** — profiles P631–P636 (part `rs_dialer`).
3. **Finalize** — additions assembly, manifest_v179_addendum
   with strict coverage before/after, BUILD_V179_LOG
   completion, git freeze check on v1–v178 files.

Split quota: RS tranches v23–v177 used quota 24 for the
360-record RS part (realized train 335 / dev 25); carried
unchanged.

Every batch: generate → prompt dedupe → independent
verification (fresh checker per batch) → BUILD_V179_LOG.md
entry → commit, direct to main. No "Co-Authored-By: Muse"
trailer. Publishing: push to origin + coverage Pages refresh
is authorized (Avinash, 2026-12-02); the slm.aag1091.com
public-log clone is NOT touched in this tranche. Hugging Face
publishing still waits.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson
  library → PM-only. The same absence holds for the
  modules/classes documented in v61/v65/v72/v76/v78/v80/v84/
  v86/v88/v90/v92/v93/v104/v174/v176 and the 20 NO-GO Dialer
  classes of the v178 plan §1. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v179

With v179 the Dialer interface-native subtrees have full
IV/RS depth over the v178 probe map (RS over all 6 in-scope
range leaves; SR/TE empty by construction in v178). What
remains: the deferred Dialer protocol subtrees (ospfv3 first,
then ip/ipv6 — 131 GO classes), the other non-reserved
interface list types, cross-family compositions tranche 2+,
or the held B1 library extension. Training stays held until
Avinash says run it in chat; v179 records land in later
snapshots.
