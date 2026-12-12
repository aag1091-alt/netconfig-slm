# Corpus v247 plan — DEPTH tranche 244 (RS, Serial profiles)

Status: written 2026-12-12 BEFORE any v247 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v246 supplied IV/SR/TE depth
over the 28 GO classes of the v246 fresh probe over the whole
Serial tree and explicitly deferred RS to this tranche (the
v242→v243 pattern). This tranche supplies that RS: hand-authored
deployment profiles embedded in the prompt, each rule a simple
declarative predicate over one v246-ground range leaf, 15 questions
per rule, verdicts computed by the predicate in the generator and
re-evaluated independently by fresh checker code that parses the
rule text and the tested value back out of the prompt. RS records
carry `validation: {tool: none}` — no yangson arbitration applies
to profile rules (v23–v245 RS precedent); the base schema facts
(ranges) come from pyang only, via `gen_corpus_v4.wide_facts` / the
v246 generator's `classes()` table, and every rule's source path
is a real constrained fact in that supply (re-verified 2026-12-12,
§1 — the v246 derivation re-run this run: exactly 28 classes, 26
range / 2 enumeration; all 24 chosen paths present in the v246
classes() table AND in the v246 train/dev/holdout records, ranges
identical to the §1 values below, every class must/when-free by
the v246 class filter; derive_out.txt in hidden_files/v247probe/).
Supply note: the v246 GO set carries **26 range classes** (the
other 2 GO classes are enumerations), so the standard 6-profile ×
4-rule train shape is filled leaf-disjointly: the 24 train rules
use 24 DISTINCT leaves of the 26, with no reuse anywhere in train
(the v243 pattern); the other 2 range leaves (uplink-extension
interface MFR and xconnect vcid) keep their v246 IV/SR/TE depth
only, disclosed here rather than padded. Choice-ancestor leaves
(backup/interface, uplink-extension/interface) ARE RS targets
here, per the v243 precedent — RS verdicts are profile predicates
(validation tool none), so the SR/TE-eligibility exclusion does
not apply. The 2 enumeration classes (ipv6 nd ra specific-route
preference, xconnect encapsulation) are NOT RS targets, per the
numeric-predicates-only convention (v243). Holdout profiles
re-predicate train leaves with different predicates, thresholds
and question values (the v23 precedent), so holdout prompts are
disjoint from train prompts by construction as well as by the
zero-overlap gate. No Codex gate.
Corpus v1–v246 files are FROZEN. All v247 work lands as new files:
`gen_corpus_v247.py`, `corpus/parts_v247/`,
`corpus/train_v247_additions.jsonl`,
`corpus/dev_v247_additions.jsonl`, `corpus/holdout_v247.jsonl`,
`corpus/BUILD_V247_LOG.md`, `corpus/manifest_v247_addendum.json`,
`verify_v247_rs.py`, `verify_v247_holdout.py`,
`verify_v247_common.py`. This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots.

Baseline (verified 2026-12-12 by line count / manifest accounting):
corpus total **189,058 train**, dev 11,529, holdouts total 36,053.
Coverage after v246 (strict, v3_coverage.py): **75,189 raw /
39,775 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 75,189 = 97.6% of the goal). This is a DEPTH tranche over
leaves already evidenced in v246, so coverage is expected to stay
flat — the gain is RS depth, reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-12)

All 24 RS-targeted range classes of the v246 `classes()` table
(the v246 plan §1 derivation: exactly 28 classes, 26 range / 2
enumeration — matching the v246 probe counts; every path present
in transparent form, type/range identical to the values below,
`must=[]` / `when=[]` on every leaf by the v246 class filter):

Backup:

- `/native/interface/Serial/backup/interface/CEM-ACR` — uint8 0..255
- `/native/interface/Serial/backup/interface/Loopback` — uint32 0..2147483647
- `/native/interface/Serial/backup/interface/MFR` — uint32 0..2147483647

OSPF (ip/router-ospf/ospf):

- `/native/interface/Serial/ip/router-ospf/ospf/authentication-key/auth-type` — uint8 0..7
- `/native/interface/Serial/ip/router-ospf/ospf/cost` — uint16 1..65535
- `/native/interface/Serial/ip/router-ospf/ospf/dead-interval` — uint16 1..65535
- `/native/interface/Serial/ip/router-ospf/ospf/delay/normalize/interval` — uint32 1..16777215
- `/native/interface/Serial/ip/router-ospf/ospf/delay/normalize/offset` — uint32 0..16777215
- `/native/interface/Serial/ip/router-ospf/ospf/hello-interval` — uint32 1..65535
- `/native/interface/Serial/ip/router-ospf/ospf/message-digest-key/id` — uint8 1..255
- `/native/interface/Serial/ip/router-ospf/ospf/message-digest-key/md5/auth-type` — uint8 0..7
- `/native/interface/Serial/ip/router-ospf/ospf/multi-area/multi-area-id-cost/cost` — uint32 1..65535
- `/native/interface/Serial/ip/router-ospf/ospf/multi-area/multi-area-id-delay/delay/normalize/interval` — uint32 1..16777215
- `/native/interface/Serial/ip/router-ospf/ospf/multi-area/multi-area-id-delay/delay/normalize/offset` — uint32 0..16777215
- `/native/interface/Serial/ip/router-ospf/ospf/packet-size` — uint32 576..10000
- `/native/interface/Serial/ip/router-ospf/ospf/priority` — uint8 0..255
- `/native/interface/Serial/ip/router-ospf/ospf/resync-timeout` — uint32 1..65535
- `/native/interface/Serial/ip/router-ospf/ospf/retransmit-interval` — uint32 1..65535
- `/native/interface/Serial/ip/router-ospf/ospf/transmit-delay` — uint32 1..65535
- `/native/interface/Serial/ip/router-ospf/ospf/ttl-security/hops` — uint8 1..254

IPv6 ND RA:

- `/native/interface/Serial/ipv6/nd/ra/interval/interval_sec` — uint16 4..65535
- `/native/interface/Serial/ipv6/nd/ra/specific-route/lifetime` — uint32 0..4294967295

Uplink-extension:

- `/native/interface/Serial/uplink-extension/interface/CEM-ACR` — uint8 0..255
- `/native/interface/Serial/uplink-extension/interface/Loopback` — uint32 0..2147483647

NOT RS targets (keep their v246 IV/SR/TE depth only, disclosed):
the 2 remaining range leaves (uplink-extension interface MFR,
xconnect vcid) and the 2 enumeration classes (ipv6 nd ra
specific-route preference, xconnect encapsulation), per the
numeric-predicates-only convention.

Profiles: P895–P900 train (6 profiles × 4 rules × 15 questions =
360 records), P901/P902 holdout (2 profiles × 4 rules × 15 = 120
records). Profile ids continue the global sequence (…P892 v245
train / P893/P894 v245 holdout — verified by a corpus-wide
profile-id scan this run, highest train in use = P892, highest
overall = P894). Every profile targets 4 DISTINCT leaves (the v23
P32 collision guard). All question values lie inside the leaf's
base schema range, so every verdict is decided by the profile
predicate alone.

Train profiles (rule predicates; rule order as listed):

- **P895 backup and ospf auth standard**: (1) backup interface
  CEM-ACR cap 200; (2) backup interface Loopback floor 1000;
  (3) ospf authentication-key auth-type multiple of 2; (4) ospf
  cost exactly 100.
- **P896 ospf timers standard**: (1) ospf dead-interval cap 40;
  (2) ospf delay normalize interval floor 1000000; (3) ospf delay
  normalize offset multiple of 1000000; (4) ospf hello-interval
  exactly 10.
- **P897 ospf digest and delay standard**: (1) ospf
  message-digest-key id cap 200; (2) ospf message-digest-key md5
  auth-type floor 2; (3) ospf multi-area cost multiple of 1000;
  (4) ospf multi-area delay interval exactly 1000000.
- **P898 ospf multi-area and packet standard**: (1) ospf
  multi-area delay offset cap 8388607; (2) ospf packet-size floor
  1500; (3) ospf priority multiple of 10; (4) ospf resync-timeout
  exactly 30.
- **P899 ospf retransmit and ttl standard**: (1) ospf
  retransmit-interval cap 5; (2) ospf transmit-delay floor 5;
  (3) ospf ttl-security hops multiple of 10; (4) ipv6 nd ra
  interval exactly 600.
- **P900 ipv6 and uplink standard**: (1) ipv6 nd ra
  specific-route lifetime cap 86400; (2) uplink-extension
  interface CEM-ACR floor 50; (3) uplink-extension interface
  Loopback multiple of 1000000; (4) backup interface MFR exactly
  100000.

Holdout profiles (4 rules × 15 = 60 each, 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold from every train rule — the v23 precedent):

- **P901 holdout standard**: (1) backup interface CEM-ACR floor
  50; (2) ospf cost cap 10000; (3) ospf hello-interval multiple
  of 10; (4) ospf packet-size exactly 1500.
- **P902 holdout second standard**: (1) ipv6 nd ra interval cap
  3600; (2) ipv6 nd ra specific-route lifetime floor 1000;
  (3) ospf priority exactly 100; (4) uplink-extension interface
  Loopback cap 1000000.

## 2. Reservations (holdout first)

Holdout-v247 is generated BEFORE any train part, from profiles
P901/P902 only (§1); their profile ids never appear in train/dev
(asserted in-generator). Reserved holdout pools from earlier
tranches (the 20,220 reserved-list interface facts, the 2,300
reserved-hash non-interface facts) stay holdout-only and are NOT
used here — holdout-v247 reservations are the fresh P901/P902
profile material. Serial is not one of the twenty-nine reserved
holdout lists (v246 plan §1, re-verified there).

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v247** — RS from P901/P902 only, split
   `held_out_v247`, zero prompt overlap against every v1–v246
   file, gated in-generator.
2. **RS Serial** — profiles P895–P900 (part `rs_serial`).
3. **Finalize** — additions assembly, manifest_v247_addendum
   with strict coverage before/after, BUILD_V247_LOG
   completion, git freeze check on v1–v246 files.

Split quota: RS tranches v23–v245 used quota 24 for the
360-record RS part (realized train 335 / dev 25); carried
unchanged.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V247_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

Generator: `gen_corpus_v247.py` (adapted from gen_corpus_v243.py;
disclosed adaptations: scope ucse interface-native → Serial,
version v243 → v247 throughout, supply v242 → v246, profile ids
P879–P884/P885/P886 → P895–P900 train / P901/P902 holdout, part
name rs_ucse → rs_serial, the 24 Serial source paths and nouns
of §1 (leaf suffixes and ranges per the v246 classes() table),
finalize base-file set extended through v246, coverage dir
v243cov → v247cov, tranche 240 → 244, RS precedent lists extended
through v245, and the finalize blocker text updated for the v246
Serial supply (7 NO-GO Serial classes of the v246 probe)).
The adapted generator is diffed against gen_corpus_v243.py
(normalizing the renamed tokens) before any generation; the
only differences are the intended version/scope/profile changes
above.
Verifiers: `verify_v247_common.py`, `verify_v247_holdout.py`,
`verify_v247_rs.py` (adapted from the v243 verifiers, same token
changes; part name updated).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for the modules/classes
  documented in v61/v65/v72/v76/v78/v80/v84/v86/v88/v90/v92/v93
  and the 7 NO-GO Serial classes of the v246 probe. Library
  unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST** (v235): Port-channel-subinterface ground
  stays blocked under the chain-only method, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v247

With v247 the Serial tree has full IV/SR/TE/RS depth over the
v246 probe map (28 GO classes; RS over 24 of the 26 range
leaves) — the nineteenth interface type is complete on the
current probe map. What remains: the other remaining
non-reserved single-level interface list types (vmi, LISP,
Multilink, Vif, overlay and smaller types, same method),
cross-family compositions, or a planned companion-state
methodology extension for the Port-channel-subinterface ground.
This tranche launches NO training; v247 records land in later
snapshots.
