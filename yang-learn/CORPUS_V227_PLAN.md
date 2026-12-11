# Corpus v227 plan — DEPTH tranche 224 (RS, Loopback interface-native profiles)

Status: written 2026-12-11 BEFORE any v227 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v226 supplied IV/SR/TE depth over
the 15 Loopback interface-native GO classes of the v226 probe
and explicitly deferred RS to this tranche (the v216→v217 pattern).
This tranche supplies that RS: hand-authored deployment profiles embedded in the prompt, each rule a simple
declarative predicate over one v226-ground range leaf, 15 questions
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
v201/v203/v205/v207/v209/v211/v213/v215/v217/v219/v221/v223/v225 precedent); the
base schema facts (ranges) come from pyang only, via
`gen_corpus_v4.wide_facts` / the v226 generator's `classes()` table,
and every rule's source path is a real constrained fact in that
supply (re-verified 2026-12-11, §1 — the v226 derivation re-run this
run: exactly 15 classes, 12 range / 3 enumeration; all 10 chosen
paths present in the v226 classes() table AND in the v226 train/dev/
holdout records, ranges identical to the §1 values below, every class
must/when-free by the v226 class filter; derive_v227.py +
derive_out.txt in hidden_files/v227probe/).
Supply note: the v226 GO set carries **12 range classes** (the other 3 GO classes are
enumerations), so the standard 6-profile × 4-rule train shape cannot be filled leaf-disjointly; this tranche follows the
v83/v103/v225 small-supply pattern, disclosed here rather than padded: every
profile targets at least four DISTINCT leaves and no profile reuses
the same leaf in two of its rules (the v23 guard, held in full);
leaves are reused ACROSS profiles, each reuse with a DIFFERENT
predicate (and different thresholds / question values) from every
other rule touching the same leaf. Two of the 12 range leaves are
NOT RS targets, disclosed here: the mpls traffic-eng backup-path
Tunnel name leaf is a list KEY target (key-target leaves keep their
v226 IV depth only, the SR/TE-eligibility precedent), and the lisp
mobility dynamic-eid nbr-proxy-reply requests leaf (uint8 0..5)
contributed no v226 records — every fuller generator state for it
was dropped by yangson in v226 batches 1–3 (the v216 precedent), so
it has no grounded v226 evidence to predicate over. Holdout profiles re-predicate train leaves
with different predicates, thresholds and question values (the v23
precedent), so holdout prompts are disjoint from train prompts by
construction as well as by the zero-overlap gate. No Codex gate.
Corpus v1–v226 files are FROZEN. All v227 work lands as new files:
`gen_corpus_v227.py`, `corpus/parts_v227/`,
`corpus/train_v227_additions.jsonl`,
`corpus/dev_v227_additions.jsonl`, `corpus/holdout_v227.jsonl`,
`corpus/BUILD_V227_LOG.md`, `corpus/manifest_v227_addendum.json`,
`verify_v227_rs.py`, `verify_v227_holdout.py`,
`verify_v227_common.py`. This tranche launches NO
training, spends $0, and publishes nothing to Hugging Face — its
records land in later snapshots.

Baseline (verified 2026-12-11 by line count / manifest accounting):
corpus total **182,156 train**, dev 10,786, holdouts
total 33,897. Coverage after v226 (strict, v3_coverage.py):
**75,182 raw / 39,775 normalized** of 154,052 / 68,248 eligible
(goal 77,026 raw = 50%; 75,182 = 97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v226, so
coverage is expected to stay flat — the gain is RS depth, reported
as such.

## 1. Source paths (pyang facts, re-verified 2026-12-11)

All 10 RS-targeted range classes of the v226 `classes()` table
(the v226 plan §1 derivation: exactly 15 classes, 12
range / 3 enumeration — matching the v226 probe counts;
every path present in transparent form, type/range identical to
the values below, `must=[]` / `when=[]` on every leaf by the v226
class filter):

Backup:

- `/native/interface/Loopback/backup/interface/CEM-ACR` — uint8 0..255
- `/native/interface/Loopback/backup/interface/Loopback` — uint32 0..2147483647
- `/native/interface/Loopback/backup/interface/MFR` — uint32 0..2147483647

LISP:

- `/native/interface/Loopback/lisp/mobility/liveness/ttl` — uint8 2..255
- `/native/interface/Loopback/lisp/silent-host/pre-auth/vlan` — uint16 1..4094

MPLS:

- `/native/interface/Loopback/mpls/ldp/igp/sync/delay` — uint8 5..60
- `/native/interface/Loopback/mpls/traffic-eng/administrative-weight` — uint32 0..4294967295

Uplink-extension:

- `/native/interface/Loopback/uplink-extension/interface/CEM-ACR` — uint8 0..255
- `/native/interface/Loopback/uplink-extension/interface/Loopback` — uint32 0..2147483647
- `/native/interface/Loopback/uplink-extension/interface/MFR` — uint32 0..2147483647

NOT RS targets: the 3 enumeration classes (crypto ipsec df-bit,
crypto ipsec fragmentation, mpls label protocol — IV/SR/TE depth
only in v226, per the numeric-predicates-only convention); the
key-target Tunnel name leaf and the ungrounded lisp requests leaf
(see the supply note above).

Profiles: P823–P828 train (6 profiles × 4 rules × 15 questions =
360 records), P829/P830 holdout (2 profiles × 4 rules × 15 = 120
records). Profile ids continue the global sequence (…P821/P822
v225 holdout; v226 authored no RS profiles — verified by a corpus-
wide profile-id scan this run, highest in use = P822). Every profile
targets four DISTINCT leaves (the v23 P32 collision lesson); leaves
are reused across profiles only, each time with a different
predicate (the v83/v103/v225 small-supply pattern). All question values lie inside the
leaf's base schema range, so every verdict is decided by the profile
predicate alone.

Profile definitions:

- **P823 backup standard**: (1) backup interface CEM-ACR cap 200;
  (2) backup interface Loopback floor 1000; (3) lisp mobility
  liveness ttl multiple of 10; (4) lisp silent-host pre-auth vlan
  exactly 1000.
- **P824 mpls standard**: (1) mpls ldp igp sync delay cap 30;
  (2) mpls traffic-eng administrative-weight floor 1000000;
  (3) uplink-extension interface CEM-ACR multiple of 5;
  (4) uplink-extension interface Loopback exactly 500.
- **P825 uplink-extension standard**: (1) uplink-extension
  interface MFR cap 1000000; (2) uplink-extension interface
  CEM-ACR floor 50; (3) lisp silent-host pre-auth vlan multiple
  of 100; (4) mpls ldp igp sync delay exactly 20.
- **P826 lisp and backup relation standard**: (1) pair — lisp
  mobility liveness ttl must be below mpls ldp igp sync delay;
  (2) backup interface Loopback multiple of 1000; (3) mpls
  traffic-eng administrative-weight exactly 100000; (4) backup
  interface MFR cap 500000.
- **P827 loopback backup and uplink standard**: (1) uplink-
  extension interface Loopback floor 10000; (2) backup interface
  CEM-ACR multiple of 25; (3) lisp mobility liveness ttl cap 200;
  (4) uplink-extension interface MFR exactly 12345.
- **P828 vlan and delay standard**: (1) lisp silent-host pre-auth
  vlan floor 100; (2) mpls ldp igp sync delay multiple of 5;
  (3) backup interface MFR floor 2000; (4) mpls traffic-eng
  administrative-weight multiple of 1000000.

Holdout profiles (4 rules × 15 = 60 each, 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold — the v23 precedent):

- **P829 holdout standard**: (1) backup interface CEM-ACR floor
  50; (2) lisp mobility liveness ttl exactly 128; (3) mpls ldp
  igp sync delay floor 15; (4) mpls traffic-eng
  administrative-weight cap 2000000000.
- **P830 holdout relation standard**: (1) pair — lisp silent-host
  pre-auth vlan must be below mpls traffic-eng
  administrative-weight; (2) backup interface Loopback exactly
  777; (3) uplink-extension interface Loopback multiple of 10000;
  (4) uplink-extension interface CEM-ACR cap 180.

Leaf accounting: train rules touch 25 leaf-slots over the 10
distinct range leaves (the P826 pair counts two slots); backup
CEM-ACR, lisp ttl, lisp vlan, mpls delay and mpls
administrative-weight appear three times each, backup Loopback,
backup MFR, uplink CEM-ACR, uplink Loopback and uplink MFR twice
each, every time with a different predicate; holdout rules touch
9 further leaf-slots over 9 leaves (all but backup MFR), each with
a different predicate and threshold from its train rules.
Within-profile leaf-disjointness holds for all eight profiles.

## 2. Reservations (holdout first)

Holdout-v227 is generated BEFORE any train part, from profiles
P829/P830 only (plan §1); their profile ids never appear in
train/dev (asserted in-generator). Reserved holdout pools from
earlier tranches (the 20,220 reserved-list interface facts, the
2,300 reserved-hash non-interface facts) stay holdout-only and are
NOT used here — holdout-v227 reservations are the fresh P829/P830
profile material.

## 3. Generator adaptations (disclosed)

Generator: `gen_corpus_v227.py`, adapted from `gen_corpus_v225.py`.
Disclosed adaptations: scope ipv6-under-Vlan→Loopback
interface-native, version v225→v227, supply v224→v226, profile ids
P815–P820/P821/P822 → P823–P828/P829/P830, part name
rs_vlanipv6→rs_loopback, finalize base-file set extended through
v226 (base loop covers through v226), coverage dir
v225cov→v227cov, tranche 222→224, RS precedent lists extended
through v225, finalize blocker text updated for the Loopback/v226
supply (168 GO / 33 NO-GO of the v226 probe; the 15 native classes
via the v226 classes() table), the v225 file's leftover v205
plan/build-log strings in finalize corrected to v227, and the
profile definitions replaced wholesale with the §1 Loopback
definitions over the 10 RS-targeted leaves (new question values
authored for the new ranges; every value inside its leaf's base
range). Verifiers
`verify_v227_common.py` / `verify_v227_holdout.py` /
`verify_v227_rs.py` adapted from the v225 verifiers (profile
sets P823–P828 / P829/P830, part rs_loopback, held_out_v227).
The adapted generator is diffed against `gen_corpus_v225.py`
(normalizing the renamed tokens) before any generation: only
intended differences.

## 4. Batch order

0. This plan (commit before generating).
1. **Holdout-v227** — RS from P829/P830 only, split `held_out_v227`,
   zero prompt overlap against every v1–v226 file, gated
   in-generator.
2. **RS Loopback** — profiles P823–P828 (part `rs_loopback`).
3. **Finalize** — additions assembly, manifest_v227_addendum with
   strict coverage before/after, BUILD_V227_LOG completion, git
   freeze check on v1–v226 files.

Split quota: RS tranches v23–v225 used quota 24 for the 360-record
RS part (realized train 335 / dev 25); carried unchanged.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V227_LOG.md entry → commit, direct
to main. No "Co-Authored-By: Muse" trailer. Publishing: push to
origin + coverage Pages refresh is authorized (Avinash, 2026-12-02);
the slm.aag1091.com public-log clone is NOT touched in this tranche.
Hugging Face publishing still waits.

## 5. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for the modules/classes
  documented in v61/v65/v72/v76/v78/v80/v84/v86/v88/v90/v92/v93/
  v104/v174/v176/v178/v186/v196/v206/v216 and the 33 NO-GO
  Loopback classes of the v226 probe.
  Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 6. After v227

With v227 the Loopback interface-native subtrees have full
IV/SR/TE/RS depth over the v226 probe map (RS over 10 of the 12
range leaves; the 3 enumeration classes and the key-target /
ungrounded leaves keep their v226 depth only). What remains: the
deferred Loopback protocol subtrees (ospfv3 first, then
isis/ip/ipv6 — 153 GO classes), the other
non-reserved interface list types,
cross-family compositions tranche 2+, or the held B1 library
extension. This tranche launches NO training; v227 records land
in later snapshots.
