# Corpus v337 plan — DEPTH tranche 334 (RS, ospfv3-under-FastEthernet profiles, FOURTH pass, FULL-SUPPLY / FINAL pass)

Status: written 2026-12-16 BEFORE any v337 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v336 completed the third RS
pass over the v156 ospfv3-under-FastEthernet supply and its
log named the next frontier: the remaining RS passes over that same
supply, following the v328–v331 multi-pass precedent over the
ospfv3-under-FourHundredGigE supply (further RS passes
over the same supply, in `classes()` table order, disjoint from
every earlier pass by construction). This tranche is the
FOURTH and FINAL RS pass over the v156 supply, taken as a
FULL-SUPPLY pass: it RS-targets ALL 27 eligible range classes
remaining after the v157 first pass, the v335 second pass and the
v336 third pass, disjoint from the 72 v157+v335+v336 leaves by
construction (machine-checked in the derivation, §1). No 24-class
slice is taken: after this tranche the eligible RS supply of the
v156 ospfv3-under-FastEthernet tree is EXHAUSTED under the
selection rule (99 of 99 range classes RS-covered; the remaining
4 classes are the enumeration classes, which keep their v156
IV/SR/TE depth).
RS-only: hand-authored deployment profiles embedded in the
prompt, each rule a declarative predicate over one v156-ground
range leaf, 15 questions per rule, verdicts computed by the
predicate in the generator and re-evaluated independently by
fresh checker code that parses the rule text and the tested
value back out of the prompt. RS records carry
`validation: {tool: none}` — no yangson arbitration applies to
profile rules (v23–v336 RS precedent); the base schema facts
(ranges) come from pyang only, via `gen_corpus_v4.wide_facts` /
the v156 generator's `classes()` table, and every rule's source
path is a real constrained fact in that supply (re-verified
2026-12-16, §1 — the v156 derivation re-run this run: exactly 103
classes, 99 range / 4 enumeration, 67 SR/TE-eligible, 0
PRE_EXCLUDED, matching the v156 derivation; all 27 selected range
paths present in the wide facts with types identical to the §1
values, must/when-free on every leaf, AND present in the v156
train/dev/holdout records, none among the 72 v157+v335+v336 RS leaves,
and the 27 are exactly ALL the eligible classes remaining in table
order after the v157+v335+v336 selections under the selection rule, and identical
after list-type normalization to the combined v330 fourth-pass
(24) + v331 final-pass (3) selection —
machine-checked in derive_v337.py + derive_out.txt in
hidden_files/v337probe/, ALL_CLASSES_OK True).
Selection rule for this pass (unchanged from v281–v336): in
`classes()` table order, single (non-union) ranges with width
at least 6, admitting prompt nouns whose digits are
protocol-inherent or schema-inherent (the L2-factor leaves are
spelled as in the schema; the v289/v292 precedents). Of the 27
range classes remaining after v157+v335+v336, ALL 27 are eligible under
this rule (the derivation reports 0 excluded); this tranche
takes ALL 27 in table order and none remain for later RS passes
over this supply. Every profile targets
DISTINCT leaves within itself (the v23 guard). No pair rules
are authored in this tranche: all rules are standalone
cap/floor/multiple/exactly predicates (the v271 precedent). The
holdout profiles re-predicate 8 of the train leaves with
different predicates, thresholds and question values (the v23
precedent), so holdout prompts are disjoint from train prompts
by construction as well as by the zero-overlap gate. No Codex
gate.
Corpus v1–v336 files are FROZEN. All v337 work lands as new
files: `gen_corpus_v337.py`, `corpus/parts_v337/`,
`corpus/train_v337_additions.jsonl`,
`corpus/dev_v337_additions.jsonl`, `corpus/holdout_v337.jsonl`,
`corpus/BUILD_V337_LOG.md`, `corpus/manifest_v337_addendum.json`,
`verify_v337_rs.py`, `verify_v337_holdout.py`,
`verify_v337_common.py`. This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots. The public coverage data / dashboard
refresh is NOT done in this tranche (it is batched every 5
tranches by the coordinator); coverage is reported from the
last refresh.

Baseline (verified 2026-12-16 by line count / manifest
accounting): corpus total **216,934 train**, dev 13,925,
holdouts total 46,217. Coverage after v336 (strict,
v3_coverage.py, last refresh): **75,194 raw / 39,780 normalized** of
154,052 / 68,248 eligible (goal 77,026 raw = 50%; 75,194 =
97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v156,
so coverage is expected to stay flat — the gain is RS depth,
reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-16)

27 range classes selected from the v156 `classes()` table (the
v156 derivation re-run 2026-12-16: exactly 103 classes, 99
range / 4 enumeration, 67 SR/TE-eligible, 0 PRE_EXCLUDED;
every selected path present in transparent form, type/range
identical to the values below, `must=[]` / `when=[]` on every
leaf by the v156 class filter, all 27 present in the v156
records, none among the 72 v157+v335+v336 RS leaves — machine-checked in
derive_v337.py). Prompt nouns spell schema-inherent digits
as in the schema (see the selection rule above). All paths
are under `/native/interface/FastEthernet/ospfv3`.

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
- `process-id/retransmit-interval` — uint32 range 1..65535
- `process-id/transmit-delay` — uint32 range 1..65535
- `transmit-delay` — uint32 range 1..65535

NOT RS targets in this tranche: no eligible range classes
remain after this pass; all 4
enumeration classes of the v156 GO set keep their v156
IV/SR/TE depth. The four ospfv3 NO-GO classes of the probe
stay excluded at plan time.

Predicate vocabulary (v271 style): cap, floor, multiple,
exactly. Every tested value lies inside the leaf's base schema
range — the profile is always the stricter constraint.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P1414/P1415 v336
holdout — verified by a corpus-wide profile-id scan in
derive_v337.py, highest in use = P1415).
v337 train = **P1416–P1422**; v337 holdout = **P1423/P1424**
(reserved — never in any train/dev record; the generator
asserts this).
Train profiles (6 × 4 rules × 15 + 1 × 3 rules × 15 = 405 total). Leaf letters in
§1 order: A = process ipv4 retransmit-interval, B = process
ipv4 transmit-delay, C = process ipv6 cost-config hysteresis
percent, D = process ipv6 cost-config hysteresis threshold,
E = process ipv6 cost-config L2-factor weight, F = process
ipv6 cost-config latency weight, G = process ipv6 cost-config
resources weight, H = process ipv6 cost-config throughput
weight, I = process ipv6 cost-config value, J = process ipv6
cost dynamic default, K = process ipv6 cost hysteresis
percent, L = process ipv6 cost hysteresis threshold, M =
process ipv6 cost L2-factor weight, N = process ipv6 cost
latency weight, O = process ipv6 cost resources weight, P =
process ipv6 cost throughput weight, Q = process ipv6 cost
value, R = process ipv6 dead-interval, S = process ipv6
hello-interval, T = process ipv6 link-metrics value, U =
process ipv6 multi-area-id cost, V = process ipv6 priority,
W = process ipv6 retransmit-interval, X = process
multi-area-id cost, Y = process retransmit-interval, Z =
process transmit-delay, AA = ospfv3 transmit-delay. Rule design carried from v330+v331 (the identical
ospfv3-under-FourHundredGigE fourth-pass + final-pass designs) unchanged
— predicates, thresholds and question values are the v330
fourth-pass design (leaves A–X) and the v331 final-pass design
(leaves Y/Z/AA) applied to the FastEthernet leaves
(the ranges are identical; only the interface list type in the
paths and the profile ids change, so no prompt can collide
with a v330/v331 record — gated by the dedupe check against every
earlier file).

- **P1416 ospfv3 process ipv4 interval ipv6 cost-config fourth pass standard**: (1) A cap
  120; (2) B floor 10; (3) C multiple of 5; (4) D exactly
  10000.
- **P1417 ospfv3 process ipv6 cost-config weight fourth pass standard**: (1) E cap
  75; (2) F floor 10; (3) G multiple of 5; (4) H exactly
  50.
- **P1418 ospfv3 process ipv6 cost-config cost fourth pass standard**: (1) I cap
  50000; (2) J floor 2000; (3) K multiple of 5; (4) L exactly
  5000.
- **P1419 ospfv3 process ipv6 cost weight fourth pass standard**: (1) M cap
  80; (2) N floor 20; (3) O multiple of 10; (4) P exactly
  40.
- **P1420 ospfv3 process ipv6 cost interval fourth pass standard**: (1) Q cap
  30000; (2) R floor 60; (3) S multiple of 1000; (4) T exactly
  12345.
- **P1421 ospfv3 process ipv6 multi-area priority fourth pass standard**: (1) U cap
  50000; (2) V floor 10; (3) W multiple of 100; (4) X exactly
  20000.
- **P1422 ospfv3 process interval fourth pass final standard**: (1) Y cap
  60000; (2) Z floor 1000; (3) AA multiple of 1000.

Holdout profiles (2 × 4 rules × 15 = 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold from its train rule — the v23 precedent):

- **P1423 ospfv3 holdout fourth pass standard**: (1) A floor
  60; (2) F cap 90; (3) J cap 50000; (4) X exactly 34567.
- **P1424 ospfv3 holdout fourth pass relation standard**: (1) C cap
  60; (2) I multiple of 1000; (3) Q floor 1000; (4) U floor 5000.

Leaf accounting: train rules touch 27 leaf-slots over 27
distinct range leaves (every leaf exactly 1 slot). Holdout
rules touch 8 further leaf-slots over 8 of the train leaves,
each with a different predicate and threshold from its train
rule. No eligible range leaves remain; the 4 enumeration
classes are disclosed above as not RS targets.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v337** — RS from P1423/P1424 only, split
   `held_out_v337`, zero prompt overlap against every v1–v336
   file, gated in-generator.
2. **RS ospfv3-under-FastEthernet** — profiles
   P1416–P1422 (part `rs_feospf`).
3. **Finalize** — additions assembly, manifest_v337_addendum
   with strict coverage before/after, BUILD_V337_LOG
   completion, git freeze check on v1–v336 files.

Split quota: the RS quota is set to the rule count (27 rules →
quota 27, the v290/v296/v303/v317 rule-count precedent extended
to this full-supply shape), so the realized split is expected
to be train 375 / dev 30 (scenario groups are 5-question
blocks; dev fills in whole groups until the quota is met).

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V337_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin is authorized (Avinash, 2026-12-02); the coverage
Pages / dashboard refresh is NOT done in this tranche (batched
by the coordinator), and the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

Generator: `gen_corpus_v337.py` (adapted from
gen_corpus_v336.py; disclosed adaptations: version v336 → v337
throughout, profile ids P1408–P1413/P1414/P1415 → P1416–P1422
train / P1423/P1424 holdout, all 27 remaining source paths of
the v156 supply (first pass v157, second pass v335, third pass
v336) replacing the v336 third-pass path set, rule design
carried from the v330 fourth-pass (24 leaves) + v331 final-pass
(3 leaves) designs, part name rs_feospf unchanged,
finalize base-file set extended through v336, coverage dir
v336cov → v337cov, tranche 333 → 334, RS precedent lists
extended through v336, RS split quota 24 → 27 (the rule count),
the finalize blocker text updated for
the ospfv3-under-FastEthernet fourth/final RS pass: the B1 tail now
states that all 27 remaining selected range
classes of the v156 ospfv3-under-FastEthernet supply are in scope for RS in v337 (fourth/final RS pass; v157 covered the first
24, v335 the next 24 and v336 the next 24, the 103 GO classes were built for IV/SR/TE in v156; no eligible range classes remain and the 4 enumeration
classes keep that depth and are not RS targets here)).
The adapted generator is diffed against gen_corpus_v336.py
(normalizing the renamed tokens) before any generation; the
only differences are the intended version/profile/supply/shape
changes above.
Verifiers: `verify_v337_common.py`, `verify_v337_holdout.py`,
`verify_v337_rs.py` (adapted from the v336 verifiers, same token
changes, with the RS verifier's profile set {P1416, P1417,
P1418, P1419, P1420, P1421, P1422} and the holdout verifier's
{P1423, P1424}).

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
