# Corpus v33 plan — DEPTH tranche 31 (RS, AAA profiles)

Status: written 2026-12-03 BEFORE any v33 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method, in the standing order — IS-IS RS (v23), LISP IV/SR/TE (v24),
LISP RS (v25), policy IV/SR/TE (v26), policy RS (v27), crypto
IV/SR/TE (v28), crypto RS (v29), SNMP IV/SR/TE (v30), SNMP RS
(v31), AAA IV/SR/TE (v32), then AAA RS here. No Codex gate (the
board does not block generation). Corpus v1–v32 files are FROZEN:
no earlier corpus file, part, manifest, holdout or combined train
file is modified. All v33 work lands as new files:
`gen_corpus_v33.py`, `corpus/parts_v33/`,
`corpus/train_v33_additions.jsonl`, `corpus/dev_v33_additions.jsonl`,
`corpus/holdout_v33.jsonl`, `corpus/BUILD_V33_LOG.md`,
`corpus/manifest_v33_addendum.json`, `verify_v33_rs.py`,
`verify_v33_holdout.py`, `verify_v33_common.py`.

Why RS, why AAA: PM train breadth is EXHAUSTED (v21 finalize:
0 train-eligible facts outside the reserved slices). v32 added
IV + SR/TE depth for `/native/aaa` (Cisco-IOS-XE-aaa) and
explicitly deferred RS: "AAA RS profiles need new declarative
predicate design over AAA instances" (v32 plan §3, BUILD_V32_LOG
drops summary). This tranche supplies that design, following the
v23/v25/v27/v29/v31 RS method exactly: hand-authored deployment
profiles embedded in the prompt, each rule a simple declarative
predicate over one (or two) AAA leaves, 15 questions per rule,
verdicts computed by the predicate in the generator and
re-evaluated independently by fresh checker code that parses the
rule text and the tested value(s) back out of the prompt. RS
records carry `validation: {tool: none}` — no yangson arbitration
applies to profile rules (v3–v5, v23, v25, v27, v29, v31
precedent); the base schema facts (ranges, enumerations) come
from pyang only, via `gen_corpus_v4.wide_facts`, and every rule's
source path is a real constrained fact in that supply (probed
2026-12-03, §1). Design guard from the v23 build, applied in
v25/v27/v29/v31 and here: no profile reuses the same leaf in two
of its rules (the v23 P32 rules (1)/(4) collision); every v33
profile targets at least four DISTINCT leaves (a pair rule targets
two distinct leaves and counts both).

Baseline (re-verified 2026-12-03 by line count): corpus total
**80,666 train** (v1 1,047 + v2 371 + v3 2,782 + v4 5,213 + v5
22,419 + v6 19,732 + v7 3,562 + v8 3,508 + v9 3,283 + v10 2,833 +
v11 2,317 + v12 1,626 + v13 1,280 + v14 1,244 + v15 1,244 + v16
1,231 + v17 1,217 + v18 1,203 + v19 968 + v20 217 + v21 20 + v22
120 + v23 334 + v24 192 + v25 335 + v26 297 + v27 335 + v28 426 +
v29 335 + v30 310 + v31 335 + v32 330), dev (incl. base) 3,477,
holdouts total 3,426. Coverage after v32 (strict,
v3_coverage.py): **74,955 raw / 39,619 normalized** of 154,052 /
68,248 eligible (goal 77,026 raw = 50%; 74,955 = 97.3% of the
goal). This is a DEPTH tranche over leaves already
PM/IV/SR/TE-evidenced in v5/v6/v32, so raw/normalized coverage is
expected to stay flat — the gain is RS depth on a previously
RS-uncovered family, reported as such.

## 1. Source paths (pyang facts, probed 2026-12-03)

All thirty rule-target leaves are constrained facts in the wide
pyang supply (ranges/enumerations below are the v32 §1
yangson-probed values, re-confirmed against `wide_facts`
2026-12-03 — every path present, every range identical; the five
common-criteria headroom leaves v32 left ungenerated —
special-case and lifetime minutes/month/seconds/year — were
yangson-arbitrated GO in v32 round 3 and are used here only for
special-case, lifetime minutes, lifetime month and lifetime
year):

Direct / container scalars (`/native/aaa`):

- `/native/aaa/max-sessions` — uint16 1024..64000
- `/native/aaa/session-id` — enumeration {common, unique}
- `/native/aaa/accounting/jitter/maximum` — uint32 0..2147483
- `/native/aaa/authentication/attempts/login` — uint8 1..25
- `/native/aaa/login/display` — enumeration {last-failure,
  last-success, number-failures}
- `/native/aaa/login/success-track-conf-time` — uint8 0..24
- `/native/aaa/route/download/update-period` — uint16 1..1440
- `/native/aaa/server/radius/dynamic-author/port` — uint16
  0..65535
- `/native/aaa/local/authentication/attempts/max-fail` — uint16
  1..65535
- `/native/aaa/memory/threshold/accounting/disable` — uint8
  1..15
- `/native/aaa/memory/threshold/authentication/reject` — uint8
  2..15

Common-criteria list entries (`/native/aaa/common-criteria`,
key `policy`):

- `min-length` — uint8 1..127
- `char-changes` — uint8 1..127
- `lower-case` — uint8 0..127
- `upper-case` — uint8 0..127
- `numeric-count` — uint8 0..127
- `special-case` — uint8 0..127
- `lifetime/day` — uint8 0..30
- `lifetime/hours` — uint8 0..23
- `lifetime/minutes` — uint8 0..59
- `lifetime/month` — uint8 0..11
- `lifetime/year` — uint8 0..99

Group server lists (`/native/aaa/group/server`, entries keyed
by `name`):

- `radius/deadtime` — uint16 0..1440
- `radius/dscp/acct` — uint32 1..63
- `radius/mac-delimiter` — enumeration {colon, hyphen, none,
  single-hyphen}
- `tacacsplus/timeout` — range 1..1000
- `tacacsplus/pick-method` — enumeration {load-balanced, next,
  round-robin}

Commands lists (keyed by `level` + `list-name`):

- `accounting/commands/level` — uint8 0..15
- `authorization/commands/level` — uint8 0..15

Excluded at plan time (never relabeled): the
`accounting/update/periodic` leaf (its wide-facts key crosses
the `update-choice` choice, so it has no exact short-path fact
for RS provenance — the v32 IV/SR/TE records used it via a
different provenance mechanism), the narrow leaves
`accounting/delay-start/extended-delay` (1..2) and
`common-criteria/character-repetition` (2..5) and
`lifetime/seconds` (kept as headroom), the duplicate-key
classes, and the v32 NO-GO classes (unqualified members,
union-typed group/cache leaves, all must/when facts) — all stay
excluded. The rest of the aaa tree was not probed in v32 and
stays out of scope.

Predicate vocabulary (each independently re-evaluable from the
prompt text alone, v23/v25/v27/v29/v31 verifier style): cap
("must not exceed N"), floor ("must be at least N"), multiple
("must be a multiple of N"), exactly ("must be exactly N"),
enumeration equality ("must be X"), enumeration exclusion
("must not be X"), and one pair comparison per profile at most
("X must be below Y", both values in the question). Every tested
value lies inside the leaf's base schema range/enumeration — the
profile is always the stricter constraint. Pair-rule question
nouns carry no digits (the verifier extracts both values from
the question text), so pair nouns are the short forms
("aaa common-criteria lower-case", "aaa common-criteria
upper-case", "aaa radius deadtime", "aaa tacacsplus timeout").

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence: P1–P6 bench/v1,
P7–P12 v3 train, P13/P14 v3 holdout, P15–P20 v4 train, P21/P22
v4 holdout, P23–P28 v5 train, P29/P30 v5 holdout, P31–P36 v23
train, P37/P38 v23 holdout, P39–P44 v25 train, P45/P46 v25
holdout, P47–P52 v27 train, P53/P54 v27 holdout, P55–P60 v29
train, P61/P62 v29 holdout, P63–P68 v31 train, P69/P70 v31
holdout. v33 train = **P71–P76**; v33 holdout = **P77/P78**
(reserved — never in any train/dev record; the generator asserts
no train/dev prompt contains "profile P77" or "profile P78").
Holdout profiles, thresholds and question values are disjoint
from train by construction, and the zero-prompt-overlap gate
(batch order §3) enforces it mechanically. The v32 IV/SR/TE
reservations (POL-HOLDOUT / GRP-HOLDOUT names, holdout value
pools) are untouched — RS records embed no instance states, so
no AAA names appear in them at all.

Train profiles (4 rules × 15 questions = 60 records each, 360
total; at least four distinct leaves per profile):

- **P71 aaa core design standard**: (1) max-sessions cap 20000;
  (2) common-criteria min-length floor 8; (3) radius deadtime
  cap 60; (4) session-id must be unique.
- **P72 aaa accounting discipline**: (1) accounting jitter
  maximum cap 1000; (2) authentication attempts login cap 5;
  (3) login display must be last-failure; (4) login
  success-track-conf-time floor 12.
- **P73 aaa threshold policy**: (1) route download
  update-period floor 60; (2) radius dynamic-author port floor
  1024; (3) local max-fail cap 5; (4) tacacsplus pick-method
  must be round-robin.
- **P74 aaa conservative edge**: (1) memory accounting disable
  cap 10; (2) memory authentication reject floor 5;
  (3) common-criteria char-changes floor 3; (4) radius
  mac-delimiter must be hyphen.
- **P75 aaa relation standard**: (1) pair — common-criteria
  lower-case below common-criteria upper-case; (2) common-
  criteria lifetime day cap 20; (3) tacacsplus timeout floor
  10; (4) session-id must not be common.
- **P76 aaa strict core**: (1) common-criteria lifetime hours
  multiple of 4; (2) common-criteria numeric-count floor 2;
  (3) radius dscp acct cap 46; (4) accounting commands level
  exactly 15.

Holdout profiles (60 records each, 120 total; generated FIRST):

- **P77 aaa reserved standard**: (1) common-criteria
  special-case floor 2; (2) common-criteria lifetime minutes
  cap 30; (3) authorization commands level multiple of 5;
  (4) login display must be last-success.
- **P78 aaa holdout relation standard**: (1) common-criteria
  lifetime year exactly 2; (2) pair — radius deadtime below
  tacacsplus timeout; (3) common-criteria lifetime month
  multiple of 3; (4) tacacsplus pick-method must not be next.

Question values are fixed per rule in `gen_corpus_v33.py`
(boundary-hugging mixes in the v23/v25/v27/v29/v31 style: values
on both sides of every threshold, the threshold itself repeated,
scenario numbers in the question text so repeated values still
yield distinct prompts). Profile rule texts are authored, never
templated from schema text (SCALE_DESIGN discipline).

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v33** — RS P77/P78 only, split `held_out_v33`,
   zero prompt overlap against every v1–v32 train/dev file,
   part and holdout, gated in-generator (any overlap aborts).
2. **RS AAA** — P71–P76, prompt-deduped against ALL prior
   files + holdout-v33, splits by the v4 group-ordered quota
   (quota 24, v23/v25/v27/v29/v31 RS precedent: 360 records →
   ~335 train / ~25 dev).
3. **Finalize** — additions assembly, manifest_v33_addendum
   with strict coverage before/after (same file-set convention
   as v32 finalize — v32 set + v33 train/dev additions),
   BUILD_V33_LOG completion, git freeze check on v1–v32 files.

Every batch: generate → prompt dedupe against ALL prior
splits/parts/holdouts → independent verification (fresh checker
per batch: `verify_v33_rs.py` re-evaluates every train/dev
verdict from prompt text; `verify_v33_holdout.py` does the same
for P77/P78 plus zero-overlap and reservation checks) →
BUILD_V33_LOG.md entry → commit, direct to main. No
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

## 5. After v33

With AAA RS, the first full IV/SR/TE/RS depth pass over the
standing family order (IS-IS, LISP, policy, crypto, SNMP, AAA)
is complete. Remaining frontiers need a fresh methodology call:
second-pass depth (e.g. the probed-GO AAA headroom classes and
the v32-disclosed narrow leaves), cross-family compositions, or
new arbitrable ground. Training stays held until Avinash says
run it; the future run's base model is NOT Qwen (US model,
"Thinking Systems Inkling 2 Mini", name as he stated it).
