# Corpus v336 plan — DEPTH tranche 333 (RS, ospfv3-under-FastEthernet profiles, THIRD pass)

Status: written 2026-12-16 BEFORE any v336 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v335 completed the second RS
pass over the v156 ospfv3-under-FastEthernet supply and its
log named the next frontier: the third RS pass over that same
supply, following the v328–v331 multi-pass precedent over the
ospfv3-under-FourHundredGigE supply (further RS passes
over the same supply, in `classes()` table order, disjoint from
every earlier pass by construction). This tranche is the
THIRD RS pass over the v156 supply: it RS-targets the FIRST 24
eligible range classes remaining after the v157 first pass and the
v335 second pass, disjoint from the 48 v157+v335 leaves by
construction (machine-checked in the derivation, §1).
RS-only: hand-authored deployment profiles embedded in the
prompt, each rule a declarative predicate over one v156-ground
range leaf, 15 questions per rule, verdicts computed by the
predicate in the generator and re-evaluated independently by
fresh checker code that parses the rule text and the tested
value back out of the prompt. RS records carry
`validation: {tool: none}` — no yangson arbitration applies to
profile rules (v23–v335 RS precedent); the base schema facts
(ranges) come from pyang only, via `gen_corpus_v4.wide_facts` /
the v156 generator's `classes()` table, and every rule's source
path is a real constrained fact in that supply (re-verified
2026-12-16, §1 — the v156 derivation re-run this run: exactly 103
classes, 99 range / 4 enumeration, 67 SR/TE-eligible, 0
PRE_EXCLUDED, matching the v156 derivation; all 24 selected range
paths present in the wide facts with types identical to the §1
values, must/when-free on every leaf, AND present in the v156
train/dev/holdout records, none among the 48 v157+v335 RS leaves,
and the 24 are exactly the first 24 eligible classes in table
order after the v157+v335 selections under the selection rule, and identical
after list-type normalization to the v329 third-pass selection —
machine-checked in derive_v336.py + derive_out.txt in
hidden_files/v336probe/, ALL_CLASSES_OK True).
Selection rule for this pass (unchanged from v281–v335): in
`classes()` table order, single (non-union) ranges with width
at least 6, admitting prompt nouns whose digits are
protocol-inherent or schema-inherent (the L2-factor leaves are
spelled as in the schema; the v289/v292 precedents). Of the 51
range classes remaining after v157+v335, ALL 51 are eligible under
this rule (the derivation reports 0 excluded); this tranche
takes the first 24 in table order and the other 27 remain for
later RS passes over this supply. Every profile targets
DISTINCT leaves within itself (the v23 guard). No pair rules
are authored in this tranche: all rules are standalone
cap/floor/multiple/exactly predicates (the v271 precedent). The
holdout profiles re-predicate 8 of the train leaves with
different predicates, thresholds and question values (the v23
precedent), so holdout prompts are disjoint from train prompts
by construction as well as by the zero-overlap gate. No Codex
gate.
Corpus v1–v335 files are FROZEN. All v336 work lands as new
files: `gen_corpus_v336.py`, `corpus/parts_v336/`,
`corpus/train_v336_additions.jsonl`,
`corpus/dev_v336_additions.jsonl`, `corpus/holdout_v336.jsonl`,
`corpus/BUILD_V336_LOG.md`, `corpus/manifest_v336_addendum.json`,
`verify_v336_rs.py`, `verify_v336_holdout.py`,
`verify_v336_common.py`. This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots.

Baseline (verified 2026-12-16 by line count / manifest
accounting): corpus total **216,599 train**, dev 13,900,
holdouts total 46,097. Coverage after v335 (strict,
v3_coverage.py): **75,194 raw / 39,780 normalized** of
154,052 / 68,248 eligible (goal 77,026 raw = 50%; 75,194 =
97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v156,
so coverage is expected to stay flat — the gain is RS depth,
reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-16)

24 range classes selected from the v156 `classes()` table (the
v156 derivation re-run 2026-12-16: exactly 103 classes, 99
range / 4 enumeration, 67 SR/TE-eligible, 0 PRE_EXCLUDED;
every selected path present in transparent form, type/range
identical to the values below, `must=[]` / `when=[]` on every
leaf by the v156 class filter, all 24 present in the v156
records, none among the 48 v157+v335 RS leaves — machine-checked in
derive_v336.py). Prompt nouns spell schema-inherent digits
as in the schema (see the selection rule above). All paths
are under `/native/interface/FastEthernet/ospfv3`.

- `process-id/cost/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `process-id/cost/dynamic/weight/resources/value` — uint8 range 0..100
- `process-id/cost/dynamic/weight/throughput/value` — uint8 range 0..100
- `process-id/cost/value` — uint32 range 1..65535
- `process-id/hello-interval` — uint32 range 1..65535
- `process-id/ipv4/cost-config/dynamic/default` — uint32 range 0..65535
- `process-id/ipv4/cost-config/dynamic/hysteresis/percent` — uint8 range 1..100
- `process-id/ipv4/cost-config/dynamic/hysteresis/threshold` — uint32 range 0..65535
- `process-id/ipv4/cost-config/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `process-id/ipv4/cost-config/dynamic/weight/latency/value` — uint8 range 0..100
- `process-id/ipv4/cost-config/dynamic/weight/resources/value` — uint8 range 0..100
- `process-id/ipv4/cost-config/dynamic/weight/throughput/value` — uint8 range 0..100
- `process-id/ipv4/cost-config/value` — uint32 range 1..65535
- `process-id/ipv4/cost/dynamic/default` — uint32 range 0..65535
- `process-id/ipv4/cost/dynamic/hysteresis/percent` — uint8 range 1..100
- `process-id/ipv4/cost/dynamic/hysteresis/threshold` — uint32 range 0..65535
- `process-id/ipv4/cost/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `process-id/ipv4/cost/dynamic/weight/latency/value` — uint8 range 0..100
- `process-id/ipv4/cost/dynamic/weight/resources/value` — uint8 range 0..100
- `process-id/ipv4/cost/dynamic/weight/throughput/value` — uint8 range 0..100
- `process-id/ipv4/dead-interval` — uint16 range 1..65535
- `process-id/ipv4/manet/peering/link-metrics-config/link-metrics-value` — uint32 range 0..65535
- `process-id/ipv4/multi-area-config/multi-area-id-cost/cost` — uint32 range 1..65535
- `process-id/ipv4/multi-area/cost` — uint32 range 1..65535

NOT RS targets in this tranche: the other 27 eligible range
classes of the v156 supply (they keep their v156 IV/SR/TE depth
and remain for later RS passes over this supply) and all 4
enumeration classes of the v156 GO set; they keep their v156
IV/SR/TE depth. The four ospfv3 NO-GO classes of the probe
stay excluded at plan time.

Predicate vocabulary (v271 style): cap, floor, multiple,
exactly. Every tested value lies inside the leaf's base schema
range — the profile is always the stricter constraint.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P1406/P1407 v335
holdout — verified by a corpus-wide profile-id scan in
derive_v336.py, highest in use = P1407).
v336 train = **P1408–P1413**; v336 holdout = **P1414/P1415**
(reserved — never in any train/dev record; the generator
asserts this).
Train profiles (6 × 4 rules × 15 = 360 total). Leaf letters in
§1 order: A = process cost L2-factor weight, B = process cost
resources weight, C = process cost throughput weight, D =
process cost value, E = process hello-interval, F = process
ipv4 cost-config dynamic default, G = process ipv4 cost-config
hysteresis percent, H = process ipv4 cost-config hysteresis
threshold, I = process ipv4 cost-config L2-factor weight, J =
process ipv4 cost-config latency weight, K = process ipv4
cost-config resources weight, L = process ipv4 cost-config
throughput weight, M = process ipv4 cost-config value, N =
process ipv4 cost dynamic default, O = process ipv4 cost
hysteresis percent, P = process ipv4 cost hysteresis
threshold, Q = process ipv4 cost L2-factor weight, R =
process ipv4 cost latency weight, S = process ipv4 cost
resources weight, T = process ipv4 cost throughput weight, U =
process ipv4 dead-interval, V = process ipv4 link-metrics
value, W = process ipv4 multi-area-id cost, X = process ipv4
multi-area cost. Rule design carried from v329 (the identical
ospfv3-under-FourHundredGigE third-pass design) unchanged
— predicates, thresholds and question values are the v329
third-pass design applied to the FastEthernet leaves
(the ranges are identical; only the interface list type in the
paths and the profile ids change, so no prompt can collide
with a v329 record — gated by the dedupe check against every
earlier file).

- **P1408 ospfv3 process cost weight third pass standard**: (1) A cap
  80; (2) B floor 20; (3) C multiple of 10; (4) D exactly
  5000.
- **P1409 ospfv3 process hello ipv4 cost-config third pass standard**: (1) E cap
  30; (2) F floor 1000; (3) G multiple of 5; (4) H exactly
  10000.
- **P1410 ospfv3 process ipv4 cost-config weight third pass standard**: (1) I cap
  75; (2) J floor 10; (3) K multiple of 5; (4) L exactly
  50.
- **P1411 ospfv3 process ipv4 cost-config cost third pass standard**: (1) M cap
  50000; (2) N floor 2000; (3) O multiple of 5; (4) P exactly
  5000.
- **P1412 ospfv3 process ipv4 cost weight third pass standard**: (1) Q cap
  80; (2) R floor 20; (3) S multiple of 10; (4) T exactly
  40.
- **P1413 ospfv3 process ipv4 interval multi-area third pass standard**: (1) U cap
  120; (2) V floor 1000; (3) W multiple of 1000; (4) X exactly
  12345.

Holdout profiles (2 × 4 rules × 15 = 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold from its train rule — the v23 precedent):

- **P1414 ospfv3 holdout third pass standard**: (1) A floor
  30; (2) F cap 50000; (3) J cap 90; (4) X exactly 23456.
- **P1415 ospfv3 holdout third pass relation standard**: (1) C cap
  60; (2) M multiple of 1000; (3) Q floor 30; (4) U floor 60.

Leaf accounting: train rules touch 24 leaf-slots over 24
distinct range leaves (every leaf exactly 1 slot). Holdout
rules touch 8 further leaf-slots over 8 of the train leaves,
each with a different predicate and threshold from its train
rule. The other 27 eligible range leaves and the 4 enumeration
classes are disclosed above as not RS targets.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v336** — RS from P1414/P1415 only, split
   `held_out_v336`, zero prompt overlap against every v1–v335
   file, gated in-generator.
2. **RS ospfv3-under-FastEthernet** — profiles
   P1408–P1413 (part `rs_feospf`).
3. **Finalize** — additions assembly, manifest_v336_addendum
   with strict coverage before/after, BUILD_V336_LOG
   completion, git freeze check on v1–v335 files.

Split quota: the standard RS quota 24 for the 360-record RS
part (realized train 335 / dev 25, the v23–v335 pattern).

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V336_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

Generator: `gen_corpus_v336.py` (adapted from
gen_corpus_v329.py; disclosed adaptations: version v329 → v336
throughout, profile ids P1361–P1366/P1367/P1368 → P1408–P1413
train / P1414/P1415 holdout, interface list type
FourHundredGigE → FastEthernet in all 24 source paths,
supply v156 (first pass v157, second pass v335) replacing the FourHundredGigE
counterpart supply v146/v147/v328, part name rs_400ospf → rs_feospf,
finalize base-file set extended through v335, coverage dir
v329cov → v336cov, tranche 326 → 333, RS precedent lists
extended through v335, the finalize blocker text updated for
the ospfv3-under-FastEthernet third RS pass: the B1 tail now
cites the 63 NO-GO FastEthernet classes of the v154 probe and
the ospfv3 multi-area-id-cost rejection list extended with v156).
The adapted generator is diffed against gen_corpus_v329.py
(normalizing the renamed tokens) before any generation; the
only differences are the intended version/profile/supply/shape
changes above.
Verifiers: `verify_v336_common.py`, `verify_v336_holdout.py`,
`verify_v336_rs.py` (adapted from the v329 verifiers, same token
changes, with the RS verifier's profile set {P1408, P1409,
P1410, P1411, P1412, P1413} and the holdout verifier's
{P1414, P1415}).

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
