# Corpus v79 plan — DEPTH tranche 77 (RS, domain + hw-module + redundancy profiles)

Status: written 2026-12-05 BEFORE any v79 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v78 supplied IV/SR/TE depth over
the 51 yangson-arbitrable domain / hw-module / redundancy classes
and explicitly deferred RS to this tranche (the v76→v77 pattern).
This tranche supplies that RS: hand-authored deployment profiles
embedded in the prompt, each rule a simple declarative predicate
over one (or two) v78-ground domain/hw-module/redundancy leaves, 15
questions per rule, verdicts computed by the predicate in the
generator and re-evaluated independently by fresh checker code that
parses the rule text and the tested value(s) back out of the
prompt. RS records carry `validation: {tool: none}` — no yangson
arbitration applies to profile rules (v23/v25/v27/v29/v31/v33/v36/
v38/v40/v42/v44/v46/v48/v50/v54/v56/v58/v60/v62/v64/v66/v68/v70/
v73/v75/v77 precedent); the base schema facts (ranges) come from
pyang only, via `gen_corpus_v4.wide_facts`, and every rule's source
path is a real constrained fact in that supply (re-verified
2026-12-05, §1 — all 33 chosen paths present, ranges identical to
the v78 §1 yangson-probed values, every class must/when-free).
Supply note: the v78 GO set carries **38 range classes** (the other
13 GO classes are enumerations, which are NOT RS targets — numeric
predicates only, the v38/v40/v75/v77 convention). 38 distinct
leaves cannot all be covered by the 32 rule slots of the standard
8-profile × 4-rule shape, so this tranche covers 33 of them (24
train rules are globally leaf-disjoint; the 2 holdout profiles
touch 9 further leaves, one holdout rule being a pair over two
leaves) and discloses the 5 uncovered leaves in §1 rather than
padding: every profile targets at least four DISTINCT leaves and
no profile reuses the same leaf in two of its rules (the v23
guard, held in full). RS rules predicate over the leaf value in
the prompt only, so the key-target / choice-case chain shapes that
made most hw-module and several redundancy classes IV-only for
SR/TE in v78 do not restrict RS (the v48/v77 precedent). Holdout
profiles touch only leaves unused in train, with different
predicates, thresholds and question values from every train
profile, so holdout prompts are disjoint from train prompts by
construction as well as by the zero-overlap gate. One class note:
`/native/redundancy/application/redundancy/group/vpn` is a range
class (uint32 0..65535) used by holdout profile P246 — the v78
yangson/applier drops for this leaf-list class (invalid citations
not naming the target leaf; applier add-edit reconstruction) do
NOT block RS, because RS predicates are prompt-only and carry
`validation: {tool: none}`; the class is used and the drops are
noted here per the v78 log. No Codex gate. Corpus v1–v78 files are
FROZEN. All v79 work lands as new files: `gen_corpus_v79.py`,
`corpus/parts_v79/`, `corpus/train_v79_additions.jsonl`,
`corpus/dev_v79_additions.jsonl`, `corpus/holdout_v79.jsonl`,
`corpus/BUILD_V79_LOG.md`, `corpus/manifest_v79_addendum.json`,
`verify_v79_rs.py`, `verify_v79_holdout.py`,
`verify_v79_common.py`.

Baseline (verified 2026-12-05 by line count): corpus total
**108,883 train**, dev (incl. base) 5,028, holdouts total 12,089.
Coverage after v78 (strict, v3_coverage.py): **75,092 raw /
39,756 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 75,092 = 97.5% of the goal). This is a DEPTH tranche over
leaves already evidenced in v78, so coverage is expected to stay
flat — the gain is RS depth, reported as such.

## 1. Source paths (pyang facts, re-verified 2026-12-05)

All 38 v78 §1 range classes were re-checked in the wide pyang
supply (`gen_corpus_v4.wide_facts`, repo `.venv`): every path
present (transparent form), type/range identical to the v78 §1
yangson-probed values, `must=[]` / `when=[]` on every leaf:

Domain (12 range classes, all under `/native/domain`):

- `/native/domain/vrf/border/advanced/monitor-cache-percent` uint8 1..100
- `/native/domain/vrf/master/advanced/byte-loss-threshold` uint16 0..5600
- `/native/domain/vrf/master/advanced/channel-unreachable-timer` uint16 1..65535
- `/native/domain/vrf/master/advanced/minimum-mask-length` uint8 1..32
- `/native/domain/vrf/master/advanced/packet-loss-threshold` uint8 1..100
- `/native/domain/vrf/master/advanced/smart-probes/destination-port` uint16 1..65535
- `/native/domain/vrf/master/advanced/smart-probes/source-port` uint16 1..65535
- `/native/domain/vrf/master/advanced/syslog/tca-time-min` uint32 30..36000
- `/native/domain/vrf/master/advanced/tcp/mc-port` uint16 1..65535
- `/native/domain/vrf/master/advanced/threshold-variance` uint8 0..100
- `/native/domain/vrf/master/advanced/traffic-class-ageout-timer/interval` uint16 5..65535
- `/native/domain/vrf/master/transit` uint8 1..64

Hw-module (12 range classes, all under `/native/hw-module`):

- `/native/hw-module/breakout-cnfg/module/module-number` uint8 1..31
- `/native/hw-module/breakout-cnfg/module/port/port-number` uint8 1..32
- `/native/hw-module/breakout-cnfg/module/port/switch/switch-number` uint8 1..32
- `/native/hw-module/breakout-cnfg/range/start-endport/end-port` uint8 1..64
- `/native/hw-module/breakout-cnfg/range/start-endport/start-port` uint8 1..64
- `/native/hw-module/breakout/port-number` uint8 1..32
- `/native/hw-module/slot/port-group/single-port-group/port-group-value` uint8 1..32
- `/native/hw-module/switch/breakout/port` uint8 1..64
- `/native/hw-module/switch/breakout/range/start-endport/end-port` uint8 1..64
- `/native/hw-module/switch/breakout/range/start-endport/start-port` uint8 1..64
- `/native/hw-module/switch/slot/port-group/single-port-group/port-group-value` uint8 1..32
- `/native/hw-module/switch/switch-number` uint8 1..8

Redundancy (14 range classes, all under `/native/redundancy`):

- `/native/redundancy/application/redundancy/dampening` uint16 100..10000
- `/native/redundancy/application/redundancy/group/id` uint8 1..2
- `/native/redundancy/application/redundancy/group/priority/value` uint8 1..255
- `/native/redundancy/application/redundancy/group/timers/delay` uint16 0..10000
- `/native/redundancy/application/redundancy/group/tloc-change/increase-preference` uint32 1..4294967295
- `/native/redundancy/application/redundancy/group/track-enable` uint16 1..32767
- `/native/redundancy/application/redundancy/group/vpn` uint32 0..65535
- `/native/redundancy/application/redundancy/protocol/authentication/md5/key-string/timeout` uint16 0..32767
- `/native/redundancy/application/redundancy/protocol/id` uint8 1..8
- `/native/redundancy/application/redundancy/protocol/timers/hellotime/hellotime-config/hellotime-value` uint16 1..254
- `/native/redundancy/application/redundancy/protocol/timers/hellotime/msec/msec-value` uint16 250..1000
- `/native/redundancy/main-cpu/standby/initialization/delay/second` uint16 30..1800
- `/native/redundancy/notification-timer` uint16 8000..30000
- `/native/redundancy/timer/rpso` uint16 120..1200

NOT RS targets (enumerations, IV/SR/TE depth only, per the
numeric-predicates-only convention): domain border password
encryption, domain master mitigation-mode, domain master
traffic-class-ageout interval-unit, domain master load-balance
dscp policy, domain master password encryption, hw-module slot
select speed, hw-module switch network-module mode,
hw-module switch network-module, hw-module switch slot select
speed, hw-module uplink mode, redundancy md5 key-string encrypt,
redundancy text encrypt, redundancy mode.

NOT covered by any v79 profile (5 of the 38 range leaves; they
keep their v78 IV/SR/TE depth only — the standard 32-slot shape
cannot cover a 38-leaf supply, disclosed here, never padded):
domain traffic-class-ageout-timer interval; hw-module switch
breakout range end-port; hw-module switch breakout range
start-port; redundancy group id; redundancy md5 key-string
timeout. (Redundancy group id's 1..2 range also leaves almost no
room for a stricter non-degenerate profile predicate.)

Predicate vocabulary (v38/v40/v42/v44/v68/v70/v73/v75/v77 style):
cap, floor, multiple, exactly, and one pair comparison per profile
at most ("X must be below Y", both values in the question; pair
nouns carry no standalone digits). Every tested value lies inside
the leaf's base schema range — the profile is always the stricter
constraint. Holdout profiles use leaves unused in train, so no
holdout rule touches a train leaf at all.

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (…P237/P238 v77 holdout;
v78 authored no RS profiles). v79 train = **P239–P244**; v79
holdout = **P245/P246** (reserved — never in any train/dev
record; the generator asserts this). Train profiles (4 rules × 15
= 60 each, 360 total):

- **P239 domain standard**: (1) domain monitor-cache-percent
  cap 80; (2) domain byte-loss-threshold floor 100; (3) domain
  packet-loss-threshold multiple of 5; (4) domain
  minimum-mask-length exactly 24.
- **P240 domain ports standard**: (1) domain smart-probes
  destination-port cap 50000; (2) domain smart-probes
  source-port floor 1024; (3) domain tcp mc-port multiple of
  100; (4) domain syslog tca-time-min exactly 3600.
- **P241 hw-module breakout standard**: (1) hw-module breakout
  module-number cap 16; (2) hw-module breakout module
  port-number floor 8; (3) hw-module breakout port-number
  multiple of 4; (4) hw-module slot port-group-value exactly 16.
- **P242 hw-module switch standard**: (1) hw-module
  switch-number cap 4; (2) hw-module breakout module
  switch-number floor 16; (3) hw-module switch breakout port
  multiple of 8; (4) hw-module switch slot port-group-value
  exactly 8.
- **P243 redundancy standard**: (1) redundancy dampening cap
  5000; (2) redundancy group priority value floor 100; (3)
  redundancy group track-enable multiple of 100; (4) redundancy
  notification-timer exactly 15000.
- **P244 redundancy timers standard**: (1) redundancy group
  timers delay cap 5000; (2) redundancy protocol hellotime value
  floor 100; (3) redundancy protocol hellotime msec value
  multiple of 50; (4) redundancy rpso timer exactly 600.

Holdout profiles (4 rules × 15 = 60 each, 120 total; generated
FIRST):

- **P245 domain and hw-module holdout standard**: (1) domain
  channel-unreachable-timer floor 1000; (2) domain
  threshold-variance cap 50; (3) pair — hw-module breakout range
  start-port must be below hw-module breakout range end-port;
  (4) domain transit exactly 32.
- **P246 redundancy holdout standard**: (1) redundancy group
  vpn cap 32768; (2) redundancy standby initialization delay
  seconds floor 300; (3) redundancy group tloc-change
  increase-preference multiple of 1000000; (4) redundancy
  protocol id exactly 4.

Leaf accounting: train rules touch 24 leaf-slots over 24 distinct
range leaves (globally leaf-disjoint across all six train
profiles); holdout rules touch 9 further distinct leaves (the
P245 pair counts two slots). 33 of the 38 range leaves are
covered by v79; within-profile leaf-disjointness holds for all
eight profiles (P239 4 distinct, P240 4, P241 4, P242 4, P243 4,
P244 4, P245 5 counting the pair's two leaves, P246 4).

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v79** — RS P245/P246 only, split `held_out_v79`,
   zero prompt overlap against every v1–v78 file, gated
   in-generator.
2. **RS domain+hw-module+redundancy** — P239–P244,
   prompt-deduped against ALL prior files + holdout-v79, splits
   by the v4 group-ordered quota (quota 24: 360 records → train
   335 / dev 25 expected).
3. **Finalize** — additions assembly, manifest_v79_addendum with
   strict coverage before/after, BUILD_V79_LOG completion, git
   freeze check on v1–v78 files.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V79_LOG.md entry → commit,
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
  for Cisco-IOS-XE-mdns-gateway (v76 §1), and for
  Cisco-IOS-XE-track (v78 §1: the redundancy group/track
  subtree). Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v79

With v79 the domain, hw-module and redundancy trees have full
IV/SR/TE/RS depth on the v78 probe map (RS over 33 of the 38 range
classes; the 13 enumeration classes and the 5 disclosed range
leaves keep IV/SR/TE depth only). Next frontiers: cross-family
compositions, or further new arbitrable ground (the v78 §1
inventory leaves 234 further GO classes in smaller subtrees —
radius-server/ldap/snmp/access-session/clock/login/identity/
user-name and others — for later tranches). Training stays held
until Avinash says run it; the future run's base model is NOT
Qwen (US model, "Thinking Systems Inkling 2 Mini", name as he
stated it). (The full-corpus Tinker run launched 2026-12-04 at
Avinash's direct word in chat is separate work, observed running
and left untouched by this job; this tranche does no training,
$0 spend.)
