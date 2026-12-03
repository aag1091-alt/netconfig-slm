# Corpus v31 plan — DEPTH tranche 29 (RS, SNMP profiles)

Status: written 2026-12-03 BEFORE any v31 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method, in the standing order — IS-IS RS (v23), LISP IV/SR/TE (v24),
LISP RS (v25), policy IV/SR/TE (v26), policy RS (v27), crypto
IV/SR/TE (v28), crypto RS (v29), SNMP IV/SR/TE (v30), then SNMP RS
here, then AAA. No Codex gate (the board does not block generation).
Corpus v1–v30 files are FROZEN: no earlier corpus file, part,
manifest, holdout or combined train file is modified. All v31 work
lands as new files: `gen_corpus_v31.py`,
`corpus/parts_v31/`, `corpus/train_v31_additions.jsonl`,
`corpus/dev_v31_additions.jsonl`, `corpus/holdout_v31.jsonl`,
`corpus/BUILD_V31_LOG.md`, `corpus/manifest_v31_addendum.json`,
`verify_v31_rs.py`, `verify_v31_holdout.py`,
`verify_v31_common.py`.

Why RS, why SNMP: PM train breadth is EXHAUSTED (v21 finalize:
0 train-eligible facts outside the reserved slices). v30 added
IV + SR/TE depth for `/native/snmp-server` (Cisco-IOS-XE-snmp) and
explicitly deferred RS: "SNMP RS profiles need new declarative
predicate design over SNMP instances" (v30 plan §3,
BUILD_V30_LOG). This tranche supplies that design, following the
v23/v25/v27/v29 RS method exactly: hand-authored deployment
profiles embedded in the prompt, each rule a simple declarative
predicate over one (or two) SNMP leaves, 15 questions per rule,
verdicts computed by the predicate in the generator and
re-evaluated independently by fresh checker code that parses the
rule text and the tested value(s) back out of the prompt. RS
records carry `validation: {tool: none}` — no yangson arbitration
applies to profile rules (v3–v5, v23, v25, v27, v29 precedent);
the base schema facts (ranges, enumerations) come from pyang
only, via `gen_corpus_v4.wide_facts`, and every rule's source
path is a real constrained fact in that supply (probed
2026-12-03, §1). Design guard from the v23 build, applied in
v25/v27/v29 and here: no profile reuses the same leaf in two of
its rules (the v23 P32 rules (1)/(4) collision); every v31
profile targets at least four DISTINCT leaves (a pair rule
targets two distinct leaves and counts both).

Baseline (re-verified 2026-12-03 by line count): corpus total
**80,001 train** (v1 1,047 + v2 371 + v3 2,782 + v4 5,213 + v5
22,419 + v6 19,732 + v7 3,562 + v8 3,508 + v9 3,283 + v10 2,833 +
v11 2,317 + v12 1,626 + v13 1,280 + v14 1,244 + v15 1,244 + v16
1,231 + v17 1,217 + v18 1,203 + v19 968 + v20 217 + v21 20 + v22
120 + v23 334 + v24 192 + v25 335 + v26 297 + v27 335 + v28 426 +
v29 335 + v30 310), dev (incl. base) 3,426, holdouts total 3,210.
Coverage after v30 (strict, v3_coverage.py): **74,950 raw /
39,614 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 74,950 = 97.3% of the goal). This is a DEPTH tranche over
leaves already PM/IV/SR/TE-evidenced in v5/v6/v30, so
raw/normalized coverage is expected to stay flat — the gain is
RS depth on a previously RS-uncovered family, reported as such.

## 1. Source paths (pyang facts, probed 2026-12-03)

All twenty-four rule-target leaves are constrained facts in the
wide pyang supply (ranges/enumerations below are the v30 §1
yangson-probed values, re-confirmed against `wide_facts`
2026-12-03 — every path present, every range identical):

Top-level (`/native/snmp-server`):

- `/native/snmp-server/packetsize` — uint32 484..17892
- `/native/snmp-server/queue-length` — uint16 1..5000
- `/native/snmp-server/ip/dscp` — uint8 0..63
- `/native/snmp-server/ip/precedence` — uint8 0..7
- `/native/snmp-server/manager/session-timeout` — uint32
  10..2147483
- `/native/snmp-server/trap/timeout` — uint16 1..1000
- `/native/snmp-server/subagent/cache/timeout` — uint8 0..100
- `/native/snmp-server/subagent/datastage/timeout` — uint8 0..100
- `/native/snmp-server/subagent/fetch/count` — uint8 1..100

Enable traps (`/native/snmp-server/enable/enable-choice/traps`):

- `atm/pvc/interval` — uint16 1..3600
- `atm/pvc/fail-interval` — uint16 0..3600
- `atm/subif/count` — uint16 1..1000
- `atm/subif/interval` — uint16 0..3600
- `errdisable/notification-rate` — uint16 0..10000
- `port-security/trap-rate` — uint16 0..1000
- `ospf-config/rate-limit/max-traps` — uint16 0..300
- `ospf-config/rate-limit/window-size` — uint8 2..60
- `ospfv3-config/rate-limit/max-traps` — uint16 0..300
- `ospfv3-config/rate-limit/window-size` — uint8 2..60

Lists / enumerations:

- `/native/snmp-server/community-config/permission` —
  enumeration {ro, rw}
- `/native/snmp-server/view/inc-exl` — enumeration
  {excluded, included}
- `/native/snmp-server/file-transfer/access-group-with-protocol/protocol`
  — enumeration {tftp, rcp, scp, ftp, sftp}

Excluded at plan time (never relabeled): the numeric-string
enumerations (community `encryption` {0, 6, 7}, traps atm
`mibversion` {1, 2}) make poor text RS predicates — a "must be
7" rule is indistinguishable from a numeric predicate for the
independent verifier — and the pattern/length leaves (engineID
local, community view/ipv6 lengths) and the duplicate-key
classes are not single-value predicates; all stay excluded, as
do the v30 NO-GO classes (unqualified members, integer-form
numeric enumerations, traps bgp suboptions, allow/vrf
must-gate). The rest of the snmp-server tree (host / host-config
lists, group, user, engineID remote) was not probed in v30 and
stays out of scope.

Predicate vocabulary (each independently re-evaluable from the
prompt text alone, v23/v25/v27/v29 verifier style): cap ("must
not exceed N"), floor ("must be at least N"), multiple ("must be
a multiple of N"), exactly ("must be exactly N"), enumeration
equality ("must be X"), enumeration exclusion ("must not be X"),
and one pair comparison per profile at most ("X must be below
Y", both values in the question). Every tested value lies inside
the leaf's base schema range/enumeration — the profile is always
the stricter constraint. Pair-rule question nouns carry no
digits (the verifier extracts both values from the question
text), so pair nouns are the short forms ("atm pvc interval",
"atm pvc fail-interval", "subagent cache timeout", "subagent
datastage timeout" — the ospfv3 leaves are never used in pair
nouns because "ospfv3" itself contains a digit).

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence: P1–P6 bench/v1,
P7–P12 v3 train, P13/P14 v3 holdout, P15–P20 v4 train, P21/P22
v4 holdout, P23–P28 v5 train, P29/P30 v5 holdout, P31–P36 v23
train, P37/P38 v23 holdout, P39–P44 v25 train, P45/P46 v25
holdout, P47–P52 v27 train, P53/P54 v27 holdout, P55–P60 v29
train, P61/P62 v29 holdout. v31 train = **P63–P68**; v31 holdout
= **P69/P70** (reserved — never in any train/dev record; the
generator asserts no train/dev prompt contains "profile P69" or
"profile P70"). Holdout profiles, thresholds and question values
are disjoint from train by construction, and the
zero-prompt-overlap gate (batch order §3) enforces it
mechanically. The v30 IV/SR/TE reservations (COMM-HOLDOUT /
VIEW-HOLDOUT / CTX-HOLDOUT names, holdout value pools) are
untouched — RS records embed no instance states, so no SNMP
names appear in them at all.

Train profiles (4 rules × 15 questions = 60 records each, 360
total; at least four distinct leaves per profile):

- **P63 snmp core design standard**: (1) packetsize cap 9000;
  (2) queue-length floor 100; (3) ip dscp cap 46;
  (4) community permission must be ro.
- **P64 snmp trap discipline**: (1) trap timeout floor 30;
  (2) traps atm pvc interval cap 1800; (3) traps errdisable
  notification-rate cap 5000; (4) traps port-security trap-rate
  multiple of 10.
- **P65 snmp threshold policy**: (1) manager session-timeout
  floor 300; (2) subagent fetch count cap 80; (3) traps ospf
  max-traps cap 100; (4) view inc-exl must be included.
- **P66 snmp conservative edge**: (1) subagent cache timeout
  cap 60; (2) traps atm subif count floor 5; (3) traps ospfv3
  window-size floor 10; (4) file-transfer protocol must be scp.
- **P67 snmp relation standard**: (1) pair — traps atm pvc
  interval below traps atm pvc fail-interval; (2) ip precedence
  cap 5; (3) community permission must not be rw;
  (4) subagent datastage timeout exactly 30.
- **P68 snmp strict core**: (1) traps ospf window-size multiple
  of 5; (2) traps atm subif interval cap 1800; (3) traps ospfv3
  max-traps floor 10; (4) packetsize floor 1000.

Holdout profiles (60 records each, 120 total; generated FIRST):

- **P69 snmp reserved standard**: (1) subagent fetch count
  floor 20; (2) trap timeout cap 500; (3) view inc-exl must be
  excluded; (4) traps atm subif count multiple of 25.
- **P70 snmp holdout relation standard**: (1) ip precedence
  exactly 5; (2) pair — subagent cache timeout below subagent
  datastage timeout; (3) manager session-timeout multiple of
  1000; (4) file-transfer protocol must not be tftp.

Question values are fixed per rule in `gen_corpus_v31.py`
(boundary-hugging mixes in the v23/v25/v27/v29 style: values on
both sides of every threshold, the threshold itself repeated,
scenario numbers in the question text so repeated values still
yield distinct prompts). Profile rule texts are authored, never
templated from schema text (SCALE_DESIGN discipline).

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v31** — RS P69/P70 only, split `held_out_v31`,
   zero prompt overlap against every v1–v30 train/dev file,
   part and holdout, gated in-generator (any overlap aborts).
2. **RS SNMP** — P63–P68, prompt-deduped against ALL prior
   files + holdout-v31, splits by the v4 group-ordered quota
   (quota 24, v23/v25/v27/v29 RS precedent: 360 records →
   ~335 train / ~25 dev).
3. **Finalize** — additions assembly, manifest_v31_addendum
   with strict coverage before/after (same file-set convention
   as v30 finalize — v30 set + v31 train/dev additions),
   BUILD_V31_LOG completion, git freeze check on v1–v30 files.

Every batch: generate → prompt dedupe against ALL prior
splits/parts/holdouts → independent verification (fresh checker
per batch: `verify_v31_rs.py` re-evaluates every train/dev
verdict from prompt text; `verify_v31_holdout.py` does the same
for P69/P70 plus zero-overlap and reservation checks) →
BUILD_V31_LOG.md entry → commit, direct to main. No
"Co-Authored-By: Muse" trailer on any commit. Publishing: push
to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits for
milestones.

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

## 5. After v31

Remaining depth frontiers: IV/SR/TE/RS depth probes for AAA
(order per Avinash's 2026-12-02 clarification, Muse/Codex
judgment), each plan-first with new yangson probes per family.
Training stays held until Avinash says run it; the future run's
base model is NOT Qwen (US model, "Thinking Systems Inkling 2
Mini", name as he stated it).
