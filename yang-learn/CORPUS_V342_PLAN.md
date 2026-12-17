# Corpus v342 plan — DEPTH tranche 339 (RS, ospfv3-under-Dialer profiles, SECOND pass, FULL-SUPPLY / FINAL pass over the eligible supply) — LANE A, STAGING MODE

Status: written 2026-12-16 BEFORE any v342 generation, in
PARALLEL-LANE STAGING MODE: all v342 artifacts land in the lane-a
staging dir (`hidden_files/continuous-gen/staging/lane-a/v342/`),
never in `yang-learn/corpus/`; no git commit/push by this lane —
the coordinator copies the staged files in, re-runs the overlap
checker against the full on-disk corpus, and commits in version
order. Generator/verifiers live in `hidden_files/v342probe/`.
Standing direction and method as in v340/v341: dataset generation
runs freely; $0 spend; NO training, NO Hugging Face publishing,
NO dashboard/coverage refresh in this tranche.

## Supply taken (and why)

ASSIGNED supply: the Dialer interface-native supply (ground
v178, first RS pass v179). Machine-checked this run
(native_check.py in hidden_files/v342probe/, NATIVE_ALL_OK
True): the v178 in-scope supply is exactly **6 classes, 6 range /
0 enumeration** (backup/interface and uplink-extension/interface
CEM-ACR/Loopback/MFR leaves); all 6 are eligible under the
selection rule (single non-union range, width ≥ 6) and all 6 were
RS-covered by v179 (its used-path set, AST-extracted with the DI
base constant resolved, is exactly the v178 plan §1 set; each
path verified present in the cached pyang wide facts with the
plan type/range, must/when-free, and present in the v178
records). **REMAINING_ELIGIBLE = 0 — the Dialer interface-native
supply is EXHAUSTED.** (The frontier inventory's ~81-class
estimate for the "Dialer native" row was an estimate-tier figure;
the machine check above supersedes it.) Per the tranche
instruction, this tranche therefore moves to the NEXT supply in
the lane's order: **ospfv3-under-Dialer** (ground IV/SR/TE v180,
first RS pass v181).

ospfv3-under-Dialer derivation (machine-checked 2026-12-16 by
the probe_one-method frontier probe over gen_corpus_v180 /
gen_corpus_v181 — classes() re-run + AST extraction of RS-used
leaves, the same method as v341probe/probe_one.py; result row in
the frontier probe output): exactly **103 classes, 99 range / 4
enumeration, 67 SR/TE-eligible, 0 PRE_EXCLUDED**, matching the
v180 derivation; v181 RS used **24** range classes;
**REMAINING_ELIGIBLE 75 with 0 classes excluded** under the
selection rule. The 75 remaining paths, in classes() table
order, are identical in order to the generator's 75 P_* path
constants (verified programmatically this run, MATCH_ORDER
True) and identical after list-type normalization to the v340
selection over the AppGigabitEthernet counterpart supply. This
tranche is the SECOND and FINAL RS pass over that supply,
FULL-SUPPLY: it RS-targets ALL 75 eligible range classes
remaining after v181, disjoint from the v181 leaves by
construction. 75 rules × 15 questions = 1,125 RS records. After
this tranche the eligible RS supply of the v180
ospfv3-under-Dialer tree is EXHAUSTED under the selection rule
(99 of 99 range classes RS-covered; the 4 enumeration classes
keep their v180 IV/SR/TE depth).
Note on derivation tooling: the first two in-process
derive_v342.py runs were OOM-killed under parallel-lane memory
contention (four lanes probing simultaneously; the
coordinator's own frontier probe of the Dialer-native supply
likewise returned "no output"), so the derivation was first
split into single-load processes per the one-supply-per-probe
rule — native_check.py (facts-cache + text, no pyang load) for
the native supply and the probe_one-method frontier probe (one
pyang load) for the ospfv3 supply — and, once contention
cleared, BOTH full derive_v342.py runs were completed in their
own processes before finalize: native (derive_native_out.txt:
6 classes, 6 range / 0 enumeration, v179 used 6,
REMAINING_ELIGIBLE 0, ALL_CLASSES_OK True) and ospfv3
(derive_out.txt: 103 classes, 99 range / 4 enumeration, 67
SR/TE-eligible, 0 PRE_EXCLUDED, v181 used 24,
REMAINING_ELIGIBLE 75, EXCLUDED_REMAINING 0, relative selection
matches v340, ALL_CLASSES_OK True, HIGHEST_PROFILE_ID P1469).
All three derivations agree on every number used in this plan.

RS-only: hand-authored deployment profiles embedded in the
prompt, each rule a declarative predicate over one v180-ground
range leaf, 15 questions per rule, verdicts computed by the
predicate in the generator and re-evaluated independently by
fresh checker code that parses the rule text and the tested
value back out of the prompt. RS records carry
`validation: {tool: none}` — no yangson arbitration applies to
profile rules (v23–v341 RS precedent); the base schema facts
(ranges) come from pyang only, via `gen_corpus_v4.wide_facts` /
the v180 generator's `classes()` table.
Selection rule for this pass (unchanged from v281–v341): in
`classes()` table order, single (non-union) ranges with width
at least 6, admitting prompt nouns whose digits are
protocol-inherent or schema-inherent (the L2-factor leaves are
spelled as in the schema; the v297/v289/v292 precedents). Of the
75 range classes remaining after v181, ALL 75 are eligible
under this rule (0 excluded).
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

Baseline (verified, per tranche instruction): corpus total
**219,269 train**, dev 14,095, holdouts total 46,817. Coverage
after v341 (strict, v3_coverage.py, last refresh): **75,194
raw / 39,780 normalized** of 154,052 / 68,248 eligible (goal
77,026 raw = 50%; 75,194 = 97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v180,
so coverage is expected to stay flat — the gain is RS depth,
reported as such. No coverage refresh is run in staging mode.

## 1. Source paths (pyang facts, re-verified 2026-12-16)

75 range classes selected from the v180 `classes()` table (the
v180 derivation re-run 2026-12-16 by the frontier probe:
exactly 103 classes, 99 range / 4 enumeration, 67
SR/TE-eligible, 0 PRE_EXCLUDED; every selected path present in
transparent form, type/range identical to the values below,
`must=[]` / `when=[]` on every leaf by the v180 class filter,
all 75 present in the v180 records, none among the 24 v181 RS
leaves, and the 75 are exactly all the eligible classes
remaining in table order after the v181 selection under the
selection rule above). Prompt nouns spell schema-inherent
digits as in the schema (see the selection rule above). All
paths are under `/native/interface/Dialer/ospfv3`.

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
remain after this pass; all 4 enumeration classes of the v180
GO set keep their v180 IV/SR/TE depth. The four ospfv3 NO-GO
classes of the v178 probe stay excluded at plan time. The
Dialer interface-native supply (v178/v179) is likewise not a
target: its eligible RS supply was exhausted by v179 itself
(probe evidence above).

Predicate vocabulary (v271 style): cap, floor, multiple,
exactly. Every tested value lies inside the leaf's base schema
range — the profile is always the stricter constraint.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P1468/P1469 v341
holdout — verified by a corpus-wide profile-id scan of the
committed gen_corpus_v*.py generators, highest in use = P1469).
v342 train = **P1470–P1488**; v342 holdout = **P1489/P1490**
(reserved — never in any train/dev record; the generator
asserts this).
Train profiles (18 × 4 rules × 15 + 1 × 3 rules × 15 = 1,125 total). Leaf
letters in §1 order (A = the first §1 leaf, in order through
BW = the 75th). Rule design carried from v335 (its 24 rules,
for leaves A–X), v336 (its 24 rules, for leaves Y–AV) and v337
(its 27 rules, for leaves AW–BW) unchanged — predicates,
thresholds and question values are those designs applied to
the Dialer leaves (the ranges are identical; only
the interface list type in the paths, the profile ids and the
profile titles change, so no prompt can collide with a
v335/v336/v337 record — gated by the dedupe check against
every earlier file).

- **P1470 ospfv3 cost-config full pass standard**: (1) A cap 32768; (2) B floor 10; (3) C multiple of 5; (4) D exactly 50.
- **P1471 ospfv3 cost-config cost full pass standard**: (1) E cap 75; (2) F floor 1000; (3) G multiple of 5; (4) H exactly 10000.
- **P1472 ospfv3 cost weight full pass standard**: (1) I cap 80; (2) J floor 20; (3) K multiple of 10; (4) L exactly 40.
- **P1473 ospfv3 manet multi-area full pass standard**: (1) M cap 60000; (2) N floor 500; (3) O multiple of 1000; (4) P exactly 32768.
- **P1474 ospfv3 process cost-config full pass standard**: (1) Q cap 90; (2) R floor 10; (3) S multiple of 5; (4) T exactly 70.
- **P1475 ospfv3 process cost full pass standard**: (1) U cap 60; (2) V floor 2000; (3) W multiple of 5; (4) X exactly 5000.
- **P1476 ospfv3 process cost weight full pass standard**: (1) Y cap 80; (2) Z floor 20; (3) AA multiple of 10; (4) AB exactly 5000.
- **P1477 ospfv3 process hello ipv4 cost-config full pass standard**: (1) AC cap 30; (2) AD floor 1000; (3) AE multiple of 5; (4) AF exactly 10000.
- **P1478 ospfv3 process ipv4 cost-config weight full pass standard**: (1) AG cap 75; (2) AH floor 10; (3) AI multiple of 5; (4) AJ exactly 50.
- **P1479 ospfv3 process ipv4 cost-config cost full pass standard**: (1) AK cap 50000; (2) AL floor 2000; (3) AM multiple of 5; (4) AN exactly 5000.
- **P1480 ospfv3 process ipv4 cost weight full pass standard**: (1) AO cap 80; (2) AP floor 20; (3) AQ multiple of 10; (4) AR exactly 40.
- **P1481 ospfv3 process ipv4 interval multi-area full pass standard**: (1) AS cap 120; (2) AT floor 1000; (3) AU multiple of 1000; (4) AV exactly 12345.
- **P1482 ospfv3 process ipv4 interval ipv6 cost-config full pass standard**: (1) AW cap 120; (2) AX floor 10; (3) AY multiple of 5; (4) AZ exactly 10000.
- **P1483 ospfv3 process ipv6 cost-config weight full pass standard**: (1) BA cap 75; (2) BB floor 10; (3) BC multiple of 5; (4) BD exactly 50.
- **P1484 ospfv3 process ipv6 cost-config cost full pass standard**: (1) BE cap 50000; (2) BF floor 2000; (3) BG multiple of 5; (4) BH exactly 5000.
- **P1485 ospfv3 process ipv6 cost weight full pass standard**: (1) BI cap 80; (2) BJ floor 20; (3) BK multiple of 10; (4) BL exactly 40.
- **P1486 ospfv3 process ipv6 cost interval full pass standard**: (1) BM cap 30000; (2) BN floor 60; (3) BO multiple of 1000; (4) BP exactly 12345.
- **P1487 ospfv3 process ipv6 multi-area priority full pass standard**: (1) BQ cap 50000; (2) BR floor 10; (3) BS multiple of 100; (4) BT exactly 20000.
- **P1488 ospfv3 process interval full pass final standard**: (1) BU cap 60000; (2) BV floor 1000; (3) BW multiple of 1000.

Holdout profiles (2 × 4 rules × 15 = 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold from its train rule — the v23 precedent;
rule design carried from the v335 holdout):

- **P1489 ospfv3 holdout full pass standard**: (1) A floor 1000; (2) F cap 50000; (3) J cap 90; (4) O exactly 12345.
- **P1490 ospfv3 holdout full pass relation standard**: (1) C cap 60; (2) M multiple of 1000; (3) Q floor 20; (4) U floor 30.

Leaf accounting: train rules touch 75 leaf-slots over 75
distinct range leaves (every leaf exactly 1 slot). Holdout
rules touch 8 further leaf-slots over 8 of the train leaves,
each with a different predicate and threshold from its train
rule. No eligible range leaves remain; the 4 enumeration
classes are disclosed above as not RS targets.


## 3. Batch order

0. This plan (staged before generating).
1. **Holdout-v342** — RS from P1489/P1490 only, split
   `held_out_v342`, zero prompt overlap against every v1–v341
   file, gated in-generator, staged to
   `staging/lane-a/v342/holdout_v342.jsonl`.
2. **RS ospfv3-under-Dialer** — profiles P1470–P1488
   (part `rs_dialerospf`, staged in v342probe/parts_v342/).
3. **Finalize (staging)** — additions assembly into the staging
   dir (train_v342_additions.jsonl, dev_v342_additions.jsonl,
   manifest_v342_addendum.json), BUILD_V342_LOG.md completion.
   NO coverage refresh, NO git commit/push, NO writes to
   yang-learn/corpus/.

Split quota: the v318 precedent sets the RS split quota to the
rule count (75 rules → quota 75), so the realized split is
expected to be train 1,050 / dev 75 regardless of hash order
(scenario groups are 5-question blocks; the first groups in
hash order fill the dev quota).

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V342_LOG.md entry. Publishing:
none in staging mode.

Generator: `gen_corpus_v342.py` (in hidden_files/v342probe/;
adapted from gen_corpus_v340.py by adapt.py there; disclosed
adaptations: version v340 → v342 throughout, tranche 337 → 339,
profile ids P1444–P1462/P1463/P1464 → P1470–P1488 train /
P1489/P1490 holdout, interface list type AppGigabitEthernet →
Dialer in all 75 source paths, supply v166 (first pass v167)
replaced by v180 (first pass v181), part name rs_ageospf →
rs_dialerospf, split quota unchanged at 75, finalize base-file
set extended through v341, RS precedent lists extended through
v341, the finalize blocker text updated for the
ospfv3-under-Dialer second/final full-supply RS pass: the B1
tail now cites the 20 NO-GO Dialer classes of the v178 probe
and the ospfv3 multi-area-id-cost rejection list extended with
v180; STAGING adaptations: the generator file lives in
v342probe/ with HERE pinned to yang-learn for reads, PARTS
points at v342probe/parts_v342/, HOLDOUT_FILE and all finalize
outputs (train/dev additions, manifest) point at the lane-a
staging dir, and the finalize coverage computation is replaced
by the flat v341 baseline values with an explicit
not-recomputed note — no file is written into yang-learn/corpus/
and no coverage/dashboard refresh is run).
Verifiers: `verify_v342_common.py`, `verify_v342_holdout.py`,
`verify_v342_rs.py` (in hidden_files/v342probe/; adapted from
the v340 verifiers, same token changes, with the RS verifier's
profile set {P1470…P1488} and the holdout verifier's
{P1489, P1490}, reading the staged/probe files and checking
overlap against the full on-disk corpus plus the staged
holdout/part files).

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
