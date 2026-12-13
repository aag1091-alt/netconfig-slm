# Corpus v253 plan — DEPTH tranche 250 (RS, LISP interface-native profiles)

Status: written 2026-12-12 BEFORE any v253 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v252 supplied IV/SR/TE depth
over the 11 interface-native GO classes of the v252 fresh probe
over the LISP tree and explicitly deferred RS to this tranche
(the v248→v249 pattern). This tranche supplies that RS:
hand-authored deployment profiles embedded in the prompt, each
rule a simple declarative predicate over one v252-ground range
leaf, 15 questions per rule, verdicts computed by the predicate
in the generator and re-evaluated independently by fresh checker
code that parses the rule text and the tested value back out of
the prompt. RS records carry `validation: {tool: none}` — no
yangson arbitration applies to profile rules (v23–v252 RS
precedent); the base schema facts (ranges) come from pyang only,
via `gen_corpus_v4.wide_facts` / the v252 generator's `classes()`
table, and every rule's source path is a real constrained fact
in that supply (re-verified 2026-12-12, §1 — the v252 derivation
re-run this run: exactly 11 classes, 9 range / 2 enumeration,
4 SR/TE-eligible; all 9 chosen range paths present in the v252
classes() table AND in the v252 train/dev/holdout records,
ranges identical to the §1 values below, every class
must/when-free by the v252 class filter; derive_out.txt in
hidden_files/v253probe/).
Supply note: the v252 in-scope GO set carries **9 range classes**
(the other 45 GO classes are the deferred isis/ipv6-subtree
classes — which are NOT RS targets in this tranche and keep
their deferred status; the 22 NO-GO classes stay excluded).
With 9 range leaves in scope, the standard 6-profile × 4-rule
train shape reuses leaves ACROSS profiles — the v179/v249
precedent — each time with a DIFFERENT predicate (different
predicate kind, or the same kind at a different threshold);
no profile reuses the same leaf in two of its standalone rules
(the v23 guard, held in full — the pair rules' two leaves are
distinct from each other and from the profile's other rules).
Holdout profiles re-predicate train leaves with different
predicates, thresholds and question values (the v23 precedent),
so holdout prompts are disjoint from train prompts by
construction as well as by the zero-overlap gate. No Codex gate.
Corpus v1–v252 files are FROZEN. All v253 work lands as new
files: `gen_corpus_v253.py`, `corpus/parts_v253/`,
`corpus/train_v253_additions.jsonl`,
`corpus/dev_v253_additions.jsonl`, `corpus/holdout_v253.jsonl`,
`corpus/BUILD_V253_LOG.md`, `corpus/manifest_v253_addendum.json`,
`verify_v253_rs.py`, `verify_v253_holdout.py`,
`verify_v253_common.py`. This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots.

Baseline (verified 2026-12-12 by line count / manifest
accounting): corpus total **191,511 train**, dev 11,737,
holdouts total 36,787. Coverage after v252 (strict,
v3_coverage.py): **75,189 raw / 39,775 normalized** of
154,052 / 68,250 eligible (goal 77,026 raw = 50%; 75,189 =
97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v252,
so coverage is expected to stay flat — the gain is RS depth,
reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-12)

All 9 RS-targeted range classes of the v252 `classes()` table
(derived 2026-12-12 with the repo venv python by running the
v252 generator's `classes()` derivation: exactly 11 classes,
9 range / 2 enumeration — matching the v252 plan §1 in-scope
counts; every path present in transparent form, type/range
identical to the v252 §1 values, `must=[]` / `when=[]` on every
leaf by the v252 class filter):

- `/native/interface/LISP/backup/interface/CEM-ACR` — uint8 0..255
- `/native/interface/LISP/backup/interface/Loopback` — uint32 0..2147483647
- `/native/interface/LISP/backup/interface/MFR` — uint32 0..2147483647
- `/native/interface/LISP/cts/role-based/sgt-map/sgt` — uint16 2..65519
- `/native/interface/LISP/cts/role-based/sgt-map/vlanid/id` — uint16 1..4094
- `/native/interface/LISP/cts/role-based/sgt-map/vlanid/sgt` — uint16 2..65521
- `/native/interface/LISP/uplink-extension/interface/CEM-ACR` — uint8 0..255
- `/native/interface/LISP/uplink-extension/interface/Loopback` — uint32 0..2147483647
- `/native/interface/LISP/uplink-extension/interface/MFR` — uint32 0..2147483647

NOT RS targets: the 2 enumeration classes of the v252 in-scope
set (RS predicates are numeric, the v23–v252 precedent), the
45 deferred isis/ipv6-subtree GO classes (they keep their
deferred status for their own later tranches, the v93/v252
pattern) and the 22 NO-GO classes of the v252 plan §1,
excluded at plan time there.

Predicate vocabulary (v179 style): cap, floor, multiple,
exactly, and one pair comparison per profile at most ("X must
be below Y", both values in the question; pair nouns carry no
standalone digits). Every tested value lies inside the leaf's
base schema range — the profile is always the stricter
constraint.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P917/P918 v251
holdout — verified by a corpus-wide profile-id scan this run,
highest in use = P918; v252 authored no RS profiles). v253
train = **P919–P924**; v253 holdout = **P925/P926** (reserved —
never in any train/dev record; the generator asserts this).
Train profiles (4 rules × 15 = 60 each, 360 total):

- **P919 LISP backup standard**: (1) backup interface
  CEM-ACR cap 200; (2) backup interface Loopback floor 100;
  (3) backup interface MFR multiple of 5; (4) uplink-extension
  interface CEM-ACR exactly 100.
- **P920 LISP uplink standard**: (1) uplink-extension
  interface CEM-ACR cap 200; (2) uplink-extension interface
  Loopback floor 100; (3) uplink-extension interface MFR
  multiple of 5; (4) backup interface CEM-ACR exactly 50.
- **P921 LISP cts standard**: (1) CTS role-based sgt-map sgt
  cap 60000; (2) CTS role-based sgt-map vlanid id floor 100;
  (3) CTS role-based sgt-map vlanid sgt multiple of 5;
  (4) uplink-extension interface Loopback exactly 1000.
- **P922 LISP vlan standard**: (1) CTS role-based sgt-map
  vlanid id cap 4000; (2) CTS role-based sgt-map vlanid sgt
  floor 1000; (3) CTS role-based sgt-map sgt multiple of 10;
  (4) uplink-extension interface MFR exactly 1000.
- **P923 LISP relation standard**: (1) pair — backup
  interface CEM-ACR must be below uplink-extension interface
  CEM-ACR; (2) backup interface Loopback multiple of 100;
  (3) uplink-extension interface MFR cap 2000000; (4) backup
  interface MFR exactly 250.
- **P924 LISP strict standard**: (1) pair — backup interface
  Loopback must be below uplink-extension interface Loopback;
  (2) backup interface MFR floor 500; (3) CTS role-based
  sgt-map sgt exactly 5000; (4) CTS role-based sgt-map
  vlanid id multiple of 10.

Holdout profiles (4 rules × 15 = 60 each, 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold — the v23 precedent):

- **P925 LISP holdout standard**: (1) backup interface
  Loopback multiple of 1000; (2) uplink-extension interface
  CEM-ACR floor 50; (3) uplink-extension interface MFR
  multiple of 100; (4) backup interface CEM-ACR exactly 200.
- **P926 LISP holdout relation standard**: (1) pair — backup
  interface MFR must be below uplink-extension interface MFR;
  (2) uplink-extension interface Loopback cap 100000;
  (3) CTS role-based sgt-map vlanid sgt floor 5000;
  (4) CTS role-based sgt-map vlanid id exactly 2000.

Leaf accounting: train rules touch 26 leaf-slots over the 9
distinct range leaves (the P923/P924 pairs count two slots
each); every leaf appears 3 times across the train profiles
except the CTS vlanid sgt leaf, which appears 2 times, every
time with a different predicate+threshold. Holdout rules touch
9 further leaf-slots over 8 of the 9 leaves (the P926 pair
counts two slots), each with a different predicate and
threshold from its train rules. Within-profile
leaf-disjointness holds for all eight profiles (P919–P922 4
distinct each, P923/P924 5 counting the pair's two leaves,
P925 4, P926 5 counting the pair's two leaves).

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v253** — RS from P925/P926 only, split
   `held_out_v253`, zero prompt overlap against every v1–v252
   file, gated in-generator.
2. **RS LISP** — profiles P919–P924 (part `rs_lisp`).
3. **Finalize** — additions assembly, manifest_v253_addendum
   with strict coverage before/after, BUILD_V253_LOG
   completion, git freeze check on v1–v252 files.

Split quota: RS tranches v23–v252 used quota 24 for the
360-record RS part (realized train 335 / dev 25); carried
unchanged.

Every batch: generate → prompt dedupe → independent
verification (fresh checker per batch) → BUILD_V253_LOG.md
entry → commit, direct to main. No "Co-Authored-By: Muse"
trailer. Publishing: push to origin + coverage Pages refresh
is authorized (Avinash, 2026-12-02); the slm.aag1091.com
public-log clone is NOT touched in this tranche. Hugging Face
publishing still waits.

Generator: `gen_corpus_v253.py` (adapted from
gen_corpus_v249.py; disclosed adaptations: scope vmi → LISP
interface-native, version v249 → v253 throughout, supply
v248 → v252, profile ids P903–P908/P909/P910 → P919–P924 train
/ P925/P926 holdout, part name rs_vmi → rs_lisp, profile
functions _rs_profiles249/_rs_profiles_holdout →
_rs_profiles253/_rs_profiles_holdout253, the path/noun table
extended from the 6 vmi leaves to the 9 LISP range leaves of
§1 (adding the three CTS role-based sgt-map leaves), the six
train and two holdout profiles re-authored over those leaves
per §2, finalize base-file set extended through v252,
coverage dir v249cov → v253cov, tranche 246 → 250, RS
precedent lists extended through v251, denominator_normalized
set to 68250 (the v250–v252 manifest value; v249 carried a
drifted 68248), and the finalize blocker text updated for the
v252 probe (78 candidates, 56 GO / 22 NO-GO, 45 isis/ipv6 GO
deferred) plus the PCS_PARENT_MUST blocker carried since
v235).
The adapted generator is diffed against gen_corpus_v249.py
(normalizing the renamed tokens) before any generation; the
only differences are the intended version/scope/profile
changes above.
Verifiers: `verify_v253_common.py`, `verify_v253_holdout.py`,
`verify_v253_rs.py` (adapted from the v249 verifiers, same
token changes; part name updated).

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

## 5. After v253

With v253 the LISP interface-native subtrees have full
IV/SR/TE/RS depth over the v252 probe map (RS over all 9
in-scope range leaves). What remains: the deferred LISP isis
subtree (42 GO classes) and ipv6 subtree (3 GO classes) in
their own IV/SR/TE and RS tranches, then the other remaining
non-reserved single-level interface list types (Multilink,
Vif, overlay and smaller types, same method), cross-family
compositions, or a planned companion-state methodology
extension for the Port-channel-subinterface ground. This
tranche launches NO training; v253 records land in later
snapshots.
