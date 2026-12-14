# Corpus v284 plan — DEPTH tranche 281 (RS, Port-channel-subinterface profiles, fourth pass)

Status: written 2026-12-14 BEFORE any v284 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v280 supplied IV/SR/TE depth
over the 285 GO classes of the Port-channel-subinterface tree
under the companion-state extension, v281 supplied RS over the
first 24 selected range classes of that supply, v282 over the
next 24, and v283 over a further 24. This tranche is the FOURTH
RS pass: RS over the next 24 distinct range classes of the same
v280 supply (disjoint from v281's, v282's and v283's 72 by
construction — the §1 selection excludes every v281/v282/v283
leaf, machine-checked in the derivation), following the same
established RS method: hand-authored deployment profiles embedded
in the prompt, each rule a simple declarative predicate over one
v280-ground range leaf, 15 questions per rule, verdicts computed
by the predicate in the generator and re-evaluated independently
by fresh checker code that parses the rule text and the tested
value back out of the prompt. RS records carry
`validation: {tool: none}` — no yangson arbitration applies to
profile rules (v23–v283 RS precedent); the base schema facts
(ranges) come from pyang only, via `gen_corpus_v4.wide_facts` /
the v280 generator's `classes()` table, and every rule's source
path is a real constrained fact in that supply (re-verified
2026-12-14, §1 — the v280 derivation re-run this run in the RS
form: exactly 285 classes, 238 range / 47 enumeration, 187
SR/TE-eligible, 0 PRE_EXCLUDED; all 24 selected range paths
present in the wide facts with types identical to the §1
values, must/when-free on every leaf, AND present in the v280
train/dev/holdout records; derive_v284.py + derive_out in
hidden_files/v284probe/, ALL_CLASSES_OK True).
Supply note: the v280 GO set carries **238 range classes**
(plus 47 enumeration classes, which are NOT RS targets in this
tranche — numeric predicates only, the v271 convention; the
enumeration classes keep their v280 IV/SR/TE depth). The
standard 6-profile × 4-rule train shape (24 rule slots)
therefore runs over 24 distinct range leaves selected in §1;
the remaining 142 range leaves (166 not RS-targeted in v283,
minus this tranche's 24) keep their v280 IV/SR/TE depth
and are NOT RS targets in this tranche (the v91/v96 precedent:
24 slots over a larger supply, remainder disclosed, not
padded). Selection rule for this pass (disclosed — this is the
fresh methodology call the v283 log called for): in `classes()`
table order, single (non-union) ranges with width at least 6,
ADMITTING prompt nouns whose digits are protocol-inherent
(v3, md5, ipv6, l2 — spelled exactly as in the schema; the
ospfv3 RS tranches v96/v107/v117/v127/v137/v147/v157/v167 and
later are the precedent: protocol names keep their digits,
only index-like leaf names were ever spelled out, v267/v271).
Excluded at plan time under this rule: `ip/igmp/version`
(uint8 1..3, width 2 — below the v283 width-≥6 floor), the 6
private-vlan primary/secondary-range leaves (true multi-range
unions `2..1001 | 1006..4094` — a single-range predicate cannot
state the base range faithfully), and the typedef-chained
cos/exp leaves (`ios-types:cos-type range 0..7 -> uint8 range
0..7` and the exp-type analogue — chained typedef ranges are
not single pyang ranges in the classes() table form used by
every prior RS pass). Every profile targets 4 DISTINCT
leaves (the v23 guard). No pair rules are authored in this
tranche: all rules are standalone cap/floor/multiple/exactly
predicates (the v271 precedent). Holdout profiles re-predicate
single-use train leaves with different predicates, thresholds
and question values (the v23 precedent), so holdout prompts are
disjoint from train prompts by construction as well as by the
zero-overlap gate. No Codex gate.
Corpus v1–v283 files are FROZEN. All v284 work lands as new
files: `gen_corpus_v284.py`, `corpus/parts_v284/`,
`corpus/train_v284_additions.jsonl`,
`corpus/dev_v284_additions.jsonl`, `corpus/holdout_v284.jsonl`,
`corpus/BUILD_V284_LOG.md`, `corpus/manifest_v284_addendum.json`,
`verify_v284_rs.py`, `verify_v284_holdout.py`,
`verify_v284_common.py`. This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots.

Baseline (verified 2026-12-14 by line count / manifest
accounting): corpus total **202,774 train**, dev 12,845,
holdouts total 40,367. Coverage after v283 (strict,
v3_coverage.py): **75,194 raw / 39,780 normalized** of
154,052 / 68,250 eligible (goal 77,026 raw = 50%; 75,194 =
97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v280,
so coverage is expected to stay flat — the gain is RS depth,
reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-14)

24 range classes selected from the v280 `classes()` table (the
v280 derivation re-run 2026-12-14: exactly 285 classes, 238
range / 47 enumeration, 187 SR/TE-eligible, 0 PRE_EXCLUDED;
every selected path present in transparent form, type/range
identical to the values below, `must=[]` / `when=[]` on every
leaf by the v280 class filter, all 24 present in the v280
records, none among the 72 v281–v283 RS leaves). Prompt nouns
spell protocol-inherent digits as in the schema (see the
selection rule above). All paths are under the nested
list prefix
`/native/interface/Port-channel-subinterface/Port-channel`.

- `ip/igmp/v3-query-max-response-time` — uint16 1..3175
- `ip/router-ospf/ospf/message-digest-key/md5/auth-type` — uint8 0..7
- `ipv6/nd/ra/interval/interval_sec` — uint16 4..65535
- `ipv6/nd/ra/specific-route/lifetime` — uint32 0..4294967295
- `ipv6/ospf/cost` — uint16 1..65535
- `ipv6/ospf/dead-interval` — uint16 1..65535
- `ipv6/ospf/hello-interval` — uint32 1..65535
- `ipv6/ospf/packet-size` — uint32 576..10000
- `ipv6/ospf/priority` — uint8 0..255
- `ipv6/ospf/process/instance` — uint8 0..31
- `ipv6/ospf/retransmit-interval` — uint32 1..65535
- `ipv6/ospf/transmit-delay` — uint32 1..65535
- `isis/ipv6/fast-reroute/ti-lfa/protection/fast-reroute-tilfa-list/maximum-metric` — uint32 1..4294967295
- `isis/ipv6/fast-reroute/ti-lfa/protection/fast-reroute-tilfa-list/ti-lfa-maximum-metric` — uint32 1..4294967295
- `isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/downstream` — uint16 1..255
- `isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/linecard-disjoint` — uint16 1..255
- `isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/lowest-backup-path-metric` — uint16 1..255
- `isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/node-protecting` — uint16 1..255
- `isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/primary-path` — uint16 1..255
- `isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/secondary-path` — uint16 1..255
- `isis/ipv6/fast-reroute/tie-break/fast-reroute-tie-break-list/tie-break-grouping/srlg-disjoint` — uint16 1..255
- `isis/ipv6/tag` — uint32 1..4294967295
- `l2protocol-tunnel/drop-threshold/cdp/pps_num` — uint16 1..4096
- `l2protocol-tunnel/drop-threshold/lldp/pps_num` — uint16 1..4096

NOT RS targets in this tranche: the other 142 range classes
and all 47 enumeration classes of the v280 GO set — they keep
their v280 IV/SR/TE depth. The 55 NO-GO classes of the v280
companion probe stay excluded at plan time.

Predicate vocabulary (v271 style): cap, floor, multiple,
exactly. Every tested value lies inside the leaf's base schema
range — the profile is always the stricter constraint.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P1053/P1054 v283
holdout — verified by a corpus-wide profile-id scan this run,
highest in use = P1054).
v284 train = **P1055–P1060**; v284 holdout = **P1061/P1062**
(reserved — never in any train/dev record; the generator
asserts this).
Train profiles (4 rules × 15 = 60 each, 360 total). Leaf
letters: A = ip igmp v3-query-max-response-time, B = ip
router-ospf ospf message-digest-key md5 auth-type, C = ipv6 nd
ra interval interval_sec, D = ipv6 nd ra specific-route
lifetime, E = ipv6 ospf cost, F = ipv6 ospf dead-interval, G =
ipv6 ospf hello-interval, H = ipv6 ospf packet-size, I = ipv6
ospf priority, J = ipv6 ospf process instance, K = ipv6 ospf
retransmit-interval, L = ipv6 ospf transmit-delay, M = isis
ipv6 fast-reroute ti-lfa protection fast-reroute-tilfa-list
maximum-metric, N = isis ipv6 fast-reroute ti-lfa protection
fast-reroute-tilfa-list ti-lfa-maximum-metric, O = isis ipv6
fast-reroute tie-break fast-reroute-tie-break-list
tie-break-grouping downstream, P = isis ipv6 fast-reroute
tie-break fast-reroute-tie-break-list tie-break-grouping
linecard-disjoint, Q = isis ipv6 fast-reroute tie-break
fast-reroute-tie-break-list tie-break-grouping
lowest-backup-path-metric, R = isis ipv6 fast-reroute
tie-break fast-reroute-tie-break-list tie-break-grouping
node-protecting, S = isis ipv6 fast-reroute tie-break
fast-reroute-tie-break-list tie-break-grouping primary-path,
T = isis ipv6 fast-reroute tie-break
fast-reroute-tie-break-list tie-break-grouping
secondary-path, U = isis ipv6 fast-reroute tie-break
fast-reroute-tie-break-list tie-break-grouping srlg-disjoint,
V = isis ipv6 tag, W = l2protocol-tunnel drop-threshold cdp
pps_num, X = l2protocol-tunnel drop-threshold lldp pps_num.

- **P1055 Port-channel-subinterface igmp ospf-auth ipv6-nd standard**: (1) A cap
  2000; (2) B floor 4; (3) C multiple of 5; (4) D exactly 1000000.
- **P1056 Port-channel-subinterface ipv6 ospf standard**: (1) E cap
  30000; (2) F floor 100; (3) G multiple of 100; (4) H exactly 1500.
- **P1057 Port-channel-subinterface ipv6 ospf second standard**: (1) I cap
  200; (2) J floor 10; (3) K multiple of 10; (4) L exactly
  100.
- **P1058 Port-channel-subinterface isis ipv6 ti-lfa tie-break standard**: (1) M cap
  1000000000; (2) N floor 1000000; (3) O multiple of 5; (4) P exactly 100.
- **P1059 Port-channel-subinterface isis ipv6 tie-break second standard**: (1) Q cap
  200; (2) R floor 50; (3) S multiple of 10; (4) T exactly
  100.
- **P1060 Port-channel-subinterface isis ipv6 tag l2protocol standard**: (1) U cap
  200; (2) V floor 1000000; (3) W multiple of 100; (4) X exactly
  1000.

Holdout profiles (4 rules × 15 = 60 each, 120 total; generated
FIRST; every rule re-predicates a single-use train leaf with a
different predicate/threshold from its train rule — the v23
precedent):

- **P1061 Port-channel-subinterface holdout standard**: (1) A floor
  1000; (2) E cap 40000; (3) O cap 200; (4) U floor 100.
- **P1062 Port-channel-subinterface holdout second standard**: (1) D
  cap 2000000000; (2) I floor 25; (3) V cap 2000000000; (4) W cap 2000.

Leaf accounting: train rules touch 24 leaf-slots over 24
distinct range leaves (every leaf exactly 1 slot). Holdout
rules touch 8 further leaf-slots over 8 distinct single-use
train leaves, each with a different predicate and threshold
from its train rule. The other 142 range leaves and the 47
enumeration classes are disclosed above as not RS targets.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v284** — RS from P1061/P1062 only, split
   `held_out_v284`, zero prompt overlap against every v1–v283
   file, gated in-generator.
2. **RS Port-channel-subinterface** — profiles P1055–P1060 (part
   `rs_pcsub`).
3. **Finalize** — additions assembly, manifest_v284_addendum
   with strict coverage before/after, BUILD_V284_LOG
   completion, git freeze check on v1–v283 files.

Split quota: RS tranches v23–v283 used quota 24 for the
360-record RS part (realized train 335 / dev 25); carried
unchanged.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V284_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

Generator: `gen_corpus_v284.py` (adapted from
gen_corpus_v283.py; disclosed adaptations: version v283 → v284
throughout, profile ids P1047–P1052/P1053/P1054 →
P1055–P1060 train / P1061/P1062 holdout, profile functions
_rs_profiles283/_rs_profiles_holdout283 → _rs_profiles284/
_rs_profiles_holdout284, the 24 v283 source paths replaced with
the 24 fourth-pass range-class paths of §1 and the §2 profile
design (predicates, thresholds and question values) authored
for those ranges, finalize base-file set extended through
v283, coverage dir v283cov → v284cov, tranche 280 → 281, RS
precedent lists extended through v283, the finalize blocker
text updated for the fourth RS pass). The adapted generator is
diffed against gen_corpus_v283.py (normalizing the renamed
tokens) before any generation; the only differences are the
intended version/profile changes above.
Verifiers: `verify_v284_common.py`, `verify_v284_holdout.py`,
`verify_v284_rs.py` (adapted from the v283 verifiers, same token
changes).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson
  library → PM-only. The same absence holds for the
  modules/classes documented in v61/v65/v72/v76/v78/v80/v84/
  v86/v88/v90/v92/v93, the 21 NO-GO classes of the v270 probe,
  the 34 NO-GO classes of the v272 probe, and the 55 NO-GO
  classes of the v280 companion probe. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST** (v235): RESOLVED for
  Port-channel-subinterface by the v280 companion-state
  extension; remains in force for L2LISP-subinterface and
  MFR-subinterface, whose companion parents are reserved
  holdout lists, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v284

With v284 the Port-channel-subinterface tree has RS depth over
96 of the 238 v280 range classes cumulatively (24 each in
v281, v282, v283 and here), with the other 142 range classes
and the 47 enumeration classes keeping their v280 IV/SR/TE
depth. What remains: further RS passes over the remaining
range classes under this pass's selection rule (the bulk are
ospfv3-subtree classes with protocol-inherent digits, now
admitted; the width-2, multi-range and typedef-chained leaves
stay excluded until a rule covers them), cross-family
compositions, or the L2LISP-subinterface / MFR-subinterface
ground (blocked, Avinash's word required).
This tranche launches NO training; v284 records land in later
snapshots.
