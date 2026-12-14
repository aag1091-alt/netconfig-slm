# Corpus v289 plan — DEPTH tranche 286 (RS, Port-channel-subinterface profiles, ninth pass)

Status: written 2026-12-14 BEFORE any v289 generation, by the hourly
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
next 24, v283 over a further 24, v284 over a further 24, v285
over a further 24, v286 over a further 24, v287 over a further
24, and v288 over a further 24. This tranche is the NINTH RS pass:
RS over the next 24 distinct range classes of the same v280
supply (disjoint from v281's, v282's, v283's, v284's, v285's,
v286's, v287's and v288's 192 by construction — the §1 selection
excludes every v281–v288 leaf, machine-checked in the
derivation), following the same established RS method:
hand-authored deployment profiles embedded in the prompt, each
rule a simple declarative predicate over one v280-ground range
leaf, 15 questions per rule, verdicts computed by the predicate
in the generator and re-evaluated independently by fresh checker
code that parses the rule text and the tested value back out of
the prompt. RS records carry `validation: {tool: none}` — no
yangson arbitration applies to profile rules (v23–v288 RS
precedent); the base schema facts (ranges) come from pyang only,
via `gen_corpus_v4.wide_facts` / the v280 generator's `classes()`
table, and every rule's source path is a real constrained fact
in that supply (re-verified 2026-12-14, §1 — the v280 derivation
re-run this run in the RS form: exactly 285 classes, 238 range /
47 enumeration, 187 SR/TE-eligible, 0 PRE_EXCLUDED; all 24
selected range paths present in the wide facts with types
identical to the §1 values, must/when-free on every leaf, AND
present in the v280 train/dev/holdout records; derive_v289.py +
derive_out in hidden_files/v289probe/, ALL_CLASSES_OK True).
Supply note: the v280 GO set carries **238 range classes**
(plus 47 enumeration classes, which are NOT RS targets in this
tranche — numeric predicates only, the v271 convention; the
enumeration classes keep their v280 IV/SR/TE depth). The
standard 6-profile × 4-rule train shape (24 rule slots)
therefore runs over 24 distinct range leaves selected in §1;
the remaining 22 range leaves (46 not RS-targeted in v288,
minus this tranche's 24) keep their v280 IV/SR/TE depth
and are NOT RS targets in this tranche (the v91/v96 precedent:
24 slots over a larger supply, remainder disclosed, not
padded). Selection rule for this pass (unchanged from v288):
in `classes()` table order, single (non-union) ranges with
width at least 6, ADMITTING prompt nouns whose digits are
protocol-inherent or schema-inherent list-position suffixes
(v3, md5, ipv6, l2, precedence-value1..8 — spelled exactly as
in the schema; the ospfv3 RS tranches are the precedent).
Excluded at plan time under this rule: `ip/igmp/version`
(uint8 1..3, width 2 — below the width-≥6 floor), the 6
private-vlan primary/secondary-range leaves (true multi-range
unions `2..1001 | 1006..4094` — a single-range predicate cannot
state the base range faithfully), and the typedef-chained
cos/exp leaves (chained typedef ranges are not single pyang
ranges in the classes() table form used by every prior RS
pass). The eight precedence-value leaves carry the small base
range uint8 0..7 (width 7, above the floor); their rules in
this tranche use cap/floor/exactly predicates only — no
multiple predicate is authored over a 0..7 leaf, because the
established 15-value multiple pattern cannot stay inside that
range. Every profile targets 4 DISTINCT leaves (the v23
guard). No pair rules are authored in this tranche: all rules
are standalone cap/floor/multiple/exactly predicates (the
v271 precedent). Holdout profiles re-predicate single-use
train leaves with different predicates, thresholds and
question values (the v23 precedent), so holdout prompts are
disjoint from train prompts by construction as well as by the
zero-overlap gate. No Codex gate.
Corpus v1–v288 files are FROZEN. All v289 work lands as new
files: `gen_corpus_v289.py`, `corpus/parts_v289/`,
`corpus/train_v289_additions.jsonl`,
`corpus/dev_v289_additions.jsonl`, `corpus/holdout_v289.jsonl`,
`corpus/BUILD_V289_LOG.md`, `corpus/manifest_v289_addendum.json`,
`verify_v289_rs.py`, `verify_v289_holdout.py`,
`verify_v289_common.py`. This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots.

Baseline (verified 2026-12-14 by line count / manifest
accounting): corpus total **204,449 train**, dev 12,970,
holdouts total 40,967. Coverage after v288 (strict,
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
records, none among the 192 v281–v288 RS leaves, and the 24 are
exactly the next 24 eligible classes in table order after the
v288 selection under the selection rule above — machine-checked
in derive_v289.py). Prompt nouns spell protocol-inherent digits
as in the schema (see the selection rule above). All paths are
under the nested list prefix
`/native/interface/Port-channel-subinterface/Port-channel`.

- `ospfv3/process-id/ipv6/multi-area-config/multi-area-id-cost/cost` — uint32 1..65535
- `ospfv3/process-id/ipv6/multi-area/cost` — uint32 1..65535
- `ospfv3/process-id/ipv6/packet-size` — uint32 576..10000
- `ospfv3/process-id/ipv6/priority` — uint8 0..255
- `ospfv3/process-id/ipv6/retransmit-interval` — uint32 1..65535
- `ospfv3/process-id/ipv6/transmit-delay` — uint32 1..65535
- `ospfv3/process-id/manet/peering/link-metrics-config/link-metrics-value` — uint32 0..65535
- `ospfv3/process-id/multi-area-config/multi-area-id-cost/cost` — uint32 1..65535
- `ospfv3/process-id/multi-area/cost` — uint32 1..65535
- `ospfv3/process-id/packet-size` — uint32 576..10000
- `ospfv3/process-id/priority` — uint8 0..255
- `ospfv3/process-id/retransmit-interval` — uint32 1..65535
- `ospfv3/process-id/transmit-delay` — uint32 1..65535
- `ospfv3/retransmit-interval` — uint32 1..65535
- `ospfv3/transmit-delay` — uint32 1..65535
- `plim/qos/input/map/ip/precedence/precedence-value1` — uint8 0..7
- `plim/qos/input/map/ip/precedence/precedence-value2` — uint8 0..7
- `plim/qos/input/map/ip/precedence/precedence-value3` — uint8 0..7
- `plim/qos/input/map/ip/precedence/precedence-value4` — uint8 0..7
- `plim/qos/input/map/ip/precedence/precedence-value5` — uint8 0..7
- `plim/qos/input/map/ip/precedence/precedence-value6` — uint8 0..7
- `plim/qos/input/map/ip/precedence/precedence-value7` — uint8 0..7
- `plim/qos/input/map/ip/precedence/precedence-value8` — uint8 0..7
- `srr-queue/bandwidth/share/weight1` — uint8 1..255

NOT RS targets in this tranche: the other 22 range classes
and all 47 enumeration classes of the v280 GO set — they keep
their v280 IV/SR/TE depth. The 55 NO-GO classes of the v280
companion probe stay excluded at plan time.

Predicate vocabulary (v271 style): cap, floor, multiple,
exactly. Every tested value lies inside the leaf's base schema
range — the profile is always the stricter constraint.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P1093/P1094 v288
holdout — verified by a corpus-wide profile-id scan this run,
highest in use = P1094).
v289 train = **P1095–P1100**; v289 holdout = **P1101/P1102**
(reserved — never in any train/dev record; the generator
asserts this).
Train profiles (4 rules × 15 = 60 each, 360 total). Leaf
letters: A = ospfv3 process-id ipv6 multi-area-config
multi-area-id-cost cost, B = ospfv3 process-id ipv6 multi-area
cost, C = ospfv3 process-id ipv6 packet-size, D = ospfv3
process-id ipv6 priority, E = ospfv3 process-id ipv6
retransmit-interval, F = ospfv3 process-id ipv6 transmit-delay,
G = ospfv3 process-id manet peering link-metrics-config
link-metrics-value, H = ospfv3 process-id multi-area-config
multi-area-id-cost cost, I = ospfv3 process-id multi-area cost,
J = ospfv3 process-id packet-size, K = ospfv3 process-id
priority, L = ospfv3 process-id retransmit-interval, M =
ospfv3 process-id transmit-delay, N = ospfv3
retransmit-interval, O = ospfv3 transmit-delay, P = plim qos
input map ip precedence precedence-value1, Q = plim qos input
map ip precedence precedence-value2, R = plim qos input map ip
precedence precedence-value3, S = plim qos input map ip
precedence precedence-value4, T = plim qos input map ip
precedence precedence-value5, U = plim qos input map ip
precedence precedence-value6, V = plim qos input map ip
precedence precedence-value7, W = plim qos input map ip
precedence precedence-value8, X = srr-queue bandwidth share
weight1.

- **P1095 Port-channel-subinterface ospfv3 process-id ipv6 multi-area packet priority standard**: (1) A cap
  30000; (2) B floor 1000; (3) C multiple of 1000; (4) D exactly
  100.
- **P1096 Port-channel-subinterface ospfv3 process-id ipv6 interval manet multi-area standard**: (1) E cap
  40000; (2) F floor 1000; (3) G multiple of 100; (4) H exactly
  5000.
- **P1097 Port-channel-subinterface ospfv3 process-id multi-area packet priority interval standard**: (1) I cap
  30000; (2) J floor 1000; (3) K multiple of 10; (4) L exactly
  5000.
- **P1098 Port-channel-subinterface ospfv3 interval precedence-value1 standard**: (1) M cap
  40000; (2) N floor 1000; (3) O exactly 5000; (4) P cap 5.
- **P1099 Port-channel-subinterface plim qos precedence-value2-5 standard**: (1) Q cap
  6; (2) R floor 2; (3) S exactly 4; (4) T cap 5.
- **P1100 Port-channel-subinterface plim qos precedence-value6-8 srr-queue weight standard**: (1) U floor
  2; (2) V cap 5; (3) W exactly 3; (4) X exactly 100.

Holdout profiles (4 rules × 15 = 60 each, 120 total; generated
FIRST; every rule re-predicates a single-use train leaf with a
different predicate/threshold from its train rule — the v23
precedent):

- **P1101 Port-channel-subinterface holdout standard**: (1) A floor
  100; (2) D cap 200; (3) I cap 50000; (4) K floor 10.
- **P1102 Port-channel-subinterface holdout second standard**: (1) C
  cap 5000; (2) P floor 2; (3) X cap 200; (4) G floor 1000.

Leaf accounting: train rules touch 24 leaf-slots over 24
distinct range leaves (every leaf exactly 1 slot). Holdout
rules touch 8 further leaf-slots over 8 distinct single-use
train leaves, each with a different predicate and threshold
from its train rule. The other 22 range leaves and the 47
enumeration classes are disclosed above as not RS targets.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v289** — RS from P1101/P1102 only, split
   `held_out_v289`, zero prompt overlap against every v1–v288
   file, gated in-generator.
2. **RS Port-channel-subinterface** — profiles P1095–P1100 (part
   `rs_pcsub`).
3. **Finalize** — additions assembly, manifest_v289_addendum
   with strict coverage before/after, BUILD_V289_LOG
   completion, git freeze check on v1–v288 files.

Split quota: RS tranches v23–v288 used quota 24 for the
360-record RS part (realized train 335 / dev 25); carried
unchanged.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V289_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

Generator: `gen_corpus_v289.py` (adapted from
gen_corpus_v288.py; disclosed adaptations: version v288 → v289
throughout, profile ids P1087–P1092/P1093/P1094 →
P1095–P1100 train / P1101/P1102 holdout, profile functions
_rs_profiles288/_rs_profiles_holdout288 → _rs_profiles289/
_rs_profiles_holdout289, the 24 v288 source paths replaced with
the 24 ninth-pass range-class paths of §1 and the §2 profile
design (predicates, thresholds and question values) authored
for those ranges, finalize base-file set extended through
v288, coverage dir v288cov → v289cov, tranche 285 → 286, RS
precedent lists extended through v288, the finalize blocker
text updated for the ninth RS pass). The adapted generator is
diffed against gen_corpus_v288.py (normalizing the renamed
tokens) before any generation; the only differences are the
intended version/profile changes above.
Verifiers: `verify_v289_common.py`, `verify_v289_holdout.py`,
`verify_v289_rs.py` (adapted from the v288 verifiers, same token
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

## 5. After v289

With v289 the Port-channel-subinterface tree has RS depth over
216 of the 238 v280 range classes cumulatively (24 each in
v281, v282, v283, v284, v285, v286, v287, v288 and here), with
the other 22 range classes and the 47 enumeration classes
keeping their v280 IV/SR/TE depth. What remains: one further
partial RS pass over the 4 range classes still eligible under
this pass's selection rule (srr-queue share weight2/weight3/
weight4 and the switchport priority extend cos leaf — a
smaller-than-standard tranche shape, since 4 leaves fill only
one 4-rule profile), the width-2 / multi-range /
typedef-chained leaves (18, excluded until a rule covers
them), cross-family compositions, or the
L2LISP-subinterface / MFR-subinterface ground (blocked,
Avinash's word required).
This tranche launches NO training; v289 records land in later
snapshots.
