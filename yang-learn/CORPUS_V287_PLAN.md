# Corpus v287 plan — DEPTH tranche 284 (RS, Port-channel-subinterface profiles, seventh pass)

Status: written 2026-12-14 BEFORE any v287 generation, by the hourly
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
over a further 24, and v286 over a further 24. This tranche is
the SEVENTH RS pass: RS over the next 24 distinct range classes
of the same v280 supply (disjoint from v281's, v282's, v283's,
v284's, v285's and v286's 144 by construction — the §1 selection
excludes every v281–v286 leaf, machine-checked in the
derivation), following the same established RS method:
hand-authored deployment profiles embedded in the prompt, each
rule a simple declarative predicate over one v280-ground range
leaf, 15 questions per rule, verdicts computed by the predicate
in the generator and re-evaluated independently by fresh checker
code that parses the rule text and the tested value back out of
the prompt. RS records carry `validation: {tool: none}` — no
yangson arbitration applies to profile rules (v23–v286 RS
precedent); the base schema facts (ranges) come from pyang only,
via `gen_corpus_v4.wide_facts` / the v280 generator's `classes()`
table, and every rule's source path is a real constrained fact
in that supply (re-verified 2026-12-14, §1 — the v280 derivation
re-run this run in the RS form: exactly 285 classes, 238 range /
47 enumeration, 187 SR/TE-eligible, 0 PRE_EXCLUDED; all 24
selected range paths present in the wide facts with types
identical to the §1 values, must/when-free on every leaf, AND
present in the v280 train/dev/holdout records; derive_v287.py +
derive_out in hidden_files/v287probe/, ALL_CLASSES_OK True).
Supply note: the v280 GO set carries **238 range classes**
(plus 47 enumeration classes, which are NOT RS targets in this
tranche — numeric predicates only, the v271 convention; the
enumeration classes keep their v280 IV/SR/TE depth). The
standard 6-profile × 4-rule train shape (24 rule slots)
therefore runs over 24 distinct range leaves selected in §1;
the remaining 70 range leaves (94 not RS-targeted in v286,
minus this tranche's 24) keep their v280 IV/SR/TE depth
and are NOT RS targets in this tranche (the v91/v96 precedent:
24 slots over a larger supply, remainder disclosed, not
padded). Selection rule for this pass (unchanged from v286):
in `classes()` table order, single (non-union) ranges with
width at least 6, ADMITTING prompt nouns whose digits are
protocol-inherent (v3, md5, ipv6, l2 — spelled exactly as in
the schema; the ospfv3 RS tranches are the precedent).
Excluded at plan time under this rule: `ip/igmp/version`
(uint8 1..3, width 2 — below the width-≥6 floor), the 6
private-vlan primary/secondary-range leaves (true multi-range
unions `2..1001 | 1006..4094` — a single-range predicate cannot
state the base range faithfully), and the typedef-chained
cos/exp leaves (chained typedef ranges are not single pyang
ranges in the classes() table form used by every prior RS
pass). Every profile targets 4 DISTINCT leaves (the v23
guard). No pair rules are authored in this tranche: all rules
are standalone cap/floor/multiple/exactly predicates (the
v271 precedent). Holdout profiles re-predicate single-use
train leaves with different predicates, thresholds and
question values (the v23 precedent), so holdout prompts are
disjoint from train prompts by construction as well as by the
zero-overlap gate. No Codex gate.
Corpus v1–v286 files are FROZEN. All v287 work lands as new
files: `gen_corpus_v287.py`, `corpus/parts_v287/`,
`corpus/train_v287_additions.jsonl`,
`corpus/dev_v287_additions.jsonl`, `corpus/holdout_v287.jsonl`,
`corpus/BUILD_V287_LOG.md`, `corpus/manifest_v287_addendum.json`,
`verify_v287_rs.py`, `verify_v287_holdout.py`,
`verify_v287_common.py`. This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots.

Baseline (verified 2026-12-14 by line count / manifest
accounting): corpus total **203,779 train**, dev 12,920,
holdouts total 40,727. Coverage after v286 (strict,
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
records, none among the 144 v281–v286 RS leaves, and the 24 are
exactly the next 24 eligible classes in table order after the
v286 selection under the selection rule above — machine-checked
in derive_v287.py). Prompt nouns spell protocol-inherent digits
as in the schema (see the selection rule above). All paths are
under the nested list prefix
`/native/interface/Port-channel-subinterface/Port-channel`.

- `ospfv3/process-id/cost/dynamic/weight/throughput/value` — uint8 0..100
- `ospfv3/process-id/cost/value` — uint32 1..65535
- `ospfv3/process-id/dead-interval` — uint16 1..65535
- `ospfv3/process-id/hello-interval` — uint32 1..65535
- `ospfv3/process-id/ipv4/cost-config/dynamic/default` — uint32 0..65535
- `ospfv3/process-id/ipv4/cost-config/dynamic/hysteresis/percent` — uint8 1..100
- `ospfv3/process-id/ipv4/cost-config/dynamic/hysteresis/threshold` — uint32 0..65535
- `ospfv3/process-id/ipv4/cost-config/dynamic/weight/L2-factor/value` — uint8 0..100
- `ospfv3/process-id/ipv4/cost-config/dynamic/weight/latency/value` — uint8 0..100
- `ospfv3/process-id/ipv4/cost-config/dynamic/weight/resources/value` — uint8 0..100
- `ospfv3/process-id/ipv4/cost-config/dynamic/weight/throughput/value` — uint8 0..100
- `ospfv3/process-id/ipv4/cost-config/value` — uint32 1..65535
- `ospfv3/process-id/ipv4/cost/dynamic/default` — uint32 0..65535
- `ospfv3/process-id/ipv4/cost/dynamic/hysteresis/percent` — uint8 1..100
- `ospfv3/process-id/ipv4/cost/dynamic/hysteresis/threshold` — uint32 0..65535
- `ospfv3/process-id/ipv4/cost/dynamic/weight/L2-factor/value` — uint8 0..100
- `ospfv3/process-id/ipv4/cost/dynamic/weight/latency/value` — uint8 0..100
- `ospfv3/process-id/ipv4/cost/dynamic/weight/resources/value` — uint8 0..100
- `ospfv3/process-id/ipv4/cost/dynamic/weight/throughput/value` — uint8 0..100
- `ospfv3/process-id/ipv4/cost/value` — uint32 1..65535
- `ospfv3/process-id/ipv4/dead-interval` — uint16 1..65535
- `ospfv3/process-id/ipv4/hello-interval` — uint32 1..65535
- `ospfv3/process-id/ipv4/manet/peering/link-metrics-config/link-metrics-value` — uint32 0..65535
- `ospfv3/process-id/ipv4/multi-area-config/multi-area-id-cost/cost` — uint32 1..65535

NOT RS targets in this tranche: the other 70 range classes
and all 47 enumeration classes of the v280 GO set — they keep
their v280 IV/SR/TE depth. The 55 NO-GO classes of the v280
companion probe stay excluded at plan time.

Predicate vocabulary (v271 style): cap, floor, multiple,
exactly. Every tested value lies inside the leaf's base schema
range — the profile is always the stricter constraint.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P1077/P1078 v286
holdout — verified by a corpus-wide profile-id scan this run,
highest in use = P1078).
v287 train = **P1079–P1084**; v287 holdout = **P1085/P1086**
(reserved — never in any train/dev record; the generator
asserts this).
Train profiles (4 rules × 15 = 60 each, 360 total). Leaf
letters: A = ospfv3 process-id cost dynamic weight throughput
value, B = ospfv3 process-id cost value, C = ospfv3 process-id
dead-interval, D = ospfv3 process-id hello-interval, E =
ospfv3 process-id ipv4 cost-config dynamic default, F =
ospfv3 process-id ipv4 cost-config dynamic hysteresis
percent, G = ospfv3 process-id ipv4 cost-config dynamic
hysteresis threshold, H = ospfv3 process-id ipv4 cost-config
dynamic weight L2-factor value, I = ospfv3 process-id ipv4
cost-config dynamic weight latency value, J = ospfv3
process-id ipv4 cost-config dynamic weight resources value,
K = ospfv3 process-id ipv4 cost-config dynamic weight
throughput value, L = ospfv3 process-id ipv4 cost-config
value, M = ospfv3 process-id ipv4 cost dynamic default, N =
ospfv3 process-id ipv4 cost dynamic hysteresis percent, O =
ospfv3 process-id ipv4 cost dynamic hysteresis threshold, P =
ospfv3 process-id ipv4 cost dynamic weight L2-factor value,
Q = ospfv3 process-id ipv4 cost dynamic weight latency value,
R = ospfv3 process-id ipv4 cost dynamic weight resources
value, S = ospfv3 process-id ipv4 cost dynamic weight
throughput value, T = ospfv3 process-id ipv4 cost value, U =
ospfv3 process-id ipv4 dead-interval, V = ospfv3 process-id
ipv4 hello-interval, W = ospfv3 process-id ipv4 manet peering
link-metrics-config link-metrics-value, X = ospfv3 process-id
ipv4 multi-area-config multi-area-id-cost cost.

- **P1079 Port-channel-subinterface ospfv3 process-id throughput cost interval standard**: (1) A cap
  75; (2) B floor 1000; (3) C multiple of 100; (4) D exactly
  5000.
- **P1080 Port-channel-subinterface ospfv3 process-id ipv4 cost-config standard**: (1) E cap
  30000; (2) F floor 25; (3) G multiple of 100; (4) H exactly
  50.
- **P1081 Port-channel-subinterface ospfv3 process-id ipv4 cost-config weight value standard**: (1) I cap
  75; (2) J floor 25; (3) K multiple of 10; (4) L exactly
  1000.
- **P1082 Port-channel-subinterface ospfv3 process-id ipv4 cost dynamic standard**: (1) M cap
  40000; (2) N floor 50; (3) O multiple of 100; (4) P exactly
  50.
- **P1083 Port-channel-subinterface ospfv3 process-id ipv4 cost dynamic weight value standard**: (1) Q cap
  75; (2) R floor 25; (3) S multiple of 10; (4) T exactly
  1000.
- **P1084 Port-channel-subinterface ospfv3 process-id ipv4 interval manet standard**: (1) U cap
  30000; (2) V floor 1000; (3) W multiple of 100; (4) X exactly
  5000.

Holdout profiles (4 rules × 15 = 60 each, 120 total; generated
FIRST; every rule re-predicates a single-use train leaf with a
different predicate/threshold from its train rule — the v23
precedent):

- **P1085 Port-channel-subinterface holdout standard**: (1) A floor
  10; (2) C cap 40000; (3) M cap 50000; (4) Q floor 10.
- **P1086 Port-channel-subinterface holdout second standard**: (1) B
  cap 2000; (2) L floor 100; (3) T cap 50000; (4) X floor 100.

Leaf accounting: train rules touch 24 leaf-slots over 24
distinct range leaves (every leaf exactly 1 slot). Holdout
rules touch 8 further leaf-slots over 8 distinct single-use
train leaves, each with a different predicate and threshold
from its train rule. The other 70 range leaves and the 47
enumeration classes are disclosed above as not RS targets.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v287** — RS from P1085/P1086 only, split
   `held_out_v287`, zero prompt overlap against every v1–v286
   file, gated in-generator.
2. **RS Port-channel-subinterface** — profiles P1079–P1084 (part
   `rs_pcsub`).
3. **Finalize** — additions assembly, manifest_v287_addendum
   with strict coverage before/after, BUILD_V287_LOG
   completion, git freeze check on v1–v286 files.

Split quota: RS tranches v23–v286 used quota 24 for the
360-record RS part (realized train 335 / dev 25); carried
unchanged.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V287_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

Generator: `gen_corpus_v287.py` (adapted from
gen_corpus_v286.py; disclosed adaptations: version v286 → v287
throughout, profile ids P1071–P1076/P1077/P1078 →
P1079–P1084 train / P1085/P1086 holdout, profile functions
_rs_profiles286/_rs_profiles_holdout286 → _rs_profiles287/
_rs_profiles_holdout287, the 24 v286 source paths replaced with
the 24 seventh-pass range-class paths of §1 and the §2 profile
design (predicates, thresholds and question values) authored
for those ranges, finalize base-file set extended through
v286, coverage dir v286cov → v287cov, tranche 283 → 284, RS
precedent lists extended through v286, the finalize blocker
text updated for the seventh RS pass). The adapted generator is
diffed against gen_corpus_v286.py (normalizing the renamed
tokens) before any generation; the only differences are the
intended version/profile changes above.
Verifiers: `verify_v287_common.py`, `verify_v287_holdout.py`,
`verify_v287_rs.py` (adapted from the v286 verifiers, same token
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

## 5. After v287

With v287 the Port-channel-subinterface tree has RS depth over
168 of the 238 v280 range classes cumulatively (24 each in
v281, v282, v283, v284, v285, v286 and here), with the other
70 range classes and the 47 enumeration classes keeping their
v280 IV/SR/TE depth. What remains: further RS passes over the
remaining range classes under this pass's selection rule (the
bulk are ospfv3-subtree classes with protocol-inherent digits,
now admitted; the width-2, multi-range and typedef-chained
leaves stay excluded until a rule covers them), cross-family
compositions, or the L2LISP-subinterface / MFR-subinterface
ground (blocked, Avinash's word required).
This tranche launches NO training; v287 records land in later
snapshots.
