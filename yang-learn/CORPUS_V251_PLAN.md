# Corpus v251 plan — DEPTH tranche 248 (RS, vmi ospfv3 profiles)

Status: written 2026-12-12 BEFORE any v251 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v250 supplied IV/SR/TE depth
over the 103 ospfv3-under-vmi GO classes of the v248 probe and
explicitly deferred RS to this tranche (the v248→v249 pattern).
This tranche supplies that RS: hand-authored deployment profiles
embedded in the prompt, each rule a simple declarative predicate
over one v250-ground range leaf, 15 questions per rule, verdicts
computed by the predicate in the generator and re-evaluated
independently by fresh checker code that parses the rule text and
the tested value back out of the prompt. RS records carry
`validation: {tool: none}` — no yangson arbitration applies to
profile rules (v23–v250 RS precedent); the base schema facts
(ranges) come from pyang only, via `gen_corpus_v4.wide_facts` /
the v250 generator's `classes()` table, and every rule's source
path is a real constrained fact in that supply (re-verified
2026-12-12, §1 — the v250 derivation re-run this run: exactly 103
classes, 99 range / 4 enumeration; all 24 chosen paths present in
the v250 classes() table, ranges identical to the §1 values
below, every chosen class must/when-free by the v250 class
filter; derive_v251.py + derive_out.txt in hidden_files/v251probe/).
Supply note: the v250 GO set carries **99 range classes** (the
other 4 GO classes are enumerations), so the standard 6-profile ×
4-rule train shape is filled leaf-disjointly with 24 DISTINCT
leaves of the 99 (the v247 pattern); the other 75 range leaves
keep their v250 IV/SR/TE depth only, disclosed here rather than
padded. The 4 enumeration classes (the database-filter/all {out}
leaves) are NOT RS targets, per the numeric-predicates-only
convention (v247). No pair rules are authored in this tranche:
all 24 train rules are standalone cap/floor/multiple/exactly
predicates, so the leaf-disjoint accounting is exact. Holdout
profiles re-predicate train leaves with different predicates,
thresholds and question values (the v23 precedent), so holdout
prompts are disjoint from train prompts by construction as well
as by the zero-overlap gate. No Codex gate.
Corpus v1–v250 files are FROZEN. All v251 work lands as new files:
`gen_corpus_v251.py`, `corpus/parts_v251/`,
`corpus/train_v251_additions.jsonl`,
`corpus/dev_v251_additions.jsonl`, `corpus/holdout_v251.jsonl`,
`corpus/BUILD_V251_LOG.md`, `corpus/manifest_v251_addendum.json`,
`verify_v251_rs.py`, `verify_v251_holdout.py`,
`verify_v251_common.py`. This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots.

Baseline (verified 2026-12-12 by line count / manifest accounting):
corpus total **191,109 train**, dev 11,659, holdouts total 36,637.
Coverage after v250 (strict, v3_coverage.py): **75,189 raw /
39,775 normalized** of 154,052 / 68,250 eligible (goal 77,026 raw
= 50%; 75,189 = 97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v250,
so coverage is expected to stay flat — the gain is RS depth,
reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-12)

All 24 RS-targeted range classes of the v250 `classes()` table
(the v250 derivation: exactly 103 classes, 99 range / 4
enumeration — matching the v248 probe counts; every path present
in transparent form, type/range identical to the values below,
`must=[]` / `when=[]` on every leaf by the v250 class filter).
Nouns in prompts/rules use the digit-free shorthand "vmi ospf"
for the ospfv3 subtree (the full transparent path is carried in
every record's source/fact derivation via the classes table):

- `/native/interface/vmi/ospfv3/cost/value` — uint32 1..65535
- `/native/interface/vmi/ospfv3/dead-interval` — uint16 1..65535
- `/native/interface/vmi/ospfv3/hello-interval` — uint32 1..65535
- `/native/interface/vmi/ospfv3/priority` — uint8 0..255
- `/native/interface/vmi/ospfv3/retransmit-interval` — uint32 1..65535
- `/native/interface/vmi/ospfv3/transmit-delay` — uint32 1..65535
- `/native/interface/vmi/ospfv3/cost/dynamic/default` — uint32 0..65535
- `/native/interface/vmi/ospfv3/cost/dynamic/hysteresis/percent` — uint8 1..100
- `/native/interface/vmi/ospfv3/cost/dynamic/hysteresis/threshold` — uint32 0..65535
- `/native/interface/vmi/ospfv3/cost/dynamic/weight/throughput/value` — uint8 0..100
- `/native/interface/vmi/ospfv3/manet/peering/link-metrics-config/link-metrics-value` — uint32 0..65535
- `/native/interface/vmi/ospfv3/multi-area/cost` — uint32 1..65535
- `/native/interface/vmi/ospfv3/process-id/cost/value` — uint32 1..65535
- `/native/interface/vmi/ospfv3/process-id/dead-interval` — uint16 1..65535
- `/native/interface/vmi/ospfv3/process-id/hello-interval` — uint32 1..65535
- `/native/interface/vmi/ospfv3/process-id/packet-size` — uint32 576..10000
- `/native/interface/vmi/ospfv3/process-id/priority` — uint8 0..255
- `/native/interface/vmi/ospfv3/process-id/ipv4/cost/value` — uint32 1..65535
- `/native/interface/vmi/ospfv3/process-id/ipv4/dead-interval` — uint16 1..65535
- `/native/interface/vmi/ospfv3/process-id/ipv4/retransmit-interval` — uint32 1..65535
- `/native/interface/vmi/ospfv3/process-id/ipv6/hello-interval` — uint32 1..65535
- `/native/interface/vmi/ospfv3/process-id/ipv6/packet-size` — uint32 576..10000
- `/native/interface/vmi/ospfv3/process-id/ipv6/priority` — uint8 0..255
- `/native/interface/vmi/ospfv3/process-id/ipv6/transmit-delay` — uint32 1..65535

NOT RS targets (keep their v250 IV/SR/TE depth only, disclosed):
the other 75 range leaves and the 4 enumeration classes, per the
numeric-predicates-only convention.

Profiles: P911–P916 train (6 profiles × 4 rules × 15 questions =
360 records), P917/P918 holdout (2 profiles × 4 rules × 15 = 120
records). Profile ids continue the global sequence (…P908 v249
train, P909/P910 v249 holdout — verified by a corpus-wide
profile-id scan this run, highest in use = P910; v250 authored
no RS profiles). Every profile targets 4 DISTINCT leaves (the
v23 P32 collision guard). All question values lie inside the
leaf's base schema range — the profile is always the stricter
constraint.

## 2. Profiles (fixed BEFORE any generation)

- **P911 vmi ospf core standard**: (1) cost value cap 10000;
  (2) dead-interval floor 10; (3) hello-interval multiple of 5;
  (4) priority exactly 100.
- **P912 vmi ospf dynamic standard**: (1) cost dynamic default
  cap 20000; (2) cost dynamic hysteresis percent floor 10;
  (3) cost dynamic hysteresis threshold multiple of 10;
  (4) cost dynamic weight throughput value exactly 50.
- **P913 vmi ospf process standard**: (1) process-id cost value
  cap 20000; (2) process-id dead-interval floor 20;
  (3) process-id hello-interval multiple of 10;
  (4) process-id packet-size exactly 1500.
- **P914 vmi ospf timers standard**: (1) retransmit-interval
  cap 5000; (2) transmit-delay floor 5; (3) manet link-metrics
  value multiple of 100; (4) multi-area cost exactly 500.
- **P915 vmi ospf ipv4 standard**: (1) process-id ipv4 cost
  value cap 30000; (2) process-id ipv4 dead-interval floor 30;
  (3) process-id ipv4 retransmit-interval multiple of 5;
  (4) process-id priority exactly 200.
- **P916 vmi ospf ipv6 standard**: (1) process-id ipv6
  hello-interval cap 40000; (2) process-id ipv6 packet-size
  floor 1000; (3) process-id ipv6 priority multiple of 5;
  (4) process-id ipv6 transmit-delay exactly 25.

Holdout profiles (generated FIRST; every rule re-predicates a
train leaf with a different predicate/threshold):

- **P917 vmi ospf holdout standard**: (1) cost value multiple
  of 1000; (2) priority floor 50; (3) process-id packet-size
  multiple of 100; (4) cost dynamic weight throughput value
  exactly 75.
- **P918 vmi ospf holdout process standard**: (1) process-id
  cost value multiple of 1000; (2) process-id priority cap 100;
  (3) process-id ipv6 packet-size cap 8000; (4) cost dynamic
  hysteresis percent exactly 25.

Leaf accounting: train rules touch 24 leaf-slots over 24
distinct range leaves (no reuse anywhere in train). Holdout
rules touch 8 further leaf-slots over 8 of the train leaves,
each with a different predicate and/or threshold from its train
rules. Within-profile leaf-disjointness holds for all eight
profiles (4 distinct leaves each).

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v251** — RS from P917/P918 only, split
   `held_out_v251`, zero prompt overlap against every v1–v250
   file, gated in-generator.
2. **RS vmi ospfv3** — profiles P911–P916 (part `rs_vmiospf`).
3. **Finalize** — additions assembly, manifest_v251_addendum
   with strict coverage before/after, BUILD_V251_LOG
   completion, git freeze check on v1–v250 files.

Split quota: RS tranches v23–v249 used quota 24 for the
360-record RS part (realized train 335 / dev 25); carried
unchanged.

Every batch: generate → prompt dedupe → independent
verification (fresh checker per batch) → BUILD_V251_LOG.md
entry → commit, direct to main. No "Co-Authored-By: Muse"
trailer. Publishing: push to origin + coverage Pages refresh
is authorized (Avinash, 2026-12-02); the slm.aag1091.com
public-log clone is NOT touched in this tranche. Hugging Face
publishing still waits.

Generator: `gen_corpus_v251.py` (adapted from gen_corpus_v249.py;
disclosed adaptations: scope vmi interface-native → vmi ospfv3,
version v249 → v251 throughout, supply v248 → v250, profile ids
P903–P908/P909/P910 → P911–P916 train / P917/P918 holdout, part
name rs_vmi → rs_vmiospf, profile function _rs_profiles249 →
_rs_profiles251, finalize base-file set extended through v250,
coverage dir v249cov → v251cov, tranche 246 → 248, RS precedent
lists extended through v249, and the finalize blocker text
updated for the v250 probe (103 ospfv3 GO classes, 99 range)
plus the PCS_PARENT_MUST blocker carried since v235).
The adapted generator is diffed against gen_corpus_v249.py
(normalizing the renamed tokens) before any generation; the
only differences are the intended version/scope/profile changes
above.
Verifiers: `verify_v251_common.py`, `verify_v251_holdout.py`,
`verify_v251_rs.py` (adapted from the v249 verifiers, same token
changes; part name updated).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson
  library → PM-only. The same absence holds for the
  modules/classes documented in v61/v65/v72/v76/v78/v80/v84/
  v86/v88/v90/v92/v93 and the 4 NO-GO classes of the v248
  probe. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST** (v235): Port-channel-subinterface ground
  stays blocked under the chain-only method, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v251

With v251 the vmi ospfv3 subtree has full IV/SR/TE/RS depth
over the v250 range supply (RS over 24 of 99 range leaves,
leaf-disjoint) and the vmi tree is complete on the current
probe map. What remains: the other remaining non-reserved
single-level interface list types (LISP, Multilink, Vif,
overlay and smaller types, same method), cross-family
compositions, or a planned companion-state methodology
extension for the Port-channel-subinterface ground. This
tranche launches NO training; v251 records land in later
snapshots.
