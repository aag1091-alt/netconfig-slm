# Corpus v281 plan — DEPTH tranche 278 (RS, Port-channel-subinterface profiles)

Status: written 2026-12-14 BEFORE any v281 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v280 supplied IV/SR/TE depth
over the 285 GO classes of the Port-channel-subinterface tree
under the companion-state extension and explicitly deferred RS to
this tranche (the v278→v279 pattern). This tranche supplies that
RS: hand-authored deployment profiles embedded in the prompt,
each rule a simple declarative predicate over one v280-ground
range leaf, 15 questions per rule, verdicts computed by the
predicate in the generator and re-evaluated independently by
fresh checker code that parses the rule text and the tested
value back out of the prompt. RS records carry
`validation: {tool: none}` — no yangson arbitration applies to
profile rules (v23–v279 RS precedent); the base schema facts
(ranges) come from pyang only, via `gen_corpus_v4.wide_facts` /
the v280 generator's `classes()` table, and every rule's source
path is a real constrained fact in that supply (re-verified
2026-12-14, §1 — the v280 derivation re-run this run in the RS
form: exactly 285 classes, 238 range / 47 enumeration, 187
SR/TE-eligible, 0 PRE_EXCLUDED; all 24 selected range paths
present in the wide facts with types identical to the §1
values, must/when-free on every leaf, AND present in the v280
train/dev/holdout records; derive_v281.py + derive_out in
hidden_files/v281probe/, ALL_CLASSES_OK True).
Supply note: the v280 GO set carries **238 range classes**
(plus 47 enumeration classes, which are NOT RS targets in this
tranche — numeric predicates only, the v271 convention; the
enumeration classes keep their v280 IV/SR/TE depth). The
standard 6-profile × 4-rule train shape (24 rule slots)
therefore runs over 24 distinct range leaves selected in §1;
the remaining 214 range leaves keep their v280 IV/SR/TE depth
and are NOT RS targets in this tranche (the v91/v96 precedent:
24 slots over a larger supply, remainder disclosed, not
padded). Every profile targets 4 DISTINCT leaves (the v23
guard). No pair rules are authored in this tranche: all rules
are standalone cap/floor/multiple/exactly predicates (the v271
precedent). Holdout profiles re-predicate single-use train
leaves with different predicates, thresholds and question
values (the v23 precedent), so holdout prompts are disjoint
from train prompts by construction as well as by the
zero-overlap gate. No Codex gate.
Corpus v1–v280 files are FROZEN. All v281 work lands as new
files: `gen_corpus_v281.py`, `corpus/parts_v281/`,
`corpus/train_v281_additions.jsonl`,
`corpus/dev_v281_additions.jsonl`, `corpus/holdout_v281.jsonl`,
`corpus/BUILD_V281_LOG.md`, `corpus/manifest_v281_addendum.json`,
`verify_v281_rs.py`, `verify_v281_holdout.py`,
`verify_v281_common.py`. This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots.

Baseline (verified 2026-12-14 by line count / manifest
accounting): corpus total **201,769 train**, dev 12,770,
holdouts total 40,007. Coverage after v280 (strict,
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
records). Prompt nouns are digit-free (the v271 lesson): no
selected noun carries a digit. All paths are under the nested
list prefix
`/native/interface/Port-channel-subinterface/Port-channel`.

- `backup/interface/CEM-ACR` — uint8 0..255
- `carrier-delay/msec` — uint16 0..1000
- `carrier-delay/seconds` — uint8 0..60
- `carrier-delay/down/msec` — uint16 0..1000
- `carrier-delay/up/seconds` — uint8 0..60
- `energywise/level/recurrence/importance/range` — uint16 1..100
- `ip/igmp/last-member-query-interval` — uint16 100..25500
- `ip/igmp/limit-container/limit` — uint16 1..64000
- `ip/igmp/proxy-report-interval` — uint16 1..18000
- `ip/igmp/querier-timeout` — uint16 60..300
- `ip/igmp/query-interval` — uint16 1..18000
- `ip/igmp/query-max-response-time` — uint16 1..25
- `ip/router-ospf/ospf/cost` — uint16 1..65535
- `ip/router-ospf/ospf/dead-interval` — uint16 1..65535
- `ip/router-ospf/ospf/hello-interval` — uint32 1..65535
- `ip/router-ospf/ospf/message-digest-key/id` — uint8 1..255
- `ip/router-ospf/ospf/packet-size` — uint32 576..10000
- `ip/router-ospf/ospf/priority` — uint8 0..255
- `isis/priority/priority-list/value` — uint8 0..127
- `isis/isis-lan/hello-multiplier-lan/hello-multiplier/value` — uint16 3..1000
- `mpls/ldp/igp/sync/delay` — uint8 5..60
- `plim/qos/input/weight` — uint16 40..10000
- `switchport-config/switchport/port-security-config/port-security/aging/time` — uint16 1..1440
- `switchport-config/switchport/trunk/native/vlan/vlan-id` — uint16 1..4094

NOT RS targets in this tranche: the other 214 range classes
and all 47 enumeration classes of the v280 GO set — they keep
their v280 IV/SR/TE depth. The 55 NO-GO classes of the v280
companion probe stay excluded at plan time.

Predicate vocabulary (v271 style): cap, floor, multiple,
exactly. Every tested value lies inside the leaf's base schema
range — the profile is always the stricter constraint.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P1029/P1030 v279
holdout; v280 authored no RS profiles — verified by a
corpus-wide profile-id scan this run, highest in use = P1030).
v281 train = **P1031–P1036**; v281 holdout = **P1037/P1038**
(reserved — never in any train/dev record; the generator
asserts this).
Train profiles (4 rules × 15 = 60 each, 360 total). Leaf
letters: A = backup interface CEM-ACR, B = carrier-delay msec,
C = carrier-delay seconds, D = carrier-delay down msec,
E = carrier-delay up seconds, F = energywise level recurrence
importance range, G = ip igmp last-member-query-interval,
H = ip igmp limit-container limit, I = ip igmp
proxy-report-interval, J = ip igmp querier-timeout, K = ip
igmp query-interval, L = ip igmp query-max-response-time,
M = ip router-ospf ospf cost, N = ip router-ospf ospf
dead-interval, O = ip router-ospf ospf hello-interval, P = ip
router-ospf ospf message-digest-key id, Q = ip router-ospf
ospf packet-size, R = ip router-ospf ospf priority, S = isis
priority priority-list value, T = isis isis-lan
hello-multiplier-lan hello-multiplier value, U = mpls ldp igp
sync delay, V = plim qos input weight, W = switchport-config
switchport port-security-config port-security aging time,
X = switchport-config switchport trunk native vlan vlan-id.

- **P1031 Port-channel-subinterface backup standard**: (1) A cap 200;
  (2) B floor 100; (3) C multiple of 5; (4) D exactly 500.
- **P1032 Port-channel-subinterface carrier standard**: (1) E cap
  30; (2) F floor 10; (3) G multiple of 100; (4) H exactly 1000.
- **P1033 Port-channel-subinterface igmp standard**: (1) I cap 10000;
  (2) J floor 100; (3) K multiple of 10; (4) L exactly 10.
- **P1034 Port-channel-subinterface ospf standard**: (1) M cap
  10000; (2) N floor 1000; (3) O multiple of 10; (4) P exactly 100.
- **P1035 Port-channel-subinterface isis standard**: (1) Q cap
  5000; (2) R floor 100; (3) S multiple of 5; (4) T exactly 100.
- **P1036 Port-channel-subinterface tail standard**: (1) U cap 30;
  (2) V floor 1000; (3) W multiple of 10; (4) X exactly 100.

Holdout profiles (4 rules × 15 = 60 each, 120 total; generated
FIRST; every rule re-predicates a single-use train leaf with a
different predicate/threshold from its train rule — the v23
precedent):

- **P1037 Port-channel-subinterface holdout standard**: (1) D cap
  800; (2) F cap 50; (3) H cap 10000; (4) S cap 100.
- **P1038 Port-channel-subinterface holdout second standard**: (1) J
  cap 200; (2) O exactly 5000; (3) Q floor 1000; (4) L cap 20.

Leaf accounting: train rules touch 24 leaf-slots over 24
distinct range leaves (every leaf exactly 1 slot). Holdout
rules touch 8 further leaf-slots over 8 distinct single-use
train leaves, each with a different predicate and threshold
from its train rule. The other 214 range leaves and the 47
enumeration classes are disclosed above as not RS targets.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v281** — RS from P1037/P1038 only, split
   `held_out_v281`, zero prompt overlap against every v1–v280
   file, gated in-generator.
2. **RS Port-channel-subinterface** — profiles P1031–P1036 (part
   `rs_pcsub`).
3. **Finalize** — additions assembly, manifest_v281_addendum
   with strict coverage before/after, BUILD_V281_LOG
   completion, git freeze check on v1–v280 files.

Split quota: RS tranches v23–v279 used quota 24 for the
360-record RS part (realized train 335 / dev 25); carried
unchanged.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V281_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

Generator: `gen_corpus_v281.py` (adapted from
gen_corpus_v279.py; disclosed adaptations: scope
ATM-ACRsubinterface ATM-ACR → Port-channel-subinterface
Port-channel throughout, version v279 → v281 throughout, supply
v278 → v280, profile ids P1023–P1028/P1029/P1030 →
P1031–P1036 train / P1037/P1038 holdout, part name
rs_atmacrsub → rs_pcsub, profile functions
_rs_profiles279/_rs_profiles_holdout279 → _rs_profiles281/
_rs_profiles_holdout281, the 21 ATM-ACRsubinterface source paths
replaced with the 24 Port-channel-subinterface range-class
paths of §1 and the §2 profile design (predicates, thresholds
and question values) authored for the
Port-channel-subinterface ranges, finalize base-file set
extended through v280, coverage dir v279cov → v281cov, tranche
276 → 278, RS precedent lists extended through v279, and the
finalize blocker text updated for the Port-channel-subinterface
slice (285 GO classes built for IV/SR/TE in v280, 24 range
classes RS-targeted here, the other 214 range classes and the
47 enumeration classes not RS targets)). The adapted
generator is diffed against gen_corpus_v279.py (normalizing the
renamed tokens) before any generation; the only differences are
the intended version/scope/profile changes above.
Verifiers: `verify_v281_common.py`, `verify_v281_holdout.py`,
`verify_v281_rs.py` (adapted from the v279 verifiers, same token
changes; part name updated).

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

## 5. After v281

With v281 the Port-channel-subinterface tree has full
IV/SR/TE/RS depth on the v280 probe map (285 GO classes; RS
over 24 selected range classes, the other 214 range classes
and the 47 enumeration classes keeping their v280 IV/SR/TE
depth) — the twenty-ninth interface type completed and the
first completed under the companion-state extension. What
remains: cross-family compositions, or the
L2LISP-subinterface / MFR-subinterface ground (blocked,
Avinash's word required). This tranche launches NO training;
v281 records land in later snapshots.
