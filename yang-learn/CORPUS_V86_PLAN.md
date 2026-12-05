# Corpus v86 plan — DEPTH tranche 84 (IV + SR/TE, archive + exception + memory + process + scheduler + service trees)

Status: written 2026-12-05 BEFORE any v86 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v84/v85 closed the snmp /
login / identity / user-name trees and named the next frontier as
further new arbitrable ground from the remaining v78 §1 inventory
supply (~141 further GO classes in smaller subtrees). This tranche
takes the next coherent group in that supply — the six system
trees `/native/archive/`, `/native/exception/`, `/native/memory/`,
`/native/process/`, `/native/scheduler/` and `/native/service/` —
with a FRESH inventory + probe session (2026-12-05, this plan §1)
that also probed the sibling `/native/buffers/` tree: **55
candidates, 36 GO / 17 NO-GO, plus 2 PRE_EXCLUDED** (all 19 buffers
candidates fail — §1). All six chosen trees have PM breadth only
(v5/v6) and never IV/SR/TE/RS depth. RS profiles over this ground
are deferred to v87 (the v84→v85 pattern). No Codex gate. Corpus
v1–v85 files are FROZEN. All v86 work lands as new files:
`gen_corpus_v86.py`, `corpus/parts_v86/`, `corpus/instances_v86/`,
`corpus/train_v86_additions.jsonl`, `corpus/dev_v86_additions.jsonl`,
`corpus/holdout_v86.jsonl`, `corpus/BUILD_V86_LOG.md`,
`corpus/manifest_v86_addendum.json`, `verify_v86_holdout.py`,
`verify_v86_iv.py`, `verify_v86_srte.py` (+ `verify_v86_common.py`).

Method is v84's, unchanged: facts ONLY from pyang (wide load via
`gen_corpus_v4.wide_facts`); verdicts ONLY from yangson against the
scoped library (`scoped-library.json`, 64 modules, UNMODIFIED —
blocker B1 stands: BGP/RIP PM-only). States are built by a generic
chain-driven builder (the v49/v53/v57/v74/v76/v78/v80/v84 pattern:
each class carries its pyang schema chain — containers/lists/keys,
choice and case nodes elided in instance JSON exactly as yangson
expects — and states are built by walking the chain, qualifying
each node's JSON key iff its defining module differs from its
parent's). Intended labels yangson disagrees with are DROPPED and
reported, never relabeled. Every batch is verified by fresh
independent checker code (`verify_v86_*.py`). PV is skipped
(NO_RENDERER).

Baseline (verified 2026-12-05 by line count): corpus total
**111,338 train**, dev (incl. base) 5,257, holdouts total 12,897.
Coverage after v85 (strict, v3_coverage.py): **75,098 raw /
39,762 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 75,098 = 97.5% of the goal). This is a DEPTH tranche over
leaves already PM-evidenced, so coverage is expected to stay
~flat — the gain is instance-family depth, reported as such.

## 1. Yangson arbitration probes (run pre-generation, 2026-12-05)

Inventory: candidates are the wide pyang facts (via
`gen_corpus_v4.wide_facts`) with a range or enumeration type, no
must/when, no union, under the prefixes `/native/archive/`,
`/native/buffers/`, `/native/exception/`, `/native/memory/`,
`/native/process/`, `/native/scheduler/` and `/native/service/` —
55 candidates (archive 4, buffers 19, exception 2, memory 5,
process 15, scheduler 4, service 6). Every candidate was probed
FRESH in this session with yangson against the scoped library
(the v84 generator machinery with the probe prefixes: per class
the full train IV case set — both boundary bads + valids split
across two train contexts; 472 instances in total). **36 classes
arbitrated exactly as intended** (every valid accepted; every bad
rejected with an error citing the target leaf; 319/319 probe
records for these classes kept, 0 drops); **17 NO-GO**, all in
buffers, excluded at plan time (the NO_GO set in
`gen_corpus_v86.py`):

- All 17 buildable buffers classes (`/native/buffers/VeryLarge/
  {initial,max-free,permanent}`, `big/{initial,max-free,
  permanent}`, `fastswitching/max-free`, `huge/{initial,max-free,
  permanent,size}`, `large/{initial,max-free,permanent}`,
  `verybig/{initial,max-free,permanent}`) — every one of their
  153 probe records was dropped (85 valid instances rejected by
  yangson, 68 bad instances failing with RawMemberError on the
  chain-built state before the target leaf's own constraint is
  reached): the `buffers` member does not arbitrate in the scoped
  library for chain-built states, so no buffers class arbitrates
  exactly as intended. No class was relabelled and no state was
  enriched to rescue a class — the v53/v55/v61/v76/v78/v84
  discipline.

Two further candidates are **PRE_EXCLUDED** at plan time (the
PRE_EXCLUDED mechanism in `gen_corpus_v86.py`, disclosed here):

- `/native/buffers/fastswitching/initial` and
  `/native/buffers/fastswitching/permanent` — their pyang types
  carry a range form whose value pool the established
  `_values_for` derivation cannot build (the v84 precedent).

SR/TE eligibility (the v49 §3 filter): the target leaf is a list
key in exactly 9 GO classes (the process cpu-threshold
`cpu-range/cpu-range` leaves — the threshold `type` list is keyed
through the cpu-range chain) — those **9 classes are IV-only**,
disclosed, not padded. No GO class carries a choice/case node in
its chain. The remaining **27 plain classes** (no key target, no
choice/case in chain) are IV + SR/TE eligible. All 36 GO classes
are plain `leaf` kind. No GO class is a single-member
enumeration.

GO classes (type from pyang wide facts, leaf must/when-free in
every case; "plain" = IV + SR/TE eligible):

Archive (4 GO, all under `/native/archive`):

- `/native/archive/log/config/logging/size` — uint16 range 1..1000 — plain (IV + SR/TE)
- `/native/archive/log/config/notify/syslog/contenttype` — enumeration {plaintext, xml} — plain (IV + SR/TE)
- `/native/archive/maximum` — uint8 range 1..14 — plain (IV + SR/TE)
- `/native/archive/time-period` — uint32 range 1..525600 — plain (IV + SR/TE)

Exception (2 GO, all under `/native/exception`):

- `/native/exception/crashinfo/buffersize` — uint16 range 32..256 — plain (IV + SR/TE)
- `/native/exception/crashinfo/maximum/files` — uint8 range 1..32 — plain (IV + SR/TE)

Memory (5 GO, all under `/native/memory`):

- `/native/memory/chunk/siblings/threshold` — uint32 range 2..4294967295 — plain (IV + SR/TE)
- `/native/memory/free/low-watermark/IO` — uint32 range 1..3994575 — plain (IV + SR/TE)
- `/native/memory/free/low-watermark/processor` — uint32 range 1..3994575 — plain (IV + SR/TE)
- `/native/memory/reserve/critical/memory-range` — uint32 range 1..4294967295 — plain (IV + SR/TE)
- `/native/memory/statistics/history/table` — uint8 range 12..72 — plain (IV + SR/TE)

Process (15 GO, all under `/native/process`):

- `/native/process/cpu/extended/history` — uint16 range 2..720 — plain (IV + SR/TE)
- `/native/process/cpu/statistics/limit/entry-percentage/entry-range` — uint8 range 1..100 — plain (IV + SR/TE)
- `/native/process/cpu/statistics/limit/entry-percentage/size` — uint32 range 5..86400 — plain (IV + SR/TE)
- `/native/process/cpu/threshold/type/interrupt/rising/cpu-range/cpu-range` — uint8 range 1..100 — key-target (IV-only)
- `/native/process/cpu/threshold/type/interrupt/rising/cpu-range/interval/cpu-range/cpu-range` — uint32 range 5..86400 — key-target (IV-only)
- `/native/process/cpu/threshold/type/interrupt/rising/cpu-range/interval/cpu-range/falling/cpu-range/cpu-range` — uint8 range 1..100 — key-target (IV-only)
- `/native/process/cpu/threshold/type/interrupt/rising/cpu-range/interval/cpu-range/falling/cpu-range/interval` — uint32 range 5..86400 — plain (IV + SR/TE)
- `/native/process/cpu/threshold/type/process/rising/cpu-range/cpu-range` — uint8 range 1..100 — key-target (IV-only)
- `/native/process/cpu/threshold/type/process/rising/cpu-range/interval/cpu-range/cpu-range` — uint32 range 5..86400 — key-target (IV-only)
- `/native/process/cpu/threshold/type/process/rising/cpu-range/interval/cpu-range/falling/cpu-range/cpu-range` — uint8 range 1..100 — key-target (IV-only)
- `/native/process/cpu/threshold/type/process/rising/cpu-range/interval/cpu-range/falling/cpu-range/interval` — uint32 range 5..86400 — plain (IV + SR/TE)
- `/native/process/cpu/threshold/type/total/rising/cpu-range/cpu-range` — uint8 range 1..100 — key-target (IV-only)
- `/native/process/cpu/threshold/type/total/rising/cpu-range/interval/cpu-range/cpu-range` — uint32 range 5..86400 — key-target (IV-only)
- `/native/process/cpu/threshold/type/total/rising/cpu-range/interval/cpu-range/falling/cpu-range/cpu-range` — uint8 range 1..100 — key-target (IV-only)
- `/native/process/cpu/threshold/type/total/rising/cpu-range/interval/cpu-range/falling/cpu-range/interval` — uint32 range 5..86400 — plain (IV + SR/TE)

Scheduler (4 GO, all under `/native/scheduler`):

- `/native/scheduler/allocate/interrupt-time` — uint16 range 400..60000 — plain (IV + SR/TE)
- `/native/scheduler/allocate/process-time` — uint16 range 100..4000 — plain (IV + SR/TE)
- `/native/scheduler/interval` — uint32 range 100..2147483647 — plain (IV + SR/TE)
- `/native/scheduler/runtime/netinput` — uint16 range 100..40000 — plain (IV + SR/TE)

Service (6 GO, all under `/native/service`):

- `/native/service/counters/max/age` — uint8 range 0..60 — plain (IV + SR/TE)
- `/native/service/heartbeat/fatal-count` — uint8 range 1..60 — plain (IV + SR/TE)
- `/native/service/heartbeat/interrupt-interval` — uint8 range 0..60 — plain (IV + SR/TE)
- `/native/service/heartbeat/interrupt-max` — uint8 range 0..60 — plain (IV + SR/TE)
- `/native/service/heartbeat/transmit-interval` — uint8 range 1..30 — plain (IV + SR/TE)
- `/native/service/heartbeat/warning-timeout` — uint8 range 5..60 — plain (IV + SR/TE)

## 2. Reservations (holdout first)

Train key-dummy contexts: names EXP86A / EXP86B / EXP86C,
process-id dummy 1–3, ip 10.2.2.2 / 10.2.2.3 (the generic
`_dummy_for`/`_key_dummies` logic fills each list key from its
pyang type). Holdout-v86 is generated BEFORE any train part, from
NEW reservation material only: name HOLD86SYS, pid 8600, ip
10.98.0.1, plus the disjoint holdout value pools of the
established `_values_for` pattern (range classes: bad a−2,
valids drawn from the reserved interior points; enumeration
classes: bad "not-a-real-value", first member as valid). For GO
classes whose chain-built state is identical under the train and
holdout contexts (no list ancestor, or list keys with
context-invariant dummies), disjointness rests on the disjoint
value pools plus the zero-prompt-overlap gate (any holdout prompt
colliding with a prior file aborts the build; independently
verified); those classes are enumerated in
`verify_v86_holdout.py` as CTX_INVARIANT_PATHS (the v72/v78/v84
pattern), computed by direct state comparison under both
contexts at generator bring-up. One disclosed consequence of the
established pattern: the enumeration holdout valid is the first
member, whose train IV case carries the identical prompt for a
context-invariant class — that train record is removed by the
train-side dedupe gate and reported as a dedupe, never padded
(the v80/v84 precedent). Reserved holdout pools from earlier
tranches (the 20,220 reserved-list interface facts, the 2,300
reserved-hash non-interface facts) stay holdout-only and are NOT
used here — holdout-v86 reservations are fresh v86 material.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v86** — IV + SR/TE from the §2 reservations only,
   split `held_out_v86`, zero prompt overlap against every
   v1–v85 file, gated in-generator.
2. **IV archive+exception+memory+process+scheduler+service** —
   the §1 classes, each with matched train-context cases (range:
   both boundary bads + valids split across two contexts;
   enumeration: bad + all members).
3. **SR/TE archive+exception+memory+process+scheduler+service** —
   paired state_reconstruction / typed_edit over the 27 eligible
   classes, op rotation set/add/unset by class index, 4 variants
   each.
4. **Finalize** — additions assembly, manifest_v86_addendum with
   strict coverage before/after, BUILD_V86_LOG completion, git
   freeze check on v1–v85 files.

Split quotas: v84 used quota 26 for ~660 generated records and
v86's expected yield is of the same order (~535 generated before
dedupe: IV ~319, SR/TE ~216), so the v84 quotas are carried
unchanged and applied per batch with the v4 group-ordered rule:
**IV quota 26, SR/TE quota 26**. The realized splits are stated
in BUILD_V86_LOG.md.

Every batch: generate → yangson arbitration (validate4, drops
reported never relabeled) → prompt dedupe → independent
verification (fresh checker per batch) → BUILD_V86_LOG.md entry →
commit, direct to main. No "Co-Authored-By: Muse" trailer.
Publishing: push to origin + coverage Pages refresh is authorized
(Avinash, 2026-12-02); the slm.aag1091.com public-log clone is NOT
touched in this tranche. Hugging Face publishing still waits.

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
  member-level case), and for the five snmp pimstdmib
  notification-period period leaves (RawMemberError on the
  Cisco-IOS-XE-multicast:pimstdmib member — v84 §1). This plan §1
  adds a sibling member-level case in the same family: all 19
  buffers candidates fail arbitration for chain-built states
  (17 NO-GO + 2 PRE_EXCLUDED). Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v86

With v86 the archive, exception, memory, process, scheduler and
service trees have IV/SR/TE depth over all 36 yangson-arbitrable
classes probed in §1 (27 with SR/TE; the 9 key-target process
cpu-threshold classes keep IV only). The buffers tree is closed
as NO-GO on the current probe map (member-level B1 case). Next:
RS profiles over the v86 range classes (v87, the v84→v85
pattern), cross-family compositions, or further new arbitrable
ground (the rest of the v78 §1 inventory supply — ~105 further
GO classes in smaller subtrees remain). Training stays held
until Avinash says run it; the future run's base model is NOT
Qwen (US model, "Thinking Systems Inkling 2 Mini", name as he
stated it). (The full-corpus Tinker run launched 2026-12-04 at
Avinash's direct word in chat is separate work, observed and
left untouched by this job; this tranche does no training,
$0 spend.)
