# Corpus v330 plan — DEPTH tranche 327 (RS, ospfv3-under-FourHundredGigE profiles, FOURTH pass)

Status: written 2026-12-16 BEFORE any v330 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v329 completed the third RS
pass over the v146 ospfv3-under-FourHundredGigE supply and its
log named the next frontier: the fourth RS pass over that same
supply, following the v321–v324 multi-pass precedent over the
ospfv3-under-TwoHundredGigE supply (further RS passes
over the same supply, in `classes()` table order, disjoint from
every earlier pass by construction). This tranche is the
FOURTH RS pass over the v146 supply: it RS-targets the FIRST 24
eligible range classes remaining after the v147 first pass, the
v328 second pass and the v329 third pass, disjoint from the 72 v147+v328+v329 leaves by
construction (machine-checked in the derivation, §1).
RS-only: hand-authored deployment profiles embedded in the
prompt, each rule a declarative predicate over one v146-ground
range leaf, 15 questions per rule, verdicts computed by the
predicate in the generator and re-evaluated independently by
fresh checker code that parses the rule text and the tested
value back out of the prompt. RS records carry
`validation: {tool: none}` — no yangson arbitration applies to
profile rules (v23–v329 RS precedent); the base schema facts
(ranges) come from pyang only, via `gen_corpus_v4.wide_facts` /
the v146 generator's `classes()` table, and every rule's source
path is a real constrained fact in that supply (re-verified
2026-12-16, §1 — the v146 derivation re-run this run: exactly 103
classes, 99 range / 4 enumeration, 67 SR/TE-eligible, 0
PRE_EXCLUDED, matching the v146 derivation; all 24 selected range
paths present in the wide facts with types identical to the §1
values, must/when-free on every leaf, AND present in the v146
train/dev/holdout records, none among the 72 v147+v328+v329 RS leaves,
and the 24 are exactly the first 24 eligible classes in table
order after the v147+v328+v329 selections under the selection rule, and identical
after list-type normalization to the v323 fourth-pass selection —
machine-checked in derive_v330.py + derive_out.txt in
hidden_files/v330probe/, ALL_CLASSES_OK True).
Selection rule for this pass (unchanged from v281–v329): in
`classes()` table order, single (non-union) ranges with width
at least 6, admitting prompt nouns whose digits are
protocol-inherent or schema-inherent (the L2-factor leaves are
spelled as in the schema; the v289/v292 precedents). Of the 27
range classes remaining after v147+v328+v329, ALL 27 are eligible under
this rule (the derivation reports 0 excluded); this tranche
takes the first 24 in table order and the other 3 remain for
the final RS pass over this supply. Every profile targets
DISTINCT leaves within itself (the v23 guard). No pair rules
are authored in this tranche: all rules are standalone
cap/floor/multiple/exactly predicates (the v271 precedent). The
holdout profiles re-predicate 8 of the train leaves with
different predicates, thresholds and question values (the v23
precedent), so holdout prompts are disjoint from train prompts
by construction as well as by the zero-overlap gate. No Codex
gate.
Corpus v1–v329 files are FROZEN. All v330 work lands as new
files: `gen_corpus_v330.py`, `corpus/parts_v330/`,
`corpus/train_v330_additions.jsonl`,
`corpus/dev_v330_additions.jsonl`, `corpus/holdout_v330.jsonl`,
`corpus/BUILD_V330_LOG.md`, `corpus/manifest_v330_addendum.json`,
`verify_v330_rs.py`, `verify_v330_holdout.py`,
`verify_v330_common.py`. This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots.

Baseline (verified 2026-12-16 by line count / manifest
accounting): corpus total **215,124 train**, dev 13,785,
holdouts total 45,452. Coverage after v329 (strict,
v3_coverage.py): **75,194 raw / 39,780 normalized** of
154,052 / 68,248 eligible (goal 77,026 raw = 50%; 75,194 =
97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v146,
so coverage is expected to stay flat — the gain is RS depth,
reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-16)

24 range classes selected from the v146 `classes()` table (the
v146 derivation re-run 2026-12-16: exactly 103 classes, 99
range / 4 enumeration, 67 SR/TE-eligible, 0 PRE_EXCLUDED;
every selected path present in transparent form, type/range
identical to the values below, `must=[]` / `when=[]` on every
leaf by the v146 class filter, all 24 present in the v146
records, none among the 72 v147+v328+v329 RS leaves — machine-checked in
derive_v330.py). Prompt nouns spell schema-inherent digits
as in the schema (see the selection rule above). All paths
are under `/native/interface/FourHundredGigE/ospfv3`.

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
classes of the v146 supply (they keep their v146 IV/SR/TE depth
and remain for the final RS pass over this supply) and all 4
enumeration classes of the v146 GO set; they keep their v146
IV/SR/TE depth. The four ospfv3 NO-GO classes of the v144 probe
stay excluded at plan time.

Predicate vocabulary (v271 style): cap, floor, multiple,
exactly. Every tested value lies inside the leaf's base schema
range — the profile is always the stricter constraint.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P1367/P1368 v329
holdout — verified by a corpus-wide profile-id scan in
derive_v330.py, highest in use = P1368).
v330 train = **P1369–P1374**; v330 holdout = **P1375/P1376**
(reserved — never in any train/dev record; the generator
asserts this).
Train profiles (6 × 4 rules × 15 = 360 total). Leaf letters in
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
multi-area-id cost. Rule design carried from v323 (the identical
ospfv3-under-TwoHundredGigE fourth-pass design) unchanged
— predicates, thresholds and question values are the v323
fourth-pass design applied to the FourHundredGigE leaves
(the ranges are identical; only the interface list type in the
paths and the profile ids change, so no prompt can collide
with a v323 record — gated by the dedupe check against every
earlier file).

- **P1369 ospfv3 process ipv4 interval ipv6 cost-config fourth pass standard**: (1) A cap
  120; (2) B floor 10; (3) C multiple of 5; (4) D exactly
  10000.
- **P1370 ospfv3 process ipv6 cost-config weight fourth pass standard**: (1) E cap
  75; (2) F floor 10; (3) G multiple of 5; (4) H exactly
  50.
- **P1371 ospfv3 process ipv6 cost-config cost fourth pass standard**: (1) I cap
  50000; (2) J floor 2000; (3) K multiple of 5; (4) L exactly
  5000.
- **P1372 ospfv3 process ipv6 cost weight fourth pass standard**: (1) M cap
  80; (2) N floor 20; (3) O multiple of 10; (4) P exactly
  40.
- **P1373 ospfv3 process ipv6 cost interval fourth pass standard**: (1) Q cap
  30000; (2) R floor 60; (3) S multiple of 1000; (4) T exactly
  12345.
- **P1374 ospfv3 process ipv6 multi-area priority fourth pass standard**: (1) U cap
  50000; (2) V floor 10; (3) W multiple of 100; (4) X exactly
  20000.

Holdout profiles (2 × 4 rules × 15 = 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold from its train rule — the v23 precedent):

- **P1375 ospfv3 holdout fourth pass standard**: (1) A floor
  60; (2) F cap 90; (3) J cap 50000; (4) X exactly 34567.
- **P1376 ospfv3 holdout fourth pass relation standard**: (1) C cap
  60; (2) I multiple of 1000; (3) Q floor 1000; (4) U floor 5000.

Leaf accounting: train rules touch 24 leaf-slots over 24
distinct range leaves (every leaf exactly 1 slot). Holdout
rules touch 8 further leaf-slots over 8 of the train leaves,
each with a different predicate and threshold from its train
rule. The other 3 eligible range leaves and the 4 enumeration
classes are disclosed above as not RS targets.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v330** — RS from P1375/P1376 only, split
   `held_out_v330`, zero prompt overlap against every v1–v329
   file, gated in-generator.
2. **RS ospfv3-under-FourHundredGigE** — profiles
   P1369–P1374 (part `rs_400ospf`).
3. **Finalize** — additions assembly, manifest_v330_addendum
   with strict coverage before/after, BUILD_V330_LOG
   completion, git freeze check on v1–v329 files.

Split quota: the standard RS quota 24 for the 360-record RS
part (realized train 335 / dev 25, the v23–v329 pattern).

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V330_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

Generator: `gen_corpus_v330.py` (adapted from
gen_corpus_v323.py; disclosed adaptations: version v323 → v330
throughout, profile ids P1323–P1328/P1329/P1330 → P1369–P1374
train / P1375/P1376 holdout, interface list type
TwoHundredGigE → FourHundredGigE in all 24 source paths,
supply v146 (first pass v147, second pass v328, third pass v329) replacing the TwoHundredGigE
counterpart supply v136/v137/v321/v322, part name rs_200ospf → rs_400ospf,
finalize base-file set extended through v329, coverage dir
v323cov → v330cov, tranche 320 → 327, RS precedent lists
extended through v329, the finalize blocker text updated for
the ospfv3-under-FourHundredGigE fourth RS pass: the B1 tail now
cites the 61 NO-GO FourHundredGigE classes of the v144 probe and
the ospfv3 multi-area-id-cost rejection list extended with v146).
The adapted generator is diffed against gen_corpus_v323.py
(normalizing the renamed tokens) before any generation; the
only differences are the intended version/profile/supply/shape
changes above.
Verifiers: `verify_v330_common.py`, `verify_v330_holdout.py`,
`verify_v330_rs.py` (adapted from the v323 verifiers, same token
changes, with the RS verifier's profile set {P1369, P1370,
P1371, P1372, P1373, P1374} and the holdout verifier's
{P1375, P1376}).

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
