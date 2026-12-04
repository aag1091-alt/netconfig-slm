# Corpus v48 plan — DEPTH tranche 46 (RS, policy rest-of-tree profiles)

Status: written 2026-12-03 BEFORE any v48 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v47 supplied IV/SR/TE depth over
the policy rest-of-tree (the ground v26/v27 did not use) and
explicitly deferred RS to this tranche (the v45→v46 pattern). This
tranche supplies that RS: hand-authored deployment profiles embedded
in the prompt, each rule a simple declarative predicate over one (or
two) policy rest-of-tree leaves, 15 questions per rule, verdicts
computed by the predicate in the generator and re-evaluated
independently by fresh checker code that parses the rule text and
the tested value(s) back out of the prompt. RS records carry
`validation: {tool: none}` — no yangson arbitration applies to
profile rules (v23/v25/v27/v29/v31/v33/v36/v38/v40/v42/v44/v46
precedent); the base schema facts (ranges) come from pyang only, via
`gen_corpus_v4.wide_facts`, and every rule's source path is a real
constrained fact in that supply (re-verified 2026-12-03, §1 — all
22 range paths present, ranges identical to the v47 §1
yangson-probed values, every class must/when-free). Design guard
from v23: no profile reuses the same leaf in two of its rules; every
profile targets at least four DISTINCT leaves (a pair rule targets
two distinct leaves and counts both). No Codex gate. Corpus v1–v47
files are FROZEN. All v48 work lands as new files:
`gen_corpus_v48.py`, `corpus/parts_v48/`,
`corpus/train_v48_additions.jsonl`, `corpus/dev_v48_additions.jsonl`,
`corpus/holdout_v48.jsonl`, `corpus/BUILD_V48_LOG.md`,
`corpus/manifest_v48_addendum.json`, `verify_v48_rs.py`,
`verify_v48_holdout.py`, `verify_v48_common.py`.

Baseline (verified 2026-12-03 by line count): corpus total
**86,009 train**, dev (incl. base) 3,849, holdouts total 5,165.
Coverage after v47 (strict, v3_coverage.py): **74,982 raw /
39,646 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 74,982 = 97.3% of the goal). This is a DEPTH tranche over
leaves already evidenced in v47, so coverage is expected to stay
flat — the gain is RS depth, reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-03)

All 22 classes below were re-checked in the wide pyang supply
(`gen_corpus_v4.wide_facts`, repo `.venv`): every path present,
type/range identical to the v47 §1 yangson-probed values,
`must=[]` / `when=[]` on every leaf.

- `/native/policy/class-map/match/authorizing-method-priority/greater-than` uint8 1..254
- `/native/policy/class-map/match/authorizing-method-priority/less-than` uint8 1..254
- `/native/policy/class-map/match/current-method-priority/equal` uint8 1..254
- `/native/policy/class-map/match/current-method-priority/greater-than` uint8 1..254
- `/native/policy/class-map/match/current-method-priority/less-than` uint8 1..254
- `/native/policy/class-map/match/access-group/input/index` uint32 1..2799
- `/native/policy/class-map/match/access-group/output/index` uint32 1..2799
- `/native/policy/class-map/match/ip/rtp/port1` uint16 2000..65535
- `/native/policy/class-map/match/ip/rtp/port2` uint16 0..16383
- `/native/policy/class-map/match/packet/length/max` uint16 1..2000
- `/native/policy/class-map/match/packet/length/min` uint16 1..2000
- `/native/policy/class-map/match/packet-tag/packet-tag/pak-type` uint8 1..8
- `/native/policy/class-map/match/packet-tag/packet-tag/pak-value` uint32 0..65535
- `/native/policy/class-map/match/packet-tag/packet-tag/pak-mask` uint32 0..65535
- `/native/policy/class-map/no-match/sgt-name` uint16 2..65519
- `/native/policy/policy-map/event/class-number/action-number/number` uint8 1..254
- `/native/policy/policy-map/event/class-number/action-number/authenticate/using/retries` uint8 1..5
- `/native/policy/policy-map/event/class-number/action-number/authenticate/using/retry-time` uint16 0..65535
- `/native/policy/policy-map/event/class-number/action-number/authenticate/using/priority` uint8 1..254
- `/native/policy/policy-map/event/class-number/action-number/authentication-restart` uint16 1..65535
- `/native/policy/policy-map/event/class-number/action-number/set-timer/value` uint16 0..65535
- `/native/policy/class-map/match/mpls/experimental/topmost` uint8 0..7

All 22 classes are used as rule targets across the 8 profiles
below (24 train rules + 8 holdout rules = 32 rule slots; the two
pair rules each target two distinct leaves). The v47 §1
enumeration / pattern / length / union classes are NOT RS targets
(numeric predicates only, the v38/v40/v42/v44/v46 convention —
excluded at plan time, never generated). The packet-tag classes
are list-keyed in the schema; RS rules predicate over the leaf
value only, as in every prior RS tranche with list-bearing
classes (v46 precedent).

Predicate vocabulary (v38/v40/v42/v44/v46 style): cap, floor,
multiple, exactly, and one pair comparison per profile at most
("X must be below Y", both values in the question; pair nouns
carry no standalone digits). Every tested value lies inside the
leaf's base schema range — the profile is always the stricter
constraint. Holdout thresholds and question values are disjoint
from the train profiles' by construction (per leaf, §2; the two
small-range leaves — retries 1..5 and mpls topmost 0..7 — are
train-only, because disjoint holdout values are impossible inside
their ranges).

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P125/P126 v46
holdout). v48 train = **P127–P132**; v48 holdout = **P133/P134**
(reserved — never in any train/dev record; the generator asserts
this). Train profiles (4 rules × 15 = 60 each, 360 total):

- **P127 policy rest priority standard**: (1) authorizing-method-priority
  greater-than cap 200; (2) authorizing-method-priority less-than
  floor 20; (3) current-method-priority equal cap 180;
  (4) current-method-priority greater-than floor 30.
- **P128 policy rest access standard**: (1) current-method-priority
  less-than cap 220; (2) access-group input index floor 100;
  (3) access-group output index cap 2500; (4) ip rtp port1
  floor 4000.
- **P129 policy rest packet standard**: (1) ip rtp port2 cap 12000;
  (2) packet length max floor 100; (3) packet length min cap 1500;
  (4) packet-tag pak-type multiple of 2.
- **P130 policy rest tag standard**: (1) packet-tag pak-value
  cap 50000; (2) packet-tag pak-mask floor 10; (3) no-match
  sgt-name floor 1000; (4) policy-map event action-number number
  cap 200.
- **P131 policy rest auth standard**: (1) authenticate retries
  cap 4; (2) authenticate retry-time floor 1000; (3) authenticate
  priority cap 200; (4) authentication-restart multiple of 100.
- **P132 policy rest relation standard**: (1) pair — packet length
  min below packet length max; (2) set-timer value floor 500;
  (3) mpls experimental topmost cap 5; (4) access-group output
  index multiple of 100.

Holdout profiles (60 each, 120 total; generated FIRST):

- **P133 policy rest reserved standard**: (1) authorizing-method-priority
  greater-than floor 50; (2) access-group input index cap 2000;
  (3) packet length max cap 1800; (4) no-match sgt-name cap 60000.
- **P134 policy rest holdout relation standard**: (1) pair —
  authenticate retry-time below set-timer value;
  (2) authorizing-method-priority less-than floor 45;
  (3) policy-map event action-number number floor 50;
  (4) current-method-priority equal cap 240.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v48** — RS P133/P134 only, split `held_out_v48`,
   zero prompt overlap against every v1–v47 file, gated
   in-generator.
2. **RS policy rest-of-tree** — P127–P132, prompt-deduped against
   ALL prior files + holdout-v48, splits by the v4 group-ordered
   quota (quota 24: 360 records → train 335 / dev 25 expected).
3. **Finalize** — additions assembly, manifest_v48_addendum with
   strict coverage before/after, BUILD_V48_LOG completion, git
   freeze check on v1–v47 files.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V48_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v48

With v48 the policy rest-of-tree has full IV/SR/TE/RS depth on
the v47 probe map, and every family in the standing order has a
complete second pass. Remaining frontiers: cross-family
compositions or new arbitrable ground (e.g. the ~272 unprobed
policy candidates noted in v47 §1, or rest-of-tree probes in
other trees). Training stays held until Avinash says run it;
the future run's base model is NOT Qwen (US model, "Thinking
Systems Inkling 2 Mini", name as he stated it).
