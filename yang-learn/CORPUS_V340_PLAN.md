# Corpus v340 plan — DEPTH tranche 337 (RS, ospfv3-under-AppGigabitEthernet profiles, SECOND pass, FULL-SUPPLY / FINAL pass over the eligible supply)

Status: written 2026-12-16 BEFORE any v340 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. Supplies are revisited in
first-pass order. WHY THIS SUPPLY (machine-checked 2026-12-16,
probe_one.py + derive_v340.py in hidden_files/v340probe/, one
supply probed per process): v339 exhausted the AppGigabitEthernet
interface-native supply (second/final RS pass, full-supply), and
the next supply in the global first-pass order is
ospfv3-under-AppGigabitEthernet (ground IV/SR/TE v166, first RS
pass v167) — the supply immediately after the AppGigabitEthernet
interface-native supply in that order (v166 follows v165). The
probe of that supply this run: exactly 103 classes, 99 range / 4
enumeration, 67 SR/TE-eligible, 0 PRE_EXCLUDED, matching the v166
derivation; v167 RS used 24 range classes; REMAINING_ELIGIBLE 75
with 0 classes excluded under the selection rule. This tranche
is the SECOND and FINAL RS pass over that supply, FULL-SUPPLY:
it RS-targets ALL 75 eligible range classes remaining after
v167, disjoint from the v167 leaves by construction
(machine-checked in the derivation, §1). 75 rules × 15 questions
= 1,125 RS records (under the ~2,000-record single-tranche bound,
so no split of the pass is needed). After this tranche the
eligible RS supply of the v166 ospfv3-under-AppGigabitEthernet
tree is EXHAUSTED under the selection rule (99 of 99 range
classes RS-covered; the 4 enumeration classes keep their v166
IV/SR/TE depth).
RS-only: hand-authored deployment profiles embedded in the
prompt, each rule a declarative predicate over one v166-ground
range leaf, 15 questions per rule, verdicts computed by the
predicate in the generator and re-evaluated independently by
fresh checker code that parses the rule text and the tested
value back out of the prompt. RS records carry
`validation: {tool: none}` — no yangson arbitration applies to
profile rules (v23–v339 RS precedent); the base schema facts
(ranges) come from pyang only, via `gen_corpus_v4.wide_facts` /
the v166 generator's `classes()` table, and every rule's source
path is a real constrained fact in that supply (re-verified
2026-12-16, §1 — the v166 derivation re-run this run in the RS
form: exactly 103 classes, 99 range / 4 enumeration, 67
SR/TE-eligible, 0 PRE_EXCLUDED, matching the v166 derivation; all
75 selected range paths present in the wide facts with types
identical to the §1 values, must/when-free on every leaf, AND
present in the v166 train/dev/holdout records, none among the 24
v167 RS leaves, and the 75 are exactly ALL the eligible classes
remaining in table order after the v167 selection under the
selection rule — machine-checked in derive_v340.py +
derive_out.txt in hidden_files/v340probe/, ALL_CLASSES_OK True;
the relative selection is identical, in order, to the v335
selection (24) followed by the v336 selection (24) and the v337
selection (27) over the FastEthernet counterpart supply).
Selection rule for this pass (unchanged from v281–v339): in
`classes()` table order, single (non-union) ranges with width
at least 6, admitting prompt nouns whose digits are
protocol-inherent or schema-inherent (the L2-factor leaves are
spelled as in the schema; the v297/v289/v292 precedents). Of the
75 range classes remaining after v167, ALL 75 are eligible under
this rule (the derivation reports 0 excluded).
SHAPE: 75 distinct leaves fill eighteen standard 4-rule train
profiles (72 leaves) plus one final 3-rule train profile, so
this tranche is 75 rules × 15 questions = 1,125 RS records, and
the holdout keeps the standard shape, 2 profiles × 4 rules × 15
= 120 records. Every profile targets DISTINCT leaves within
itself (the v23 guard). No pair rules are authored in this
tranche: all rules are standalone cap/floor/multiple/exactly
predicates (the v271 precedent). The holdout profiles
re-predicate 8 of the train leaves with different predicates,
thresholds and question values (the v23 precedent), so holdout
prompts are disjoint from train prompts by construction as well
as by the zero-overlap gate. No Codex gate.
Corpus v1–v339 files are FROZEN. All v340 work lands as new
files: `gen_corpus_v340.py`, `corpus/parts_v340/`,
`corpus/train_v340_additions.jsonl`,
`corpus/dev_v340_additions.jsonl`, `corpus/holdout_v340.jsonl`,
`corpus/BUILD_V340_LOG.md`, `corpus/manifest_v340_addendum.json`,
`verify_v340_rs.py`, `verify_v340_holdout.py`,
`verify_v340_common.py`. This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots. The public coverage data / dashboard
refresh is NOT done in this tranche (it is batched every 5
tranches by the coordinator); coverage is reported from the
last refresh.

Baseline (verified 2026-12-16 by line count / manifest
accounting): corpus total **218,079 train**, dev 14,010,
holdouts total 46,577. Coverage after v339 (strict,
v3_coverage.py, last refresh): **75,194 raw / 39,780 normalized** of
154,052 / 68,248 eligible (goal 77,026 raw = 50%; 75,194 =
97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v166,
so coverage is expected to stay flat — the gain is RS depth,
reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-16)

75 range classes selected from the v166 `classes()` table (the
v166 derivation re-run 2026-12-16: exactly 103 classes, 99
range / 4 enumeration, 67 SR/TE-eligible, 0 PRE_EXCLUDED;
every selected path present in transparent form, type/range
identical to the values below, `must=[]` / `when=[]` on every
leaf by the v166 class filter, all 75 present in the v166
records, none among the 24 v167 RS leaves, and the 75 are
exactly all the eligible classes remaining in table order
after the v167 selection under the selection rule above —
machine-checked in derive_v340.py). Prompt nouns spell
schema-inherent digits as in the schema (see the selection
rule above). All paths are under
`/native/interface/AppGigabitEthernet/ospfv3`.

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
remain after this pass; all 4 enumeration classes of the v166
GO set keep their v166 IV/SR/TE depth. The four ospfv3 NO-GO
classes of the probe stay excluded at plan time.

Predicate vocabulary (v271 style): cap, floor, multiple,
exactly. Every tested value lies inside the leaf's base schema
range — the profile is always the stricter constraint.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P1442/P1443 v339
holdout — verified by a corpus-wide profile-id scan in
derive_v340.py, highest in use = P1443).
v340 train = **P1444–P1462**; v340 holdout = **P1463/P1464**
(reserved — never in any train/dev record; the generator
asserts this).
Train profiles (18 × 4 rules × 15 + 1 × 3 rules × 15 = 1,125 total). Leaf
letters in §1 order (A = the first §1 leaf, in order through
BW = the 75th). Rule design carried from v335 (its 24 rules,
for leaves A–X), v336 (its 24 rules, for leaves Y–AV) and v337
(its 27 rules, for leaves AW–BW) unchanged — predicates,
thresholds and question values are those designs applied to
the AppGigabitEthernet leaves (the ranges are identical; only
the interface list type in the paths, the profile ids and the
profile titles change, so no prompt can collide with a
v335/v336/v337 record — gated by the dedupe check against
every earlier file).

- **P1444 ospfv3 cost-config full pass standard**: (1) A cap 32768; (2) B floor 10; (3) C multiple of 5; (4) D exactly 50.
- **P1445 ospfv3 cost-config cost full pass standard**: (1) E cap 75; (2) F floor 1000; (3) G multiple of 5; (4) H exactly 10000.
- **P1446 ospfv3 cost weight full pass standard**: (1) I cap 80; (2) J floor 20; (3) K multiple of 10; (4) L exactly 40.
- **P1447 ospfv3 manet multi-area full pass standard**: (1) M cap 60000; (2) N floor 500; (3) O multiple of 1000; (4) P exactly 32768.
- **P1448 ospfv3 process cost-config full pass standard**: (1) Q cap 90; (2) R floor 10; (3) S multiple of 5; (4) T exactly 70.
- **P1449 ospfv3 process cost full pass standard**: (1) U cap 60; (2) V floor 2000; (3) W multiple of 5; (4) X exactly 5000.
- **P1450 ospfv3 process cost weight full pass standard**: (1) Y cap 80; (2) Z floor 20; (3) AA multiple of 10; (4) AB exactly 5000.
- **P1451 ospfv3 process hello ipv4 cost-config full pass standard**: (1) AC cap 30; (2) AD floor 1000; (3) AE multiple of 5; (4) AF exactly 10000.
- **P1452 ospfv3 process ipv4 cost-config weight full pass standard**: (1) AG cap 75; (2) AH floor 10; (3) AI multiple of 5; (4) AJ exactly 50.
- **P1453 ospfv3 process ipv4 cost-config cost full pass standard**: (1) AK cap 50000; (2) AL floor 2000; (3) AM multiple of 5; (4) AN exactly 5000.
- **P1454 ospfv3 process ipv4 cost weight full pass standard**: (1) AO cap 80; (2) AP floor 20; (3) AQ multiple of 10; (4) AR exactly 40.
- **P1455 ospfv3 process ipv4 interval multi-area full pass standard**: (1) AS cap 120; (2) AT floor 1000; (3) AU multiple of 1000; (4) AV exactly 12345.
- **P1456 ospfv3 process ipv4 interval ipv6 cost-config full pass standard**: (1) AW cap 120; (2) AX floor 10; (3) AY multiple of 5; (4) AZ exactly 10000.
- **P1457 ospfv3 process ipv6 cost-config weight full pass standard**: (1) BA cap 75; (2) BB floor 10; (3) BC multiple of 5; (4) BD exactly 50.
- **P1458 ospfv3 process ipv6 cost-config cost full pass standard**: (1) BE cap 50000; (2) BF floor 2000; (3) BG multiple of 5; (4) BH exactly 5000.
- **P1459 ospfv3 process ipv6 cost weight full pass standard**: (1) BI cap 80; (2) BJ floor 20; (3) BK multiple of 10; (4) BL exactly 40.
- **P1460 ospfv3 process ipv6 cost interval full pass standard**: (1) BM cap 30000; (2) BN floor 60; (3) BO multiple of 1000; (4) BP exactly 12345.
- **P1461 ospfv3 process ipv6 multi-area priority full pass standard**: (1) BQ cap 50000; (2) BR floor 10; (3) BS multiple of 100; (4) BT exactly 20000.
- **P1462 ospfv3 process interval full pass final standard**: (1) BU cap 60000; (2) BV floor 1000; (3) BW multiple of 1000.

Holdout profiles (2 × 4 rules × 15 = 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold from its train rule — the v23 precedent;
rule design carried from the v335 holdout):

- **P1463 ospfv3 holdout full pass standard**: (1) A floor 1000; (2) F cap 50000; (3) J cap 90; (4) O exactly 12345.
- **P1464 ospfv3 holdout full pass relation standard**: (1) C cap 60; (2) M multiple of 1000; (3) Q floor 20; (4) U floor 30.

Leaf accounting: train rules touch 75 leaf-slots over 75
distinct range leaves (every leaf exactly 1 slot). Holdout
rules touch 8 further leaf-slots over 8 of the train leaves,
each with a different predicate and threshold from its train
rule. No eligible range leaves remain; the 4 enumeration
classes are disclosed above as not RS targets.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v340** — RS from P1463/P1464 only, split
   `held_out_v340`, zero prompt overlap against every v1–v339
   file, gated in-generator.
2. **RS ospfv3-under-AppGigabitEthernet** — profiles P1444–P1462
   (part `rs_ageospf`).
3. **Finalize** — additions assembly, manifest_v340_addendum
   with strict coverage before/after, BUILD_V340_LOG
   completion, git freeze check on v1–v339 files.

Split quota: the v318 precedent sets the RS split quota to the
rule count (75 rules → quota 75), so the realized split is
expected to be train 1,050 / dev 75 regardless of hash order
(scenario groups are 5-question blocks; the first groups in
hash order fill the dev quota).

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V340_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin is authorized (Avinash, 2026-12-02); the coverage
Pages / dashboard refresh is NOT done in this tranche (batched
by the coordinator), and the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

Generator: `gen_corpus_v340.py` (adapted from
gen_corpus_v335.py with the v336 and v337 train profiles spliced
in; disclosed adaptations: version v335 → v340 throughout,
profile ids P1400-P1405/P1406/P1407 → P1444-P1449 train /
P1463/P1464 holdout plus the spliced v336 train profiles
P1408-P1413 → P1450-P1455 and the spliced v337 train profiles
P1416-P1422 → P1456-P1462, interface list type FastEthernet →
AppGigabitEthernet in all 75 source paths, supply v166 (first
pass v167) replacing the FastEthernet counterpart supply
v156/v157, the v336 block of 24 leaves renamed to letters
Y/Z/AA–AV and the v337 block of 27 leaves renamed to letters
AW–BW and spliced after the first 24 leaves, part name
rs_feospf → rs_ageospf, split quota 24 → 75, finalize base-file
set extended through v339, coverage dir v335cov → v340cov,
tranche 332 → 337, RS precedent lists extended through v339,
profile titles' pass wording (second/third/fourth pass) →
full pass, the finalize blocker text updated for the
ospfv3-under-AppGigabitEthernet second/final full-supply RS
pass: the B1 tail now cites the 63 NO-GO AppGigabitEthernet
classes of the v164 probe and the ospfv3 multi-area-id-cost
rejection list extended with v166).
The adapted generator is diffed against gen_corpus_v335.py
(normalizing the renamed tokens) before any generation; the
only differences are the intended version/profile/supply/shape
changes above.
Verifiers: `verify_v340_common.py`, `verify_v340_holdout.py`,
`verify_v340_rs.py` (adapted from the v335 verifiers, same
token changes, with the RS verifier's profile set
{P1444, P1445, P1446, P1447, P1448, P1449, P1450, P1451, P1452, P1453, P1454, P1455, P1456, P1457, P1458, P1459, P1460, P1461, P1462} and the holdout verifier's
{P1463, P1464}).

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

