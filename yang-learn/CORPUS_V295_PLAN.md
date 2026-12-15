# Corpus v295 plan — DEPTH tranche 292 (RS, ospfv3-under-GigabitEthernet profiles, FOURTH pass)

Status: written 2026-12-14 BEFORE any v295 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v294 completed the THIRD RS
pass over the v95 ospfv3-under-GigabitEthernet supply (RS depth over
72 of its 99 range classes cumulatively). This tranche is the
FOURTH RS pass over that supply, following the v294 precedent
(further RS passes over the same supply, in `classes()` table
order, disjoint from every earlier pass by construction): of the
27 range classes that remained eligible under the established
selection rule after v96+v293+v294, this tranche RS-targets the first
24 in table order.
RS-only: hand-authored deployment profiles embedded in the
prompt, each rule a declarative predicate over one v95-ground
range leaf, 15 questions per rule, verdicts computed by the
predicate in the generator and re-evaluated independently by
fresh checker code that parses the rule text and the tested
value back out of the prompt. RS records carry
`validation: {tool: none}` — no yangson arbitration applies to
profile rules (v23–v294 RS precedent); the base schema facts
(ranges) come from pyang only, via `gen_corpus_v4.wide_facts` /
the v95 generator's `classes()` table, and every rule's source
path is a real constrained fact in that supply (re-verified
2026-12-14, §1 — the v95 derivation re-run this run in the RS
form: exactly 103 classes, 99 range / 4 enumeration, 67
SR/TE-eligible, 0 PRE_EXCLUDED, matching the v95 derivation; all
24 selected range paths present in the wide facts with types
identical to the §1 values, must/when-free on every leaf, AND
present in the v95 train/dev/holdout records, none among the 72
v96+v293+v294 RS leaves, and the 24 are exactly the first 24 eligible
classes in table order after the v96+v293+v294 selections under the
selection rule — machine-checked in derive_v295.py +
derive_out.txt in hidden_files/v295probe/, ALL_CLASSES_OK True).
Selection rule for this pass (unchanged from v281–v294): in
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
Corpus v1–v294 files are FROZEN. All v295 work lands as new
files: `gen_corpus_v295.py`, `corpus/parts_v295/`,
`corpus/train_v295_additions.jsonl`,
`corpus/dev_v295_additions.jsonl`, `corpus/holdout_v295.jsonl`,
`corpus/BUILD_V295_LOG.md`, `corpus/manifest_v295_addendum.json`,
`verify_v295_rs.py`, `verify_v295_holdout.py`,
`verify_v295_common.py`. This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots.

Baseline (verified 2026-12-14 by line count / manifest
accounting): corpus total **206,134 train**, dev 13,100,
holdouts total 41,627. Coverage after v294 (strict,
v3_coverage.py): **75,194 raw / 39,780 normalized** of
154,052 / 68,250 eligible (goal 77,026 raw = 50%; 75,194 =
97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v95,
so coverage is expected to stay flat — the gain is RS depth,
reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-14)

24 range classes selected from the v95 `classes()` table (the
v95 derivation re-run 2026-12-14: exactly 103 classes, 99
range / 4 enumeration, 67 SR/TE-eligible, 0 PRE_EXCLUDED;
every selected path present in transparent form, type/range
identical to the values below, `must=[]` / `when=[]` on every
leaf by the v95 class filter, all 24 present in the v95
records, none among the 72 v96+v293+v294 RS leaves — machine-checked in
derive_v295.py). Prompt nouns spell schema-inherent digits
as in the schema (see the selection rule above). All paths
are under `/native/interface/GigabitEthernet/ospfv3`.

- `process-id/ipv4/retransmit-interval` — uint32 range 1..65535
- `process-id/ipv4/transmit-delay` — uint32 range 1..65535
- `process-id/ipv6/cost-config/dynamic/hysteresis/percent` — uint8 range 1..100
- `process-id/ipv6/cost-config/dynamic/hysteresis/threshold` — uint32 range 0..65535
- `process-id/ipv6/cost-config/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `process-id/ipv6/cost-config/dynamic/weight/latency/value` — uint8 range 0..100
- `process-id/ipv6/cost-config/dynamic/weight/resources/value` — uint8 range 0..100
- `process-id/ipv6/cost-config/dynamic/weight/throughput/value` — uint8 range 0..100
- `process-id/ipv6/cost-config/value` — uint32 range 1..65535
- `process-id/ipv6/cost/dynamic/default` — uint32 range 0..65535
- `process-id/ipv6/cost/dynamic/hysteresis/percent` — uint8 range 1..100
- `process-id/ipv6/cost/dynamic/hysteresis/threshold` — uint32 range 0..65535
- `process-id/ipv6/cost/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `process-id/ipv6/cost/dynamic/weight/latency/value` — uint8 range 0..100
- `process-id/ipv6/cost/dynamic/weight/resources/value` — uint8 range 0..100
- `process-id/ipv6/cost/dynamic/weight/throughput/value` — uint8 range 0..100
- `process-id/ipv6/cost/value` — uint32 range 1..65535
- `process-id/ipv6/dead-interval` — uint16 range 1..65535
- `process-id/ipv6/hello-interval` — uint32 range 1..65535
- `process-id/ipv6/manet/peering/link-metrics-config/link-metrics-value` — uint32 range 0..65535
- `process-id/ipv6/multi-area-config/multi-area-id-cost/cost` — uint32 range 1..65535
- `process-id/ipv6/priority` — uint8 range 0..255
- `process-id/ipv6/retransmit-interval` — uint32 range 1..65535
- `process-id/multi-area-config/multi-area-id-cost/cost` — uint32 range 1..65535

NOT RS targets in this tranche: the other 3 eligible range
classes of the v95 supply (they keep their v95 IV/SR/TE depth
and remain for a later final RS pass over this supply) and all 4
enumeration classes of the v95 GO set; they keep their v95
IV/SR/TE depth. The four ospfv3 NO-GO classes of the v93 probe
(and the full 64-class Gi NO-GO set) stay excluded at plan
time.

Predicate vocabulary (v271 style): cap, floor, multiple,
exactly. Every tested value lies inside the leaf's base schema
range — the profile is always the stricter constraint.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P1135/P1136 v294
holdout — verified by a corpus-wide profile-id scan in
derive_v295.py, highest in use = P1136).
v295 train = **P1137–P1142**; v295 holdout = **P1143/P1144**
(reserved — never in any train/dev record; the generator
asserts this).
Train profiles (6 × 4 rules × 15 = 360 total). Leaf letters in
§1 order: A = process ipv4 retransmit-interval, B = process
ipv4 transmit-delay, C = process ipv6 cost-config hysteresis
percent, D = process ipv6 cost-config hysteresis threshold, E =
process ipv6 cost-config L2-factor weight, F = process ipv6
cost-config latency weight, G = process ipv6 cost-config
resources weight, H = process ipv6 cost-config throughput
weight, I = process ipv6 cost-config value, J = process ipv6
cost dynamic default, K = process ipv6 cost hysteresis
percent, L = process ipv6 cost hysteresis threshold, M =
process ipv6 cost L2-factor weight, N = process ipv6 cost
latency weight, O = process ipv6 cost resources weight, P =
process ipv6 cost throughput weight, Q = process ipv6 cost
value, R = process ipv6 dead-interval, S = process ipv6
hello-interval, T = process ipv6 link-metrics value, U =
process ipv6 multi-area-id cost, V = process ipv6 priority, W =
process ipv6 retransmit-interval, X = process multi-area-id
cost.

- **P1137 ospfv3 process ipv4 interval ipv6 hysteresis fourth pass standard**: (1) A cap
  60000; (2) B floor 1000; (3) C multiple of 5; (4) D exactly
  10000.
- **P1138 ospfv3 process ipv6 cost-config weight fourth pass standard**: (1) E cap
  75; (2) F floor 10; (3) G multiple of 5; (4) H exactly
  50.
- **P1139 ospfv3 process ipv6 cost-config value fourth pass standard**: (1) I cap
  32768; (2) J floor 2000; (3) K multiple of 5; (4) L exactly
  5000.
- **P1140 ospfv3 process ipv6 cost weight fourth pass standard**: (1) M cap
  90; (2) N floor 20; (3) O multiple of 10; (4) P exactly
  40.
- **P1141 ospfv3 process ipv6 cost interval link fourth pass standard**: (1) Q cap
  60000; (2) R floor 1000; (3) S multiple of 1000; (4) T exactly
  2000.
- **P1142 ospfv3 process ipv6 multi-area priority fourth pass standard**: (1) U cap
  60000; (2) V floor 50; (3) W multiple of 1000; (4) X exactly
  2000.

Holdout profiles (2 × 4 rules × 15 = 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold from its train rule — the v23 precedent):

- **P1143 ospfv3 holdout fourth pass standard**: (1) A floor
  500; (2) F cap 90; (3) J cap 50000; (4) I exactly 12345.
- **P1144 ospfv3 holdout fourth pass relation standard**: (1) C cap
  60; (2) T multiple of 1000; (3) M floor 15; (4) R floor 500.

Leaf accounting: train rules touch 24 leaf-slots over 24
distinct range leaves (every leaf exactly 1 slot). Holdout
rules touch 8 further leaf-slots over 8 of the train leaves,
each with a different predicate and threshold from its train
rule. The other 3 eligible range leaves and the 4 enumeration
classes are disclosed above as not RS targets.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v295** — RS from P1143/P1144 only, split
   `held_out_v295`, zero prompt overlap against every v1–v294
   file, gated in-generator.
2. **RS ospfv3-under-GigabitEthernet** — profiles P1137–P1142
   (part `rs_gi`).
3. **Finalize** — additions assembly, manifest_v295_addendum
   with strict coverage before/after, BUILD_V295_LOG
   completion, git freeze check on v1–v294 files.

Split quota: RS tranches v23–v294 used quota 24 for the
360-record RS part (realized train 335 / dev 25 with the
established 5-question scenario groups); this tranche keeps
quota 24, so the realized split is expected to be train 335 /
dev 25 regardless of hash order.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V295_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

Generator: `gen_corpus_v295.py` (adapted from
gen_corpus_v294.py; disclosed adaptations: version v294 → v295
throughout, profile ids P1129–P1134/P1135/P1136 → P1137–P1142 train /
P1143/P1144 holdout, the 24 v294 source paths replaced with the
24 fourth-pass range-class paths of §1 and the §2 profile
design authored for those ranges, finalize base-file set
extended through v294, coverage dir v294cov → v295cov, tranche
291 → 292, RS precedent lists extended through v294, the
finalize blocker text updated for the ospfv3-under-GigabitEthernet
fourth RS pass). The adapted generator is diffed against
gen_corpus_v294.py (normalizing the renamed tokens) before any
generation; the only differences are the intended
version/profile/supply changes above.
Verifiers: `verify_v295_common.py`, `verify_v295_holdout.py`,
`verify_v295_rs.py` (adapted from the v294 verifiers, same token
changes, with the RS verifier's profile set {P1137–P1142} and
the holdout verifier's {P1143, P1144}).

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
