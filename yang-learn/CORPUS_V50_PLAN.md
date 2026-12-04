# Corpus v50 plan — DEPTH tranche 48 (RS, policy new-ground profiles)

Status: written 2026-12-03 BEFORE any v50 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v49 supplied IV/SR/TE depth over
the policy new ground (the candidates v26/v47 did not use) and
explicitly deferred RS to this tranche (the v47→v48 pattern). This
tranche supplies that RS: hand-authored deployment profiles embedded
in the prompt, each rule a simple declarative predicate over one (or
two) policy new-ground leaves, 15 questions per rule, verdicts
computed by the predicate in the generator and re-evaluated
independently by fresh checker code that parses the rule text and
the tested value(s) back out of the prompt. RS records carry
`validation: {tool: none}` — no yangson arbitration applies to
profile rules (v23–v49 precedent); the base schema facts (ranges)
come from pyang only, via `gen_corpus_v4.wide_facts`, and every
rule's source path is a real constrained fact in that supply
(re-verified 2026-12-03, §1 — all 25 range paths present, ranges
identical to the v49 §1 yangson-probed values, must/when-free on
every leaf). Design guard from v23: no profile reuses the same leaf
in two of its rules; every profile targets at least four DISTINCT
leaves (a pair rule targets two distinct leaves and counts both).
No Codex gate. Corpus v1–v49 files are FROZEN. All v50 work lands
as new files: `gen_corpus_v50.py`, `corpus/parts_v50/`,
`corpus/train_v50_additions.jsonl`, `corpus/dev_v50_additions.jsonl`,
`corpus/holdout_v50.jsonl`, `corpus/BUILD_V50_LOG.md`,
`corpus/manifest_v50_addendum.json`, `verify_v50_rs.py`,
`verify_v50_holdout.py`, `verify_v50_common.py`.

Baseline (verified 2026-12-03 by line count): corpus total
**86,782 train**, dev (incl. base) 3,900, holdouts total 5,421.
Coverage after v49 (strict, v3_coverage.py): **74,994 raw /
39,658 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 74,994 = 97.3% of the goal). This is a DEPTH tranche over
leaves already evidenced in v49, so coverage is expected to stay
flat — the gain is RS depth, reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-03)

All 25 classes below were re-checked in the wide pyang supply
(`gen_corpus_v4.wide_facts`, repo `.venv`): every path present,
type/range identical to the v49 §1 yangson-probed values,
`must=[]` / `when=[]` on every leaf.

- `/native/policy/class-map/no-match/authorizing-method-priority/equal` uint8 1..254
- `/native/policy/class-map/no-match/authorizing-method-priority/greater-than` uint8 1..254
- `/native/policy/class-map/no-match/authorizing-method-priority/less-than` uint8 1..254
- `/native/policy/class-map/no-match/current-method-priority/eq` uint8 1..254
- `/native/policy/class-map/no-match/current-method-priority/gt` uint8 1..254
- `/native/policy/class-map/no-match/current-method-priority/lt` uint8 1..254
- `/native/policy/class-map/match/not/current-method-priority/equal` uint8 1..254
- `/native/policy/class-map/match/not/current-method-priority/greater-than` uint8 1..254
- `/native/policy/class-map/match/not/current-method-priority/less-than` uint8 1..254
- `/native/policy/class-map/match/not/cos` uint8 0..7
- `/native/policy/class-map/match/not/discard-class` uint8 0..7
- `/native/policy/class-map/match/not/fr-dlci` uint16 16..1007
- `/native/policy/class-map/match/not/ip/rtp/port1` uint16 2000..65535
- `/native/policy/class-map/match/not/ip/rtp/port2` uint16 0..16383
- `/native/policy/class-map/match/not/mpls/experimental/topmost` uint8 0..7
- `/native/policy/class-map/match/not/packet-tag/packet-tag/pak-type` uint8 1..8
- `/native/policy/class-map/match/not/packet-tag/packet-tag/pak-value` uint32 0..65535
- `/native/policy/class-map/match/not/packet-tag/packet-tag/pak-mask` uint32 0..65535
- `/native/policy/class-map/match/not/packet/length/max` uint16 1..2000
- `/native/policy/class-map/match/not/packet/length/min` uint16 1..2000
- `/native/policy/class-map/match/not/qos-group` uint16 0..99
- `/native/policy/class-map/match/not/service/efp` uint16 1..4000
- `/native/policy/class-map/match/not/traffic-class` uint8 1..7
- `/native/policy/class-map/match/not/access-group/input/input-choice/index/index` uint32 1..2799 (transparent form `/native/policy/class-map/match/not/access-group/input/index`)
- `/native/policy/class-map/match/not/access-group/output/input-choice/index/index` uint32 1..2799 (transparent form `/native/policy/class-map/match/not/access-group/output/index`)

All 25 classes are used as rule targets across the 8 profiles
below (24 train rules + 8 holdout rules = 32 rule slots; the one
pair rule each in P140/P142 targets two distinct leaves). The
v49 §1 enumeration / pattern / length / union classes are NOT RS
targets (numeric predicates only, the v38–v48 convention —
excluded at plan time, never generated). The packet-tag and
access-group classes are list-keyed / choice-formed in the schema;
RS rules predicate over the leaf value only, as in every prior RS
tranche with such classes (v46/v48 precedent).

Predicate vocabulary (v38–v48 style): cap, floor, multiple,
exactly, and one pair comparison per profile at most ("X must be
below Y", both values in the question; pair nouns carry no
standalone digits). Every tested value lies inside the leaf's
base schema range — the profile is always the stricter
constraint. Holdout thresholds and question values are disjoint
from the train profiles' by construction (per leaf, §2; the
small-range leaves — cos, discard-class, mpls topmost,
traffic-class, pak-type — are train-only, because disjoint
holdout values are impossible inside their ranges).

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P133/P134 v48
holdout; v49 authored no RS profiles). v50 train = **P135–P140**;
v50 holdout = **P141/P142** (reserved — never in any train/dev
record; the generator asserts this). Train profiles (4 rules ×
15 = 60 each, 360 total):

- **P135 policy new priority standard**: (1) no-match
  authorizing-method-priority equal cap 200; (2) no-match
  authorizing-method-priority greater-than floor 20; (3) no-match
  authorizing-method-priority less-than cap 180; (4) no-match
  current-method-priority eq floor 30.
- **P136 policy new current standard**: (1) no-match
  current-method-priority gt cap 220; (2) no-match
  current-method-priority lt floor 25; (3) match-not
  current-method-priority equal floor 25; (4) match-not
  current-method-priority greater-than cap 190.
- **P137 policy new class standard**: (1) match-not
  current-method-priority less-than floor 40; (2) match-not cos
  cap 5; (3) match-not discard-class floor 2; (4) match-not
  fr-dlci cap 900.
- **P138 policy new packet standard**: (1) match-not ip rtp
  port1 floor 4000; (2) match-not ip rtp port2 cap 12000;
  (3) match-not packet length max floor 100; (4) match-not
  packet length min cap 1500.
- **P139 policy new tag standard**: (1) match-not packet-tag
  pak-type multiple of 2; (2) match-not packet-tag pak-value
  cap 50000; (3) match-not packet-tag pak-mask floor 10;
  (4) match-not mpls experimental topmost cap 5.
- **P140 policy new relation standard**: (1) pair — match-not
  packet length min below match-not packet length max;
  (2) match-not qos-group floor 20; (3) match-not service efp
  cap 3000; (4) match-not traffic-class multiple of 2.

Holdout profiles (60 each, 120 total; generated FIRST):

- **P141 policy new reserved standard**: (1) match-not
  access-group input index cap 2000; (2) match-not access-group
  output index floor 60; (3) match-not packet length max cap
  1800; (4) match-not packet-tag pak-value cap 60000.
- **P142 policy new holdout relation standard**: (1) pair —
  match-not packet length min below match-not packet length
  max (holdout pair values only); (2) no-match
  authorizing-method-priority greater-than floor 50;
  (3) match-not service efp floor 70; (4) match-not
  current-method-priority equal cap 240.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v50** — RS P141/P142 only, split `held_out_v50`,
   zero prompt overlap against every v1–v49 file, gated
   in-generator.
2. **RS policy new ground** — P135–P140, prompt-deduped against
   ALL prior files + holdout-v50, splits by the v4 group-ordered
   quota (quota 24: 360 records → train 335 / dev 25 expected).
3. **Finalize** — additions assembly, manifest_v50_addendum with
   strict coverage before/after, BUILD_V50_LOG completion, git
   freeze check on v1–v49 files.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V50_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. Library unmodified. The v49 isg-class NO-GO is the
  same class of blocker (Cisco-IOS-XE-isg absent).
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v50

With v50 the policy new ground has full IV/SR/TE/RS depth on the
v49 probe map. Remaining frontiers: the 144 probed-GO application
headroom classes from v49 §1, SR/TE over the remaining 27 eligible
plain v49 classes, cross-family compositions, or new arbitrable
ground. Training stays held until Avinash says run it; the
future run's base model is NOT Qwen (US model, "Thinking Systems
Inkling 2 Mini", name as he stated it).
