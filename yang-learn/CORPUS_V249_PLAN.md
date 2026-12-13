# Corpus v249 plan — DEPTH tranche 246 (RS, vmi profiles)

Status: written 2026-12-12 BEFORE any v249 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v248 supplied IV depth over
the 6 interface-native GO classes of the v248 fresh probe over the
vmi tree (SR/TE empty by construction — every in-scope class is
a choice-ancestor leaf) and explicitly deferred RS to this tranche
(the v178→v179 pattern). This tranche supplies that RS: hand-authored
deployment profiles embedded in the prompt, each rule a simple
declarative predicate over one v248-ground range leaf, 15 questions
per rule, verdicts computed by the predicate in the generator and
re-evaluated independently by fresh checker code that parses the
rule text and the tested value back out of the prompt. RS records
carry `validation: {tool: none}` — no yangson arbitration applies
to profile rules (v23–v247 RS precedent); the base schema facts
(ranges) come from pyang only, via `gen_corpus_v4.wide_facts` /
the v248 generator's `classes()` table, and every rule's source
path is a real constrained fact in that supply (re-verified
2026-12-12, §1 — the v248 derivation re-run this run: exactly 6
classes, 6 range / 0 enumeration; all 6 chosen paths present in
the v248 classes() table AND in the v248 train/dev/holdout records,
ranges identical to the §1 values below, every class must/when-free
by the v248 class filter; derive_out.txt in hidden_files/v249probe/).
Supply note: the v248 in-scope GO set carries **6 range classes**
(the other 103 GO classes are the deferred ospfv3-subtree classes
— which are NOT RS targets in this tranche and keep their deferred
status; the 4 NO-GO classes stay excluded). With only 6 range leaves
in scope, the standard 6-profile × 4-rule train shape necessarily
reuses leaves ACROSS profiles — the v179 precedent, whose 6 train
profiles were authored over the identical 6-leaf Dialer shape
(backup/uplink-extension CEM-ACR/Loopback/MFR) with every leaf
re-touched across profiles, each time with a DIFFERENT predicate
(different predicate kind, or the same kind at a different
threshold). That rule is held in full here: train rules touch 26
leaf-slots over the 6 distinct range leaves (the two pair rules
count two slots each); every leaf appears 4–5 times across the
train profiles and no two rules touching the same leaf share a
predicate+threshold; no profile reuses the same leaf in two of its
standalone rules (the v23 guard, held in full — the pair rules' two
leaves are distinct from each other and from the profile's other
rules). Holdout profiles re-predicate train leaves with different
predicates, thresholds and question values (the v23 precedent),
so holdout prompts are disjoint from train prompts by construction
as well as by the zero-overlap gate. No Codex gate.
Corpus v1–v248 files are FROZEN. All v249 work lands as new files:
`gen_corpus_v249.py`, `corpus/parts_v249/`,
`corpus/train_v249_additions.jsonl`,
`corpus/dev_v249_additions.jsonl`, `corpus/holdout_v249.jsonl`,
`corpus/BUILD_V249_LOG.md`, `corpus/manifest_v249_addendum.json`,
`verify_v249_rs.py`, `verify_v249_holdout.py`,
`verify_v249_common.py`. This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots.

Baseline (verified 2026-12-12 by line count / manifest accounting):
corpus total **189,420 train**, dev 11,581, holdouts total 36,185.
Coverage after v248 (strict, v3_coverage.py): **75,189 raw /
39,775 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 75,189 = 97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v248,
so coverage is expected to stay flat — the gain is RS depth,
reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-12)

All 6 RS-targeted range classes of the v248 `classes()` table
(derived 2026-12-12 with the repo venv python by running the
v248 generator's `classes()` derivation: exactly 6 classes, 6
range / 0 enumeration — matching the v248 plan §1 in-scope
counts; every path present in transparent form, type/range
identical to the v248 §1 values, `must=[]` / `when=[]` on every
leaf by the v248 class filter):

- `/native/interface/vmi/backup/interface/CEM-ACR` — uint8 0..255
- `/native/interface/vmi/backup/interface/Loopback` — uint32 0..2147483647
- `/native/interface/vmi/backup/interface/MFR` — uint32 0..2147483647
- `/native/interface/vmi/uplink-extension/interface/CEM-ACR` — uint8 0..255
- `/native/interface/vmi/uplink-extension/interface/Loopback` — uint32 0..2147483647
- `/native/interface/vmi/uplink-extension/interface/MFR` — uint32 0..2147483647

NOT RS targets: the 103 deferred ospfv3-subtree GO classes
(they keep their deferred status for their own later tranches,
the v93/v248 pattern) and the 4 NO-GO classes of the v248 plan
§1, excluded at plan time there.

Predicate vocabulary (v179 style): cap, floor, multiple, exactly,
and one pair comparison per profile at most ("X must be below Y",
both values in the question; pair nouns carry no standalone
digits). Every tested value lies inside the leaf's base schema
range — the profile is always the stricter constraint.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P900 v247 train,
P901/P902 v247 holdout — verified by a corpus-wide profile-id
scan this run, highest in use = P902; v248 authored no RS
profiles). v249 train = **P903–P908**; v249 holdout =
**P909/P910** (reserved — never in any train/dev record; the
generator asserts this). Train profiles (4 rules × 15 = 60
each, 360 total) — the v179 profile shapes carried unchanged,
with vmi nouns:

- **P903 vmi backup standard**: (1) backup interface
  CEM-ACR cap 200; (2) backup interface Loopback floor 100;
  (3) backup interface MFR multiple of 5; (4) uplink-extension
  interface CEM-ACR exactly 100.
- **P904 vmi uplink standard**: (1) uplink-extension
  interface CEM-ACR cap 200; (2) uplink-extension interface
  Loopback floor 100; (3) uplink-extension interface MFR
  multiple of 5; (4) backup interface CEM-ACR exactly 50.
- **P905 vmi loopback standard**: (1) backup interface
  Loopback cap 1000000; (2) uplink-extension interface Loopback
  multiple of 10; (3) backup interface CEM-ACR floor 10;
  (4) uplink-extension interface MFR exactly 1000.
- **P906 vmi mfr standard**: (1) backup interface MFR cap
  500000; (2) uplink-extension interface MFR floor 1000;
  (3) uplink-extension interface CEM-ACR multiple of 5;
  (4) uplink-extension interface Loopback exactly 5000.
- **P907 vmi relation standard**: (1) pair — backup
  interface CEM-ACR must be below uplink-extension interface
  CEM-ACR; (2) backup interface Loopback multiple of 100;
  (3) uplink-extension interface MFR cap 2000000; (4) backup
  interface MFR exactly 250.
- **P908 vmi strict standard**: (1) pair — backup interface
  Loopback must be below uplink-extension interface Loopback;
  (2) backup interface MFR floor 500; (3) backup interface
  CEM-ACR multiple of 10; (4) uplink-extension interface
  CEM-ACR cap 150.

Holdout profiles (4 rules × 15 = 60 each, 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold — the v23 precedent):

- **P909 vmi holdout standard**: (1) backup interface
  Loopback multiple of 1000; (2) uplink-extension interface
  CEM-ACR floor 50; (3) uplink-extension interface MFR
  multiple of 100; (4) backup interface CEM-ACR exactly 200.
- **P910 vmi holdout relation standard**: (1) pair — backup
  interface MFR must be below uplink-extension interface MFR;
  (2) uplink-extension interface Loopback cap 100000;
  (3) uplink-extension interface CEM-ACR multiple of 10;
  (4) backup interface Loopback exactly 10000.

Leaf accounting: train rules touch 26 leaf-slots over the 6
distinct range leaves (the P907/P908 pairs count two slots
each); backup CEM-ACR and uplink-extension CEM-ACR appear 5
times each, the other four leaves 4 times each, every time with
a different predicate+threshold. Holdout rules touch 9 further
leaf-slots over the 6 leaves (the P910 pair counts two slots),
each with a different predicate and threshold from its train
rules. Within-profile leaf-disjointness holds for all eight
profiles (P903–P906 4 distinct each, P907/P908 5 counting the
pair's two leaves, P909 4, P910 5 counting the pair's two
leaves).

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v249** — RS from P909/P910 only, split
   `held_out_v249`, zero prompt overlap against every v1–v248
   file, gated in-generator.
2. **RS vmi** — profiles P903–P908 (part `rs_vmi`).
3. **Finalize** — additions assembly, manifest_v249_addendum
   with strict coverage before/after, BUILD_V249_LOG
   completion, git freeze check on v1–v248 files.

Split quota: RS tranches v23–v247 used quota 24 for the
360-record RS part (realized train 335 / dev 25); carried
unchanged.

Every batch: generate → prompt dedupe → independent
verification (fresh checker per batch) → BUILD_V249_LOG.md
entry → commit, direct to main. No "Co-Authored-By: Muse"
trailer. Publishing: push to origin + coverage Pages refresh
is authorized (Avinash, 2026-12-02); the slm.aag1091.com
public-log clone is NOT touched in this tranche. Hugging Face
publishing still waits.

Generator: `gen_corpus_v249.py` (adapted from gen_corpus_v179.py;
disclosed adaptations: scope Dialer → vmi, version v179 → v249
throughout, supply v178 → v248, profile ids P631–P636/P637/P638
→ P903–P908 train / P909/P910 holdout, part name rs_dialer →
rs_vmi, profile function _rs_profiles179 → _rs_profiles249,
finalize base-file set extended through v248, coverage dir
v179cov → v249cov, tranche 176 → 246, RS precedent lists extended
through v247, and the finalize blocker text updated for the v248
probe (113 candidates, 109 GO / 4 NO-GO, 103 ospfv3 GO deferred)
plus the PCS_PARENT_MUST blocker carried since v235).
The adapted generator is diffed against gen_corpus_v179.py
(normalizing the renamed tokens) before any generation; the
only differences are the intended version/scope/profile changes
above.
Verifiers: `verify_v249_common.py`, `verify_v249_holdout.py`,
`verify_v249_rs.py` (adapted from the v179 verifiers, same token
changes; part name updated).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson
  library → PM-only. The same absence holds for the
  modules/classes documented in v61/v65/v72/v76/v78/v80/v84/
  v86/v88/v90/v92/v93 and the 4 NO-GO vmi classes of the v248
  probe. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST** (v235): Port-channel-subinterface ground
  stays blocked under the chain-only method, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v249

With v249 the vmi interface-native subtrees have full IV/RS
depth over the v248 probe map (RS over all 6 in-scope range
leaves; SR/TE empty by construction in v248). What remains:
the deferred vmi ospfv3 subtree (103 GO classes, 68
SR/TE-eligible) in its own IV/SR/TE tranche and RS tranche,
then the other remaining non-reserved single-level interface
list types (LISP, Multilink, Vif, overlay and smaller types,
same method), cross-family compositions, or a planned
companion-state methodology extension for the
Port-channel-subinterface ground. This tranche launches NO
training; v249 records land in later snapshots.
