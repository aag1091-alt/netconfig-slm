# Corpus v344 plan — DEPTH tranche 341 (RS, ospfv3-under-Loopback profiles, SECOND pass, FULL-SUPPLY / FINAL pass over the eligible supply)

Status: written 2026-12-16 BEFORE any v344 generation, in
PARALLEL-LANE STAGING MODE (lane C): all v344 artifacts are
generated into the staging dir
`hidden_files/continuous-gen/staging/lane-c/v344/` and are NOT
written into `yang-learn/corpus/` and NOT committed by this lane —
the coordinator copies the staged files in, re-runs the overlap
checker against the full on-disk corpus, and commits in version
order. Avinash's standing direction as clarified 2026-12-02
applies as in every tranche: dataset generation runs freely (the
ONLY thing held is model TRAINING — $0 spend, no paid jobs, no
Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. Supplies are revisited in
first-pass order. WHY THIS SUPPLY (machine-checked 2026-12-16,
probe_one.py + derive_v344b.py in hidden_files/v344probe/, one
supply probed per process): this lane's first supply in its
family group is ospfv3-under-Loopback (ground IV/SR/TE v228,
first RS pass v229). The probe of that supply this run: exactly
103 classes, 99 range / 4 enumeration, 67 SR/TE-eligible, 0
PRE_EXCLUDED, matching the v228 derivation; v229 RS used 24
range classes; REMAINING_ELIGIBLE 75 with 0 classes excluded
under the selection rule. This tranche is the SECOND and FINAL
RS pass over that supply, FULL-SUPPLY: it RS-targets ALL 75
eligible range classes remaining after v229, disjoint from the
v229 leaves by construction (machine-checked in the derivation,
§1). 75 rules × 15 questions = 1,125 RS records (under the
~2,000-record single-tranche bound, so no split of the pass is
needed). After this tranche the eligible RS supply of the v228
ospfv3-under-Loopback tree is EXHAUSTED under the selection rule
(99 of 99 range classes RS-covered; the 4 enumeration classes
keep their v228 IV/SR/TE depth).
RS-only: hand-authored deployment profiles embedded in the
prompt, each rule a declarative predicate over one v228-ground
range leaf, 15 questions per rule, verdicts computed by the
predicate in the generator and re-evaluated independently by
fresh checker code that parses the rule text and the tested
value back out of the prompt. RS records carry
`validation: {tool: none}` — no yangson arbitration applies to
profile rules (v23–v341 RS precedent); the base schema facts
(ranges) come from pyang only, via `gen_corpus_v4.wide_facts` /
the v228 generator's `classes()` table, and every rule's source
path is a real constrained fact in that supply (re-verified
2026-12-16, §1 — the v228 derivation re-run this run in the RS
form: exactly 103 classes, 99 range / 4 enumeration, 67
SR/TE-eligible, 0 PRE_EXCLUDED, matching the v228 derivation; all
75 selected range paths present in the wide facts with types
identical to the §1 values, must/when-free on every leaf, AND
present in the v228 train/dev/holdout records, none among the 24
v229 RS leaves, and the 75 are exactly ALL the eligible classes
remaining in table order after the v229 selection under the
selection rule — machine-checked in probe_one.py (the classes()
process) + derive_v344b.py (the facts/records process) +
derive_out.txt in hidden_files/v344probe/, ALL_CLASSES_OK True;
the relative selection is identical, in order, to the v340
selection over the AppGigabitEthernet counterpart supply.
Derivation split disclosure: the combined single-process
derive (classes() + wide_facts in one process, the v340 form)
was OOM-killed twice under parallel-lane memory contention, so
the derivation was split into the probe process (classes()) and
a light facts process (derive_v344b.py) — the same two
machine checks, in two processes, per the one-supply-per-probe-
process rule).
Selection rule for this pass (unchanged from v281–v341): in
`classes()` table order, single (non-union) ranges with width
at least 6, admitting prompt nouns whose digits are
protocol-inherent or schema-inherent (the L2-factor leaves are
spelled as in the schema; the v297/v289/v292 precedents). Of the
75 range classes remaining after v229, ALL 75 are eligible under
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
Corpus v1–v341 files are FROZEN. All v344 work lands as staged
files in the staging dir: `CORPUS_V344_PLAN.md`,
`BUILD_V344_LOG.md`, `manifest_v344_addendum.json`,
`train_v344_additions.jsonl`, `dev_v344_additions.jsonl`,
`holdout_v344.jsonl` (generator + verifiers + parts live in
hidden_files/v344probe/). This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots. The public coverage data / dashboard
refresh is NOT done in this tranche (staging mode; the
coordinator handles it); coverage is reported from the last
refresh.

Baseline (verified 2026-12-16 by line count / manifest
accounting): corpus total **219,269 train**, dev 14,095,
holdouts total 46,817. Coverage after v341 (strict,
v3_coverage.py, last refresh): **75,194 raw / 39,780 normalized** of
154,052 / 68,248 eligible (goal 77,026 raw = 50%; 75,194 =
97.6% of the goal).
This is a DEPTH tranche over leaves already evidenced in v228,
so coverage is expected to stay flat — the gain is RS depth,
reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-16)

75 range classes selected from the v228 `classes()` table (the
v228 derivation re-run 2026-12-16: exactly 103 classes, 99
range / 4 enumeration, 67 SR/TE-eligible, 0 PRE_EXCLUDED;
every selected path present in transparent form, type/range
identical to the values below, `must=[]` / `when=[]` on every
leaf by the v166 class filter, all 75 present in the v228
records, none among the 24 v229 RS leaves, and the 75 are
exactly all the eligible classes remaining in table order
after the v167 selection under the selection rule above —
machine-checked in derive_v344b.py + probe_one.py). Prompt nouns spell
schema-inherent digits as in the schema (see the selection
rule above). All paths are under
`/native/interface/Loopback/ospfv3`.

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
remain after this pass; all 4 enumeration classes of the v228
GO set keep their v228 IV/SR/TE depth. The four ospfv3 NO-GO
classes of the v226 probe (carried by the v228 generator's
NO_GO set) stay excluded at plan time.

Predicate vocabulary (v271 style): cap, floor, multiple,
exactly. Every tested value lies inside the leaf's base schema
range — the profile is always the stricter constraint.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P1468/P1469 v341
holdout — verified by a corpus-wide profile-id scan in
derive_v344b.py, highest in use on disk at staging time = P1469;
no v342/v343 files exist on disk yet, so this lane allocates
from P1496 and the coordinator commits in version order).
v344 train = **P1496–P1514**; v344 holdout = **P1515/P1516**
(reserved — never in any train/dev record; the generator
asserts this).
Train profiles (18 × 4 rules × 15 + 1 × 3 rules × 15 = 1,125 total). Leaf
letters in §1 order (A = the first §1 leaf, in order through
BW = the 75th). Rule design carried from v340 (its 75 rules,
for leaves A–BW, themselves carried from v335/v336/v337)
unchanged — predicates, thresholds and question values are
those designs applied to the Loopback leaves (the ranges are
identical; only the interface list type in the paths, the
profile ids and the profile titles' interface context change,
so no prompt can collide with a v340 record — gated by the
dedupe check against every earlier file).

- **P1496 ospfv3 cost-config full pass standard**: (1) A cap 32768; (2) B floor 10; (3) C multiple of 5; (4) D exactly 50.
- **P1497 ospfv3 cost-config cost full pass standard**: (1) E cap 75; (2) F floor 1000; (3) G multiple of 5; (4) H exactly 10000.
- **P1498 ospfv3 cost weight full pass standard**: (1) I cap 80; (2) J floor 20; (3) K multiple of 10; (4) L exactly 40.
- **P1499 ospfv3 manet multi-area full pass standard**: (1) M cap 60000; (2) N floor 500; (3) O multiple of 1000; (4) P exactly 32768.
- **P1500 ospfv3 process cost-config full pass standard**: (1) Q cap 90; (2) R floor 10; (3) S multiple of 5; (4) T exactly 70.
- **P1501 ospfv3 process cost full pass standard**: (1) U cap 60; (2) V floor 2000; (3) W multiple of 5; (4) X exactly 5000.
- **P1502 ospfv3 process cost weight full pass standard**: (1) Y cap 80; (2) Z floor 20; (3) AA multiple of 10; (4) AB exactly 5000.
- **P1503 ospfv3 process hello ipv4 cost-config full pass standard**: (1) AC cap 30; (2) AD floor 1000; (3) AE multiple of 5; (4) AF exactly 10000.
- **P1504 ospfv3 process ipv4 cost-config weight full pass standard**: (1) AG cap 75; (2) AH floor 10; (3) AI multiple of 5; (4) AJ exactly 50.
- **P1505 ospfv3 process ipv4 cost-config cost full pass standard**: (1) AK cap 50000; (2) AL floor 2000; (3) AM multiple of 5; (4) AN exactly 5000.
- **P1506 ospfv3 process ipv4 cost weight full pass standard**: (1) AO cap 80; (2) AP floor 20; (3) AQ multiple of 10; (4) AR exactly 40.
- **P1507 ospfv3 process ipv4 interval multi-area full pass standard**: (1) AS cap 120; (2) AT floor 1000; (3) AU multiple of 1000; (4) AV exactly 12345.
- **P1508 ospfv3 process ipv4 interval ipv6 cost-config full pass standard**: (1) AW cap 120; (2) AX floor 10; (3) AY multiple of 5; (4) AZ exactly 10000.
- **P1509 ospfv3 process ipv6 cost-config weight full pass standard**: (1) BA cap 75; (2) BB floor 10; (3) BC multiple of 5; (4) BD exactly 50.
- **P1510 ospfv3 process ipv6 cost-config cost full pass standard**: (1) BE cap 50000; (2) BF floor 2000; (3) BG multiple of 5; (4) BH exactly 5000.
- **P1511 ospfv3 process ipv6 cost weight full pass standard**: (1) BI cap 80; (2) BJ floor 20; (3) BK multiple of 10; (4) BL exactly 40.
- **P1512 ospfv3 process ipv6 cost interval full pass standard**: (1) BM cap 30000; (2) BN floor 60; (3) BO multiple of 1000; (4) BP exactly 12345.
- **P1513 ospfv3 process ipv6 multi-area priority full pass standard**: (1) BQ cap 50000; (2) BR floor 10; (3) BS multiple of 100; (4) BT exactly 20000.
- **P1514 ospfv3 process interval full pass final standard**: (1) BU cap 60000; (2) BV floor 1000; (3) BW multiple of 1000.

Holdout profiles (2 × 4 rules × 15 = 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold from its train rule — the v23 precedent;
rule design carried from the v340 holdout):

- **P1515 ospfv3 holdout full pass standard**: (1) A floor 1000; (2) F cap 50000; (3) J cap 90; (4) O exactly 12345.
- **P1516 ospfv3 holdout full pass relation standard**: (1) C cap 60; (2) M multiple of 1000; (3) Q floor 20; (4) U floor 30.

Leaf accounting: train rules touch 75 leaf-slots over 75
distinct range leaves (every leaf exactly 1 slot). Holdout
rules touch 8 further leaf-slots over 8 of the train leaves,
each with a different predicate and threshold from its train
rule. No eligible range leaves remain; the 4 enumeration
classes are disclosed above as not RS targets.

## 3. Batch order

0. This plan (written before generating; staged, not committed
   by this lane).
1. **Holdout-v344** — RS from P1515/P1516 only, split
   `held_out_v344`, zero prompt overlap against every v1–v341
   file, gated in-generator.
2. **RS ospfv3-under-Loopback** — profiles P1496–P1514
   (part `rs_loopbackospf`).
3. **Finalize** — additions assembly, manifest_v344_addendum
   with strict coverage before/after, BUILD_V344_LOG
   completion, git freeze check on v1–v341 files (read-only:
   no corpus file is written by this lane).

Split quota: the v318 precedent sets the RS split quota to the
rule count (75 rules → quota 75), so the realized split is
expected to be train 1,050 / dev 75 regardless of hash order
(scenario groups are 5-question blocks; the first groups in
hash order fill the dev quota).

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V344_LOG entry. Staging mode:
no commits, no push, no coverage Pages / dashboard refresh by
this lane. Hugging Face publishing still waits.

Generator: `gen_corpus_v344.py` (in hidden_files/v344probe/;
adapted from gen_corpus_v340.py; disclosed adaptations: version
v340 → v344 throughout, profile ids P1444-P1462/P1463/P1464 →
P1496-P1514 train / P1515/P1516 holdout, interface list type
AppGigabitEthernet → Loopback in all 75 source paths, supply
v228 (first pass v229) replacing the AppGigabitEthernet
counterpart supply v166/v167, part name rs_ageospf →
rs_loopbackospf, split quota unchanged at 75, finalize base-file
set extended through v341, coverage dir v340cov → v344probe/cov
and the carried coverage output names before340/after340 →
before344/after344, tranche 337 → 341, RS precedent lists
extended through v341, the finalize blocker text updated for
the ospfv3-under-Loopback second/final full-supply RS pass: the
B1 tail now cites the 33 NO-GO Loopback classes of the v226
probe and the ospfv3 multi-area-id-cost rejection list extended
with v228; STAGING adaptations: the generator lives in
v344probe/, its parts go to v344probe/parts_v344/, and holdout /
train / dev additions / manifest are written ONLY to the
staging dir — it never writes into yang-learn/corpus/).
The adapted generator is diffed against gen_corpus_v340.py
(normalizing the renamed tokens) before any generation; the
only differences are the intended version/profile/supply/shape
and staging-path changes above.
Verifiers: `verify_v344_common.py`, `verify_v344_holdout.py`,
`verify_v344_rs.py` (in hidden_files/v344probe/; adapted from
the v340 verifiers, same token changes, with the RS verifier's
profile set
{P1496, P1497, P1498, P1499, P1500, P1501, P1502, P1503, P1504, P1505, P1506, P1507, P1508, P1509, P1510, P1511, P1512, P1513, P1514} and the holdout verifier's
{P1515, P1516}; their overlap checks cover every on-disk corpus
file plus the staged v344 files).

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

