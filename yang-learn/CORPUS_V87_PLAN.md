# Corpus v87 plan — DEPTH tranche 85 (RS, archive + exception + memory + process + scheduler + service profiles)

Status: written 2026-12-05 BEFORE any v87 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v86 supplied IV/SR/TE depth over
the 36 yangson-arbitrable archive/exception/memory/process/
scheduler/service classes and explicitly deferred RS to this
tranche (the v84→v85 pattern). This tranche supplies that RS:
hand-authored deployment profiles embedded in the prompt, each rule
a simple declarative predicate over one (or two) v86-ground range
leaves, 15 questions per rule, verdicts computed by the predicate in
the generator and re-evaluated independently by fresh checker code
that parses the rule text and the tested value(s) back out of the
prompt. RS records carry `validation: {tool: none}` — no yangson
arbitration applies to profile rules (v23/v25/v27/v29/v31/v33/v36/
v38/v40/v42/v44/v46/v48/v50/v54/v56/v58/v60/v62/v64/v66/v68/v70/
v73/v75/v77/v79/v81/v83/v85 precedent); the base schema facts
(ranges) come from pyang only, via `gen_corpus_v4.wide_facts`, and
every rule's source path is a real constrained fact in that supply
(re-verified 2026-12-05, §1 — all chosen paths present, ranges
identical to the v86 §1 yangson-probed values, every class
must/when-free). Supply note: the v86 GO set carries **35 range
classes** (the other GO class is an enumeration, which is NOT an RS
target — numeric predicates only, the v38/v40/v75/v81/v85
convention), so the standard 6-profile × 4-rule train shape is
filled with **24 leaf-disjoint train rules** (25 leaf-slots, the one
pair rule counting two) — every profile targets at least four
DISTINCT leaves and no leaf is reused anywhere in train (stronger
than the v23 guard). Holdout profiles re-predicate train leaves
with different predicates, thresholds and question values (the v23
precedent), so holdout prompts are disjoint from train prompts by
construction as well as by the zero-overlap gate. No Codex gate.
Corpus v1–v86 files are FROZEN. All v87 work lands as new files:
`gen_corpus_v87.py`, `corpus/parts_v87/`,
`corpus/train_v87_additions.jsonl`,
`corpus/dev_v87_additions.jsonl`, `corpus/holdout_v87.jsonl`,
`corpus/BUILD_V87_LOG.md`, `corpus/manifest_v87_addendum.json`,
`verify_v87_rs.py`, `verify_v87_holdout.py`, `verify_v87_common.py`.

Baseline (verified 2026-12-05 by line count): corpus total
**111,741 train**, dev (incl. base) 5,311, holdouts total 13,023.
Coverage after v86 (strict, v3_coverage.py): **75,100 raw /
39,764 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 75,100 = 97.5% of the goal). This is a DEPTH tranche over
leaves already evidenced in v86, so coverage is expected to stay
flat — the gain is RS depth, reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-05)

All 25 train rule leaf paths (the P276 pair rule's two leaves
included) were re-checked in the wide pyang supply
(`gen_corpus_v4.wide_facts`, repo `.venv`): every path present
(transparent form), type/range identical to the v86 §1
yangson-probed values, `must=[]` / `when=[]` on every leaf:

Archive (3 range classes used, all under `/native/archive`):

- `/native/archive/log/config/logging/size` — uint16 1..1000
- `/native/archive/maximum` — uint8 1..14
- `/native/archive/time-period` — uint32 1..525600

Exception (2 range classes used, all under `/native/exception`):

- `/native/exception/crashinfo/buffersize` — uint16 32..256
- `/native/exception/crashinfo/maximum/files` — uint8 1..32

Memory (5 range classes used, all under `/native/memory`):

- `/native/memory/chunk/siblings/threshold` — uint32 2..4294967295
- `/native/memory/free/low-watermark/IO` — uint32 1..3994575
- `/native/memory/free/low-watermark/processor` — uint32 1..3994575
- `/native/memory/reserve/critical/memory-range` — uint32 1..4294967295
- `/native/memory/statistics/history/table` — uint8 12..72

Process (5 range classes used, all under `/native/process`):

- `/native/process/cpu/extended/history` — uint16 2..720
- `/native/process/cpu/statistics/limit/entry-percentage/entry-range` — uint8 1..100
- `/native/process/cpu/statistics/limit/entry-percentage/size` — uint32 5..86400
- `/native/process/cpu/threshold/type/interrupt/rising/cpu-range/cpu-range` — uint8 1..100
- `/native/process/cpu/threshold/type/total/rising/cpu-range/interval/cpu-range/falling/cpu-range/interval` — uint32 5..86400

Scheduler (4 range classes used, all under `/native/scheduler`):

- `/native/scheduler/allocate/interrupt-time` — uint16 400..60000
- `/native/scheduler/allocate/process-time` — uint16 100..4000
- `/native/scheduler/interval` — uint32 100..2147483647
- `/native/scheduler/runtime/netinput` — uint16 100..40000

Service (6 range classes used, all under `/native/service`):

- `/native/service/counters/max/age` — uint8 0..60
- `/native/service/heartbeat/fatal-count` — uint8 1..60
- `/native/service/heartbeat/interrupt-interval` — uint8 0..60
- `/native/service/heartbeat/interrupt-max` — uint8 0..60
- `/native/service/heartbeat/transmit-interval` — uint8 1..30
- `/native/service/heartbeat/warning-timeout` — uint8 5..60

(Distinct-leaf count for train: archive 3, exception 2, memory 5,
process 5, scheduler 4, service 6 = 25 distinct leaves over 25
leaf-slots, the P276 pair counting two slots. See §2 leaf
accounting.)

NOT an RS target (enumeration, IV depth only in v86, per the
numeric-predicates-only convention): archive log config notify
syslog contenttype. The remaining 10 range classes not used in
train (the other process cpu-threshold cpu-range/interval classes)
keep their v86 IV/SR/TE depth only — disclosed headroom, not
padded.

Predicate vocabulary (v38/v40/v42/v44/v68/v70/v73/v75/v77/v79/v81/
v83/v85 style): cap, floor, multiple, exactly, and one pair
comparison per profile at most ("X must be below Y", both values in
the question; pair nouns carry no standalone digits). Every tested
value lies inside the leaf's base schema range — the profile is
always the stricter constraint.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P269/P270 v85 holdout;
v86 authored no RS profiles). v87 train = **P271–P276**; v87
holdout = **P277/P278** (reserved — never in any train/dev record;
the generator asserts this). Train profiles (4 rules × 15 = 60
each, 360 total):

- **P271 archive+exception standard**: (1) archive logging size
  cap 500; (2) archive maximum floor 5; (3) exception crashinfo
  buffersize multiple of 32; (4) exception crashinfo files
  exactly 16.
- **P272 memory standard**: (1) memory chunk threshold cap
  1000000; (2) memory low-watermark IO floor 100000; (3) memory
  low-watermark processor multiple of 1000; (4) memory history
  table exactly 24.
- **P273 memory+process standard**: (1) memory reserve
  memory-range floor 1000000; (2) process cpu history cap 360;
  (3) process entry-range multiple of 10; (4) process entry size
  exactly 3600.
- **P274 scheduler standard**: (1) scheduler interrupt-time cap
  30000; (2) scheduler process-time floor 500; (3) scheduler
  interval multiple of 1000; (4) scheduler netinput exactly
  10000.
- **P275 service standard**: (1) service counters age cap 30;
  (2) service heartbeat fatal-count floor 10; (3) service
  heartbeat interrupt-interval multiple of 5; (4) service
  heartbeat transmit-interval exactly 15.
- **P276 mixed relation standard**: (1) pair — service heartbeat
  interrupt-max must be below service heartbeat warning-timeout;
  (2) process interrupt rising cpu-range floor 50; (3) process
  total falling interval multiple of 100; (4) archive
  time-period exactly 1440.

Holdout profiles (4 rules × 15 = 60 each, 120 total; generated
FIRST; every rule re-predicates a train leaf with a different
predicate/threshold — the v23 precedent):

- **P277 holdout standard**: (1) archive logging size floor 100;
  (2) scheduler interrupt-time floor 1000; (3) service counters
  age multiple of 10; (4) service heartbeat fatal-count exactly
  30.
- **P278 holdout relation standard**: (1) pair — memory
  low-watermark IO must be below memory low-watermark processor;
  (2) exception crashinfo buffersize cap 128; (3) scheduler
  process-time multiple of 500; (4) archive maximum exactly 7.

Leaf accounting: train rules touch 25 leaf-slots (the P276 pair
counts two) over 25 distinct range leaves — no leaf is reused
anywhere in train, and within-profile leaf-disjointness holds
for all six train profiles. Holdout rules touch 9 leaf-slots
over 9 distinct leaves, each re-predicated with a different
predicate and threshold from its train rule.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v87** — RS P277/P278 only, split `held_out_v87`,
   zero prompt overlap against every v1–v86 file, gated
   in-generator.
2. **RS archive+exception+memory+process+scheduler+service** —
   P271–P276, prompt-deduped against ALL prior files +
   holdout-v87, splits by the v4 group-ordered quota (quota 24:
   360 records → train 335 / dev 25 expected).
3. **Finalize** — additions assembly, manifest_v87_addendum with
   strict coverage before/after, BUILD_V87_LOG completion, git
   freeze check on v1–v86 files.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V87_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for EIGRP, NHRP,
  Cisco-IOS-XE-ip and Cisco-IOS-XE-umbrella (v61 §1), for the
  defining modules of most other never-probed subtrees (template,
  voice, line, controller, alarm-profile, diagnostic,
  bridge-domain, ethernet CFM/OAM, logging, route-map — v72 §1),
  for Cisco-IOS-XE-mdns-gateway (v76 §1), for
  Cisco-IOS-XE-track (v78 §1), for the three direct
  radius-server leaves (deadtime / retransmit / timeout — v80 §1
  member-level case), for the five snmp pimstdmib
  notification-period period leaves (RawMemberError on the
  Cisco-IOS-XE-multicast:pimstdmib member — v84 §1), and for
  all 19 buffers candidates (v86 §1). Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v87

With v87 the archive, exception, memory, process, scheduler and
service trees have full IV/SR/TE/RS depth on the v86 probe map (RS
over 25 of the 35 range leaves; the remaining 10 range leaves and
the 1 enumeration class keep their v86 depth only). Next
frontiers: cross-family compositions, or further new arbitrable
ground (the rest of the v78 §1 inventory supply). Training stays
held until Avinash says run it; the future run's base model is
NOT Qwen (US model, "Thinking Systems Inkling 2 Mini", name as he
stated it). (The full-corpus Tinker run launched 2026-12-04 at
Avinash's direct word in chat is separate work, observed and left
untouched by this job; this tranche does no training, $0 spend.)
