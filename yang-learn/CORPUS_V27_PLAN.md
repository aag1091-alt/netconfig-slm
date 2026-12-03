# Corpus v27 plan — DEPTH tranche 25 (RS, policy profiles)

Status: written 2026-12-02 BEFORE any v27 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method — IS-IS RS (v23), LISP IV/SR/TE (v24), LISP RS (v25), policy
IV/SR/TE (v26), then policy RS here, then crypto, SNMP, AAA. No Codex
gate (the board does not block generation). Corpus v1–v26 files are
FROZEN: no earlier corpus file, part, manifest, holdout or combined
train file is modified. All v27 work lands as new files:
`gen_corpus_v27.py`, `corpus/parts_v27/`,
`corpus/train_v27_additions.jsonl`,
`corpus/dev_v27_additions.jsonl`, `corpus/holdout_v27.jsonl`,
`corpus/BUILD_V27_LOG.md`, `corpus/manifest_v27_addendum.json`,
`verify_v27_rs.py`, `verify_v27_holdout.py`,
`verify_v27_common.py`.

Why RS, why policy: PM train breadth is EXHAUSTED (v21 finalize:
0 train-eligible facts outside the reserved slices). v26 added
IV + SR/TE depth for `/native/policy` (Cisco-IOS-XE-policy
class-map/policy-map) and explicitly deferred RS: "RS profiles
need new declarative predicate design over policy instances"
(v26 plan §3, BUILD_V26_LOG drops summary). This tranche supplies
that design, following the v23/v25 RS method exactly:
hand-authored deployment profiles embedded in the prompt, each
rule a simple declarative predicate over one (or two) policy
leaves, 15 questions per rule, verdicts computed by the predicate
in the generator and re-evaluated independently by fresh checker
code that parses the rule text and the tested value(s) back out
of the prompt. RS records carry `validation: {tool: none}` — no
yangson arbitration applies to profile rules (v3–v5, v23, v25
precedent); the base schema facts (ranges, enumerations) come
from pyang only, via `gen_corpus_v4.wide_facts`, and every rule's
source path is a real constrained fact in that supply (probed
2026-12-02, §1). Design guard from the v23 build, applied in v25
and here: no profile reuses the same leaf in two of its rules
(the v23 P32 rules (1)/(4) collision — same noun, same value,
same scenario number, opposite verdicts — cost one dedupe drop);
every v27 profile targets four DISTINCT leaves (a pair rule
targets two distinct leaves and counts both).

Baseline (re-verified 2026-12-02 by line count): corpus total
**78,595 train** (v1 1,047 + v2 371 + v3 2,782 + v4 5,213 + v5
22,419 + v6 19,732 + v7 3,562 + v8 3,508 + v9 3,283 + v10 2,833 +
v11 2,317 + v12 1,626 + v13 1,280 + v14 1,244 + v15 1,244 + v16
1,231 + v17 1,217 + v18 1,203 + v19 968 + v20 217 + v21 20 + v22
120 + v23 334 + v24 192 + v25 335 + v26 297), dev (incl. base)
3,328, holdouts total 2,748. Coverage after v26 (strict,
v3_coverage.py): **74,943 raw / 39,607 normalized** of 154,052 /
68,248 eligible (goal 77,026 raw = 50%; 74,943 = 97.3% of the
goal). This is a DEPTH tranche over leaves already
PM/IV/SR/TE-evidenced in v5/v6/v26, so raw/normalized coverage
is expected to stay flat — the gain is RS depth on a previously
RS-uncovered family, reported as such.

## 1. Source paths (pyang facts, probed 2026-12-02)

All nineteen rule-target leaves are constrained facts in the
wide pyang supply (module Cisco-IOS-XE-policy, revision
2026-08-01, for every one; ranges/enumerations are the v26 §1
yangson-probed values — the action-list leaves use their full
schema paths, exactly as in v26's `P_*_F` constants, while
instance data uses the transparent path):

- `/native/policy/class-map/match/cos` — uint8 0..7
- `/native/policy/class-map/match/qos-group` — uint16 0..99
- `/native/policy/class-map/match/traffic-class` — uint8 1..7
- `/native/policy/class-map/match/discard-class` — uint8 0..7
- `/native/policy/class-map/match/fr-dlci` — uint16 16..1007
- `/native/policy/class-map/match/access-group/index` — uint32
  1..2799
- `/native/policy/class-map/match/sgt-name` — uint16 2..65519
- `/native/policy/class-map/match/service/efp` — uint16 1..4000
- `/native/policy/class-map/match/authorizing-method-priority/equal`
  — uint8 1..254
- `/native/policy/class-map/match/vlan/value` — union {uint16
  1..4094, string} (NOT used: union leaves make poor single-value
  predicates; excluded at plan time)
- `/native/policy/class-map/prematch` — enumeration {match-all,
  match-any, match-none}
- `/native/policy/class-map/type` — enumeration {access-control,
  appnav, control, inspect, multicast-flows, stack, traffic,
  site-manager, ngsw-qos}
- `/native/policy/policy-map/type` — enumeration
  {access-control, appnav, inspect, control, epbr,
  packet-service, performance-monitor, service, service-chain,
  umbrella, queueing, ngsw-qos}
- `/native/policy/policy-map/class/action-list/action-param/bandwidth-case/bandwidth/bits`
  — uint32 100..40000000 (deviation-narrowed, v26-probed)
- `/native/policy/policy-map/class/action-list/action-param/bandwidth-case/bandwidth/percent`
  — uint8 1..100
- `/native/policy/policy-map/class/action-list/action-param/priority-case/priority/priority-type/percent/percent`
  — uint16 1..100
- `/native/policy/policy-map/class/action-list/action-param/priority-case/priority/burst`
  — uint32 32..2000000
- `/native/policy/policy-map/class/action-list/action-param/fair-queue-case/fair-queue/queue-limit`
  — uint16 1..32768
- `/native/policy/policy-map/class/action-list/action-param/trust-case/trust`
  — enumeration {cos, dscp, ip-precedence}
- `/native/policy/policy-map/event/class-number/number` — uint8
  1..254

Excluded at plan time (never relabeled): the bare queue-limit
action and the container form of match/service stay NO-GO per
v26 §1; `match/vlan/value` is excluded as above; the
priority/level leaf (uint8 1..2) is too narrow for a
boundary-hugging 15-question rule and is not used.

Predicate vocabulary (each independently re-evaluable from the
prompt text alone, v23/v25 verifier style): cap ("must not
exceed N"), floor ("must be at least N"), multiple ("must be a
multiple of N"), exactly ("must be exactly N"), enumeration
equality ("must be X"), enumeration exclusion ("must not be
X"), and one pair comparison per profile at most ("X must be
below Y", both values in the question). Every tested value lies
inside the leaf's base schema range/enumeration — the profile
is always the stricter constraint.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence: P1–P6 bench/v1,
P7–P12 v3 train, P13/P14 v3 holdout, P15–P20 v4 train, P21/P22
v4 holdout, P23–P28 v5 train, P29/P30 v5 holdout, P31–P36 v23
train, P37/P38 v23 holdout, P39–P44 v25 train, P45/P46 v25
holdout. v27 train = **P47–P52**; v27 holdout = **P53/P54**
(reserved — never in any train/dev record; the generator asserts
no train/dev prompt contains "profile P53" or "profile P54").
Holdout profiles, names and value pools are disjoint from train
by construction: the holdout profiles use rule thresholds and
question values that never appear in a train profile's rules,
and the zero-prompt-overlap gate (batch order §3) enforces it
mechanically. The v26 IV/SR/TE reservations (CM-HOLDOUT /
PM-HOLDOUT names, holdout value pools) are untouched — RS
records embed no instance states, so no class-map/policy-map
names appear in them at all.

Train profiles (4 rules × 15 questions = 60 records each, 360
total; four distinct leaves per profile):

- **P47 policy core design standard**: (1) class-map match cos
  cap 5; (2) class-map match qos-group floor 10; (3) policy-map
  bandwidth bits cap 10000000; (4) class-map prematch must be
  match-all.
- **P48 policy queueing discipline**: (1) policy-map bandwidth
  percent floor 25; (2) policy-map fair-queue queue-limit
  multiple of 100; (3) class-map match traffic-class cap 5;
  (4) class-map match fr-dlci floor 100.
- **P49 policy threshold policy**: (1) class-map match
  discard-class floor 2; (2) class-map match access-group index
  cap 2000; (3) policy-map priority burst multiple of 1000;
  (4) class-map type must be traffic.
- **P50 policy conservative edge**: (1) class-map match cos
  floor 2; (2) class-map match sgt-name cap 10000; (3)
  policy-map event class-number number cap 200; (4) class-map
  match service efp floor 100.
- **P51 policy relation standard**: (1) pair — policy-map
  bandwidth percent below policy-map priority percent;
  (2) class-map match qos-group cap 50; (3) policy-map trust
  must not be cos; (4) policy-map bandwidth bits exactly 8000.
- **P52 policy strict core**: (1) class-map match
  authorizing-method-priority equal cap 200; (2) class-map
  match fr-dlci multiple of 10; (3) policy-map priority percent
  floor 10; (4) policy-map type must be queueing.

Holdout profiles (60 records each, 120 total; generated FIRST):

- **P53 policy reserved standard**: (1) policy-map bandwidth
  bits floor 1000000; (2) class-map match cos cap 3;
  (3) policy-map type must be inspect; (4) policy-map
  fair-queue queue-limit multiple of 1000.
- **P54 policy holdout relation standard**: (1) class-map match
  qos-group exactly 42; (2) pair — class-map match
  traffic-class below class-map match discard-class;
  (3) class-map match sgt-name multiple of 100; (4) policy-map
  bandwidth percent cap 75.

Question values are fixed per rule in `gen_corpus_v27.py`
(boundary-hugging mixes in the v23/v25 style: values on both
sides of every threshold, the threshold itself repeated,
scenario numbers in the question text so repeated values still
yield distinct prompts). Profile rule texts are authored, never
templated from schema text (SCALE_DESIGN discipline).

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v27** — RS P53/P54 only, split `held_out_v27`,
   zero prompt overlap against every v1–v26 train/dev file,
   part and holdout, gated in-generator (any overlap aborts).
2. **RS policy** — P47–P52, prompt-deduped against ALL prior
   files + holdout-v27, splits by the v4 group-ordered quota
   (quota 24, v23/v25 RS precedent: 360 records → ~335 train /
   ~25 dev).
3. **Finalize** — additions assembly, manifest_v27_addendum
   with strict coverage before/after (same file-set convention
   as v26 finalize — v26 set + v27 train/dev additions),
   BUILD_V27_LOG completion, git freeze check on v1–v26 files.

Every batch: generate → prompt dedupe against ALL prior
splits/parts/holdouts → independent verification (fresh checker
per batch: `verify_v27_rs.py` re-evaluates every train/dev
verdict from prompt text; `verify_v27_holdout.py` does the same
for P53/P54 plus zero-overlap and reservation checks) →
BUILD_V27_LOG.md entry → commit, direct to main. No
"Co-Authored-By: Muse" trailer on any commit. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche (it failed an execution-risk check in the v23
run — its v23–v27 log rows stay pending). Hugging Face
publishing still waits for milestones.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: Cisco-IOS-XE-bgp / Cisco-IOS-XE-rip absent
  from the scoped yangson library → no BGP/RIP instance
  arbitration; BGP/RIP stay PM-only. Library unmodified.
- **VRF_DEF_MUST**: unchanged, out of scope.
- **NO_RENDERER**: no deterministic CLI renderer for the new
  families → PV skipped for them, unchanged.
- Reserved holdout pools (reserved-list interface facts,
  reserved-hash facts) stay holdout-only — never reused for
  train (hard rule, not surfaced as a decision).

## 5. After v27

Remaining depth frontiers: IV/SR/TE/RS depth probes for crypto,
then SNMP, AAA (order per Avinash's 2026-12-02 clarification,
Muse/Codex judgment), each plan-first with new yangson probes
per family. Training stays held until Avinash says run it; the
future run's base model is NOT Qwen (US model, "Thinking Systems
Inkling 2 Mini", name as he stated it).
