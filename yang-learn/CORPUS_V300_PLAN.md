# Corpus v300 plan — DEPTH tranche 297 (RS, ospfv3-under-TenGigabitEthernet profiles, SECOND pass)

Status: written 2026-12-15 BEFORE any v300 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v299 completed the
TenGigabitEthernet interface-native RS programme (RS depth over 69 of
the 86 v104 range classes — every class eligible under the
established selection rule). This tranche therefore opens the
SECOND RS pass over the next earlier supply with eligible range
leaves remaining, following the v291–v299 multi-pass precedent
(further RS passes over the same supply, in `classes()` table
order, disjoint from every earlier pass by construction): the v106
ospfv3-under-TenGigabitEthernet supply, whose first RS pass (v107)
covered 24 of its 99 range classes and left 75 with IV/SR/TE depth
only. Of those 75, the established selection rule (below) admits
all 75 (every remaining range class is a single range of width at
least 6 — the derivation reports 0 excluded); this tranche
RS-targets the first 24 of the 75 in table order.
RS-only: hand-authored deployment profiles embedded in the
prompt, each rule a declarative predicate over one v106-ground
range leaf, 15 questions per rule, verdicts computed by the
predicate in the generator and re-evaluated independently by
fresh checker code that parses the rule text and the tested
value back out of the prompt. RS records carry
`validation: {tool: none}` — no yangson arbitration applies to
profile rules (v23–v299 RS precedent); the base schema facts
(ranges) come from pyang only, via `gen_corpus_v4.wide_facts` /
the v106 generator's `classes()` table, and every rule's source
path is a real constrained fact in that supply (re-verified
2026-12-15, §1 — the v106 derivation re-run this run in the RS
form: exactly 103 classes, 99 range / 4 enumeration, 67
SR/TE-eligible, 0 PRE_EXCLUDED, matching the v106 derivation; all
24 selected range paths present in the wide facts with types
identical to the §1 values, must/when-free on every leaf, AND
present in the v106 train/dev/holdout records, none among the 24
v107 RS leaves, and the 24 are exactly the first 24 eligible
classes in table order after the v107 selection under the
selection rule — machine-checked in derive_v300.py +
derive_out.txt in hidden_files/v300probe/, ALL_CLASSES_OK True).
Selection rule for this pass (unchanged from v281–v299): in
`classes()` table order, single (non-union) ranges with width
at least 6, admitting prompt nouns whose digits are
protocol-inherent or schema-inherent (the L2-factor leaves are
spelled as in the schema; the v289/v292 precedence-value
precedents). Every profile targets 4 DISTINCT leaves (the v23
guard). No pair rules are authored in this tranche: all rules
are standalone cap/floor/multiple/exactly predicates (the v271
precedent). The holdout profiles re-predicate 8 of the train
leaves with different predicates, thresholds and question values
(the v23 precedent), so holdout prompts are disjoint from train
prompts by construction as well as by the zero-overlap gate. No
Codex gate.
Corpus v1–v299 files are FROZEN. All v300 work lands as new
files: `gen_corpus_v300.py`, `corpus/parts_v300/`,
`corpus/train_v300_additions.jsonl`,
`corpus/dev_v300_additions.jsonl`, `corpus/holdout_v300.jsonl`,
`corpus/BUILD_V300_LOG.md`, `corpus/manifest_v300_addendum.json`,
`verify_v300_rs.py`, `verify_v300_holdout.py`,
`verify_v300_common.py`. This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots.

Baseline (verified 2026-12-15 by line count / manifest
accounting): corpus total **207,274 train**, dev 13,190,
holdouts total 42,152. Coverage after v299 (strict,
v3_coverage.py): **75,194 raw / 39,780 normalized** of
154,052 / 68,248 eligible (goal 77,026 raw = 50%; 75,194 =
97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v106,
so coverage is expected to stay flat — the gain is RS depth,
reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-15)

24 range classes selected from the v106 `classes()` table (the
v106 derivation re-run 2026-12-15: exactly 103 classes, 99
range / 4 enumeration, 67 SR/TE-eligible, 0 PRE_EXCLUDED;
every selected path present in transparent form, type/range
identical to the values below, `must=[]` / `when=[]` on every
leaf by the v106 class filter, all 24 present in the v106
records, none among the 24 v107 RS leaves — machine-checked in
derive_v300.py). Prompt nouns spell schema-inherent digits
as in the schema (see the selection rule above). All paths
are under `/native/interface/TenGigabitEthernet/ospfv3`.

- `cost-config/dynamic/hysteresis/threshold` — uint32 range 0..65535
- `cost-config/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `cost-config/dynamic/weight/latency/value` — uint8 range 0..100
- `cost-config/dynamic/weight/resources/value` — uint8 range 0..100
- `cost-config/dynamic/weight/throughput/value` — uint8 range 0..100
- `cost/dynamic/default` — uint32 range 0..65535
- `cost/dynamic/hysteresis/percent` — uint8 range 1..100
- `cost/dynamic/hysteresis/threshold` — uint32 range 0..65535
- `cost/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `cost/dynamic/weight/latency/value` — uint8 range 0..100
- `cost/dynamic/weight/resources/value` — uint8 range 0..100
- `cost/dynamic/weight/throughput/value` — uint8 range 0..100
- `manet/peering/link-metrics-config/link-metrics-value` — uint32 range 0..65535
- `multi-area-config/multi-area-id-cost/cost` — uint32 range 1..65535
- `multi-area/cost` — uint32 range 1..65535
- `process-id/cost-config/dynamic/default` — uint32 range 0..65535
- `process-id/cost-config/dynamic/hysteresis/percent` — uint8 range 1..100
- `process-id/cost-config/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `process-id/cost-config/dynamic/weight/latency/value` — uint8 range 0..100
- `process-id/cost-config/dynamic/weight/resources/value` — uint8 range 0..100
- `process-id/cost-config/dynamic/weight/throughput/value` — uint8 range 0..100
- `process-id/cost/dynamic/default` — uint32 range 0..65535
- `process-id/cost/dynamic/hysteresis/percent` — uint8 range 1..100
- `process-id/cost/dynamic/hysteresis/threshold` — uint32 range 0..65535

NOT RS targets in this tranche: the other 51 eligible range
classes of the v106 supply (they keep their v106 IV/SR/TE depth
and remain for later RS passes over this supply) and all 4
enumeration classes of the v106 GO set; they keep their v106
IV/SR/TE depth. The four ospfv3 NO-GO classes of the v104 probe
(and the full 63-class TenGig NO-GO set) stay excluded at plan
time.

Predicate vocabulary (v271 style): cap, floor, multiple,
exactly. Every tested value lies inside the leaf's base schema
range — the profile is always the stricter constraint.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P1166/P1167 v299
holdout — verified by a corpus-wide profile-id scan in
derive_v300.py, highest in use = P1167).
v300 train = **P1168–P1173**; v300 holdout = **P1174/P1175**
(reserved — never in any train/dev record; the generator
asserts this).
Train profiles (6 × 4 rules × 15 = 360 total). Leaf letters in
§1 order: A = cost-config hysteresis threshold, B = cost-config
L2-factor weight, C = cost-config latency weight, D =
cost-config resources weight, E = cost-config throughput
weight, F = cost dynamic default, G = cost hysteresis percent,
H = cost hysteresis threshold, I = cost L2-factor weight, J =
cost latency weight, K = cost resources weight, L = cost
throughput weight, M = link-metrics value, N = multi-area-id
cost, O = multi-area cost, P = process cost-config dynamic
default, Q = process cost-config hysteresis percent, R =
process cost-config L2-factor weight, S = process cost-config
latency weight, T = process cost-config resources weight, U =
process cost-config throughput weight, V = process cost
dynamic default, W = process cost hysteresis percent, X =
process cost hysteresis threshold.

- **P1168 ospfv3 cost-config second pass standard**: (1) A cap
  32768; (2) B floor 10; (3) C multiple of 5; (4) D exactly
  50.
- **P1169 ospfv3 cost-config cost second pass standard**: (1) E cap
  75; (2) F floor 1000; (3) G multiple of 5; (4) H exactly
  10000.
- **P1170 ospfv3 cost weight second pass standard**: (1) I cap
  80; (2) J floor 20; (3) K multiple of 10; (4) L exactly
  40.
- **P1171 ospfv3 manet multi-area second pass standard**: (1) M cap
  60000; (2) N floor 500; (3) O multiple of 1000; (4) P exactly
  32768.
- **P1172 ospfv3 process cost-config second pass standard**: (1) Q cap
  90; (2) R floor 10; (3) S multiple of 5; (4) T exactly
  70.
- **P1173 ospfv3 process cost second pass standard**: (1) U cap
  60; (2) V floor 2000; (3) W multiple of 5; (4) X exactly
  5000.

Holdout profiles (2 × 4 rules × 15 = 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold from its train rule — the v23 precedent):

- **P1174 ospfv3 holdout second pass standard**: (1) A floor
  1000; (2) F cap 50000; (3) J cap 90; (4) O exactly 12345.
- **P1175 ospfv3 holdout second pass relation standard**: (1) C cap
  60; (2) M multiple of 1000; (3) Q floor 20; (4) U floor 30.

Leaf accounting: train rules touch 24 leaf-slots over 24
distinct range leaves (every leaf exactly 1 slot). Holdout
rules touch 8 further leaf-slots over 8 of the train leaves,
each with a different predicate and threshold from its train
rule. The other 51 eligible range leaves and the 4 enumeration
classes are disclosed above as not RS targets.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v300** — RS from P1174/P1175 only, split
   `held_out_v300`, zero prompt overlap against every v1–v299
   file, gated in-generator.
2. **RS ospfv3-under-TenGigabitEthernet** — profiles P1168–P1173
   (part `rs_tospf`).
3. **Finalize** — additions assembly, manifest_v300_addendum
   with strict coverage before/after, BUILD_V300_LOG
   completion, git freeze check on v1–v299 files.

Split quota: RS tranches v23–v299 used quota 24 for the
360-record RS part (realized train 335 / dev 25 with the
established 5-question scenario groups); this tranche keeps
quota 24, so the realized split is expected to be train 335 /
dev 25 regardless of hash order.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V300_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

Generator: `gen_corpus_v300.py` (adapted from
gen_corpus_v107.py; disclosed adaptations: version v107 → v300
throughout, profile ids P343–P348/P349/P350 → P1168–P1173 train /
P1174/P1175 holdout, the 24 v107 source paths replaced with the
24 second-pass range-class paths of §1 and the §2 profile
design authored for those ranges, finalize base-file set
extended through v299, coverage dir v107cov → v300cov, tranche
104 → 297, RS precedent lists extended through v299, the
finalize blocker text updated for the ospfv3-under-TenGigabitEthernet
second RS pass). The adapted generator is diffed against
gen_corpus_v107.py (normalizing the renamed tokens) before any
generation; the only differences are the intended
version/profile/supply changes above.
Verifiers: `verify_v300_common.py`, `verify_v300_holdout.py`,
`verify_v300_rs.py` (adapted from the v107 verifiers, same token
changes, with the RS verifier's profile set {P1168–P1173} and
the holdout verifier's {P1174, P1175}).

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
