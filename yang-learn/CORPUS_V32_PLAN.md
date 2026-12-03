# Corpus v32 plan — DEPTH tranche 30 (IV + SR/TE, AAA)

Status: written 2026-12-03 BEFORE any v32 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method, in the standing order — IS-IS RS (v23), LISP IV/SR/TE (v24),
LISP RS (v25), policy IV/SR/TE (v26), policy RS (v27), crypto
IV/SR/TE (v28), crypto RS (v29), SNMP IV/SR/TE (v30), SNMP RS
(v31), then AAA. This tranche takes AAA IV/SR/TE. No Codex gate
(the board does not block generation). Corpus v1–v31 files are
FROZEN: no earlier corpus file, part, manifest, holdout or combined
train file is modified. All v32 work lands as new files:
`gen_corpus_v32.py`, `corpus/parts_v32/`,
`corpus/instances_v32/`, `corpus/train_v32_additions.jsonl`,
`corpus/dev_v32_additions.jsonl`, `corpus/holdout_v32.jsonl`,
`corpus/BUILD_V32_LOG.md`, `corpus/manifest_v32_addendum.json`,
`verify_v32_holdout.py`, `verify_v32_iv.py`, `verify_v32_srte.py`
(+ `verify_v32_common.py`).

Why depth, why AAA: PM train breadth is EXHAUSTED (v21 finalize:
0 train-eligible facts outside the reserved slices). v22–v31 added
IV/SR/TE/RS depth for IS-IS, LISP, policy, crypto and SNMP. The
standing order names AAA last. Cisco-IOS-XE-aaa IS in the scoped
library (verified 2026-12-03 in `scoped-library.json`), and 604
constrained `/native/aaa` facts are in the wide pyang supply
(`gen_corpus_v4.wide_facts`) — 386 of them carry no must/when at
all, 240 are simple non-union scalars — but no instance family
ever touched the subtree.

Real structure (from pyang facts via `gen_corpus_v4.wide_facts`,
the cached list-key map, and the yangson probes in §1, NOT
assumed): `/native/aaa` is a container in Cisco-IOS-XE-native
whose ENTIRE content is one Cisco-IOS-XE-aaa augment. In instance
JSON the `aaa` key itself is UNQUALIFIED and an empty `aaa`
container validates, but every DIRECT child of `aaa` is a
QUALIFIED member — `{"aaa": {"Cisco-IOS-XE-aaa:max-sessions":
2000}}` validates, while the unqualified child fails with
RawMemberError at `/aaa/max-sessions` and the qualified container
form (`Cisco-IOS-XE-aaa:aaa`) fails with RawMemberError too
(probed 2026-12-03, round 1). Descendants below the augment level
are unqualified (the v30 SNMP pattern, one level deeper in
effect: the augment sits at the children of `aaa`, not at `aaa`
itself). Lists used: `common-criteria` (key `policy`),
`group/server/radius` (key `name`), `group/server/tacacsplus`
(key `name`), `accounting/commands` and `authorization/commands`
(both keyed by `level` + `list-name`); the key names were read
from the cached pyang list-key map. The scoped library
(`yang-learn/scoped-library.json`, 64 modules) stays UNMODIFIED —
blocker B1 stands (BGP/RIP PM-only).

Method is v24/v26/v28/v30's, unchanged: facts ONLY from pyang
(wide load via `gen_corpus_v4.wide_facts`, run in the repo
`.venv`); verdicts ONLY from yangson against the scoped library.
Intended labels yangson disagrees with are DROPPED and reported,
never relabeled. Every batch is verified by fresh independent
checker code (`verify_v32_*.py`), not the generator's own logic.
PV is skipped (NO_RENDERER for AAA, unchanged). RS is NOT in this
tranche: AAA RS profiles need new declarative predicate design
over AAA instances; disclosed here, deferred to v33 (the
v24→v25 / v26→v27 / v28→v29 / v30→v31 pattern), not padded.

Baseline (re-verified 2026-12-03 by line count): corpus total
**80,336 train** (v1 1,047 + v2 371 + v3 2,782 + v4 5,213 + v5
22,419 + v6 19,732 + v7 3,562 + v8 3,508 + v9 3,283 + v10 2,833 +
v11 2,317 + v12 1,626 + v13 1,280 + v14 1,244 + v15 1,244 + v16
1,231 + v17 1,217 + v18 1,203 + v19 968 + v20 217 + v21 20 + v22
120 + v23 334 + v24 192 + v25 335 + v26 297 + v27 335 + v28 426 +
v29 335 + v30 310 + v31 335), dev (incl. base) 3,451, holdouts
total 3,330. Coverage after v31 (strict, v3_coverage.py):
**74,950 raw / 39,614 normalized** of 154,052 / 68,248 eligible
(goal 77,026 raw = 50%; 74,950 = 97.3% of the goal). This is a
DEPTH tranche: the AAA leaves it exercises were already
PM-evidenced in v5/v6, so raw/normalized coverage is expected to
stay ~flat — the gain is instance-family depth (IV/SR/TE) on a
previously PM-only family, reported as such.

## 1. Yangson arbitration probes (run pre-generation, 2026-12-03)

Probed with `validate_instances.py` (yangson, scoped library,
unmodified), 107 instances in three rounds. Round 1 established
the encoding: unqualified `aaa` children → RawMemberError on
every form; qualified-container `Cisco-IOS-XE-aaa:aaa` →
RawMemberError; empty `aaa` valid; qualified direct child
(`Cisco-IOS-XE-aaa:max-sessions`) valid. Rounds 2–3 used that
form (qualified direct child, unqualified descendants) and every
candidate class below arbitrated at the expected node.

GO classes (yangson verdict + error node as shown; 36 total —
24 range classes + 4 enumerations + 3 duplicate-key classes are
in the IV rotation, §3; the remaining probed-GO classes are
headroom, listed at the end):

Direct / container scalars (`/native/aaa`, qualified member;
descendants unqualified):

- `max-sessions` uint16 1024..64000: 100 / 64001 → YangTypeError
  at `max-sessions}`; 1024 / 64000 valid.
- `accounting/jitter/maximum` uint32 0..2147483: 2147484 →
  YangTypeError at `/maximum}`; 1000 valid.
- `accounting/update/periodic` uint32 1..71582: 0 → YangTypeError
  at `/periodic}`; 60 valid. (The schema path crosses the
  `update-choice` choice; choices are transparent in instances.)
- `accounting/delay-start/extended-delay` uint8 1..2: 3 →
  YangTypeError at `/extended-delay}`; 1 valid.
- `authentication/attempts/login` uint8 1..25: 26 → YangTypeError
  at `/login}`; 5 valid.
- `login/success-track-conf-time` uint8 0..24: 25 → YangTypeError
  at `/success-track-conf-time}`; 12 valid.
- `route/download/update-period` uint16 1..1440: 0 →
  YangTypeError at `/update-period}`; 60 valid.
- `server/radius/dynamic-author/port` uint16 0..65535: 65536 →
  YangTypeError at `/port}`; 3799 valid.
- `local/authentication/attempts/max-fail` uint16 1..65535: 0 →
  YangTypeError at `/max-fail}`; 5 valid.
- `memory/threshold/accounting/disable` uint8 1..15: 16 →
  YangTypeError at `/disable}`; 5 valid.
- `memory/threshold/authentication/reject` uint8 2..15: 1 →
  YangTypeError at `/reject}`; 5 valid.

Common-criteria list entries (`/native/aaa/common-criteria`,
key `policy`):

- `min-length` uint8 1..127: 0 / 128 → YangTypeError at
  `/min-length}`; 8 valid.
- `char-changes` uint8 1..127: 0 → YangTypeError at
  `/char-changes}`; 5 valid.
- `character-repetition` uint8 2..5: 6 → YangTypeError at
  `/character-repetition}`; 3 valid.
- `lower-case` uint8 0..127: 128 → YangTypeError at
  `/lower-case}`; 2 valid.
- `upper-case` uint8 0..127: 128 → YangTypeError at
  `/upper-case}`; 2 valid.
- `numeric-count` uint8 0..127: 128 → YangTypeError at
  `/numeric-count}`; 2 valid.
- `lifetime/day` uint8 0..30: 31 → YangTypeError at `/day}`;
  10 valid.
- `lifetime/hours` uint8 0..23: 24 → YangTypeError at `/hours}`;
  12 valid.

Group server lists (`/native/aaa/group/server`, entries keyed
by `name`):

- `radius/deadtime` uint16 0..1440: 1441 → YangTypeError at
  `/deadtime}`; 60 valid.
- `radius/dscp/acct` uint32 1..63: 64 → YangTypeError at
  `/acct}`; 46 valid.
- `tacacsplus/timeout` uint16 1..1000: 0 → YangTypeError at
  `/timeout}`; 30 valid.

Commands lists (keyed by `level` + `list-name`):

- `accounting/commands/level` uint8 0..15: 16 → YangTypeError at
  `/level}`; 15 valid (bare entry with both keys).
- `authorization/commands/level` uint8 0..15: 16 → YangTypeError
  at `/level}`; 15 valid.

Enumerations:

- `session-id` {common, unique}: "bogus" → YangTypeError at
  `session-id}` ("expected enumeration"); both members valid.
- `login/display` {last-failure, last-success, number-failures}:
  "bogus" → YangTypeError at `/display}`; last-failure valid.
- `group/server/tacacsplus/pick-method` {load-balanced, next,
  round-robin}: "bogus" → YangTypeError at `/pick-method}`;
  round-robin valid.
- `group/server/radius/mac-delimiter` {colon, hyphen, none,
  single-hyphen}: "bogus" → YangTypeError at `/mac-delimiter}`;
  hyphen valid.

Duplicate keys:

- duplicate `common-criteria` key: two entries with policy
  POL-A → SemanticError "non-unique-key" at `/common-criteria}`;
  distinct policies valid.
- duplicate `radius` group key: two entries named GRP-A →
  SemanticError "non-unique-key" at `/radius}`; distinct names
  valid.
- duplicate `tacacsplus` group key: two entries named GRP-A →
  SemanticError "non-unique-key" at `/tacacsplus}`; distinct
  names valid.

Probed GO but NOT in this tranche's rotation (headroom for
later tranches, disclosed not padded): common-criteria
`special-case` (0..127), `lifetime/minutes` (0..59),
`lifetime/month` (0..11), `lifetime/seconds` (0..59),
`lifetime/year` (0..99) — all arbitrated cleanly in round 3;
the IV rotation is capped at 24 range classes to keep the
tranche at the v30 scale.

NO-GO classes (probed or read, excluded — never relabeled):

- Unqualified `aaa` children (`{"aaa": {"max-sessions": ...}}`
  and every deeper unqualified form): RawMemberError — every
  state in this tranche qualifies the `Cisco-IOS-XE-aaa:` direct
  child of `aaa` and leaves descendants unqualified.
- Qualified `aaa` container (`Cisco-IOS-XE-aaa:aaa`):
  RawMemberError — `aaa` itself belongs to the native module.
- Union-typed group/cache leaves (the bulk of the 604 facts:
  `union {string, enumeration {...}}` server-group references):
  a bad value is still a valid string, so no clean invalid form
  exists; excluded at plan time.
- The 210 when-bearing and 11 must-bearing AAA facts: the task
  direction for this tranche is simple scalars with NO
  must/when; when/must contexts need sibling subtrees and stay
  out of scope.
- The rest of the aaa tree (server/radius proxy clients,
  attribute lists, authentication/authorization method lists
  with their choice nests, group server-private sublists) is
  out of this tranche's scope: not probed, not generated —
  later tranches may probe them.

## 2. Reservations (fixed BEFORE any train generation)

Holdout-v32 is generated FIRST (batch 1), from reserved material
only; train generation mechanically excludes it:

- **Names**: train common-criteria policies POL-CORE / POL-EDGE,
  train server groups GRP-CORE / GRP-EDGE, train commands
  list-names CMD-CORE / CMD-EDGE. Holdout names are POL-HOLDOUT /
  POL-HOLDOUT-KEEP (pre-existing entry in add/remove scenarios),
  GRP-HOLDOUT / GRP-HOLDOUT-KEEP, CMD-HOLDOUT — the string
  "HOLDOUT" never appears in any train/dev record (the generator
  asserts this on every train batch).
- **Value domains**: holdout IV/SR/TE use value pools disjoint
  from the train pools per class (listed in `gen_corpus_v32.py`:
  e.g. holdout max-sessions bad 64002, valid 4242; train
  max-sessions bad 100 / 64001, valid 1024 / 64000 / 2000 /
  5000). Where a range is too narrow for disjoint valid values
  (extended-delay 1..2, character-repetition 2..5), holdout
  states carry the aaa-level companion leaf `max-sessions`
  4242 (a holdout-only value) so prompts stay distinct —
  disclosed here, the v30 holdout-companion precedent.
  Disjointness is additionally enforced by the zero-prompt-overlap
  gate (prompts embed the full state).
- Holdout-v32 = IV + SR/TE on the reserved names/values only,
  split field `held_out_v32`, verified zero prompt overlap
  against every v1–v31 train/dev file, holdout-v3–v31, bench v1
  and test, in the generator AND by independent checker code,
  before it is committed.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v32** — IV + SR/TE from reserved material (§2).
2. **IV AAA** — the §1 rotation classes (24 range classes with
   matched valid controls, two rounds over the train name/value
   domains — round B bads carry a companion leaf so prompts stay
   distinct — plus the 4 enumeration and 3 duplicate-key special
   classes).
3. **SR/TE AAA** — paired state_reconstruction / typed_edit
   records over the transparent-path applier (v4 `apply_edit`
   shape with the v30 qualified-leaf fix): set max-sessions,
   set session-id, set accounting jitter maximum, set accounting
   update periodic, set authentication attempts login, set login
   display, set login success-track-conf-time, set
   common-criteria min-length, set radius deadtime, set radius
   mac-delimiter, set tacacsplus timeout, set tacacsplus
   pick-method, set route update-period, add common-criteria
   entry, remove common-criteria entry, add radius group entry,
   remove radius group entry.
4. **Finalize** — additions assembly, manifest_v32_addendum
   with strict coverage before/after (same file-set convention
   as v31 finalize — v31 set + v32 train/dev additions),
   BUILD_V32_LOG completion, git freeze check on v1–v31 files.

Every batch: generate → yangson validate (drops reported, never
relabeled) → prompt dedupe against ALL prior splits/parts/
holdouts → independent verification (fresh checker per batch) →
BUILD_V32_LOG.md entry → commit, direct to main. No
"Co-Authored-By: Muse" trailer on any commit. Publishing: push
to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits for
milestones.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: Cisco-IOS-XE-bgp / Cisco-IOS-XE-rip absent
  from the scoped yangson library → no BGP/RIP instance
  arbitration; BGP/RIP stay PM-only. Library unmodified.
- **VRF_DEF_MUST**: VRF definitions required by cross-tree must
  expressions stay out of scope, unchanged.
- **NO_RENDERER**: no deterministic CLI renderer for the new
  families → PV skipped for them, unchanged.
- Reserved holdout pools (reserved-list interface facts,
  reserved-hash facts) stay holdout-only — never reused for
  train (hard rule, not surfaced as a decision).
- Subtrees whose shapes fail during generation get a reason
  code in BUILD_V32_LOG.md and are skipped, never stalled on.

## 5. After v32

Remaining depth frontiers: RS profiles over AAA (deferred from
this tranche, the v24→v25 / v26→v27 / v28→v29 / v30→v31
pattern), the probed-GO AAA headroom classes (§1), then a fresh
methodology call (second-pass depth, cross-family compositions,
or new arbitrable ground). Training stays held until Avinash
says run it; the future run's base model is NOT Qwen (US model,
"Thinking Systems Inkling 2 Mini", name as he stated it).
