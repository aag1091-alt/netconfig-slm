# Corpus v35 plan — DEPTH tranche 33 (IV + SR/TE, AAA second subtree)

Status: written 2026-12-03 BEFORE any v35 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. v22–v34 completed the first full IV/SR/TE/RS depth pass over
the standing family order (IS-IS, LISP, policy, crypto, SNMP, AAA)
plus the second-pass AAA headroom classes (v34). This tranche takes
the AAA subtrees the v32 plan (§1) explicitly left un-probed ("the
rest of the aaa tree … not probed, not generated"): the radius
server / proxy / group server-private / cache / attribute-list
subtrees, probed fresh for this tranche (§1). No Codex gate (the
board does not block generation). Corpus v1–v34 files are FROZEN:
no earlier corpus file, part, manifest, holdout or combined train
file is modified. All v35 work lands as new files:
`gen_corpus_v35.py`, `corpus/parts_v35/`,
`corpus/instances_v35/`, `corpus/train_v35_additions.jsonl`,
`corpus/dev_v35_additions.jsonl`, `corpus/holdout_v35.jsonl`,
`corpus/BUILD_V35_LOG.md`, `corpus/manifest_v35_addendum.json`,
`verify_v35_holdout.py`, `verify_v35_iv.py`, `verify_v35_srte.py`
(+ `verify_v35_common.py`).

Why this ground: PM train breadth is EXHAUSTED (v21 finalize:
0 train-eligible facts outside the reserved slices). The v32 plan
named the un-probed AAA subtrees as later-tranche ground and the
v34 plan §5 named "new probes into un-probed subtrees — e.g. the
rest of the aaa tree" first among the remaining frontiers. Every
candidate class below is a pyang fact (wide load via
`gen_corpus_v4.wide_facts`) with a simple range type and NO
must/when, probed with yangson before this plan's GO list was
written (§1). The scoped library (`yang-learn/scoped-library.json`,
64 modules) stays UNMODIFIED — blocker B1 stands (BGP/RIP PM-only).

Encoding is v32's, unchanged: the `aaa` container key is
UNQUALIFIED; every DIRECT child of `aaa` is a QUALIFIED
`Cisco-IOS-XE-aaa:` member; descendants below that level are
unqualified. Lists used (keys read from the cached pyang list-key
map): `group/server/radius` (key `name`), `group/server/tacacsplus`
(key `name`), `group/server/radius/server-private` (key `name` —
an IP/domain union string; dotted-quad values probe cleanly),
`group/server/tacacsplus/server-private` (key `name`),
`attribute/list` (key `name`), `attribute/list/attribute/type`
(keys `attr-name` + `attr-value`; both key leaves are union-typed
but are used only as entry keys with valid members, never as
arbitrated values).

Method is v24/v26/v28/v30/v32/v34's, unchanged: facts ONLY from
pyang (wide load via `gen_corpus_v4.wide_facts`, run in the repo
`.venv`); verdicts ONLY from yangson against the scoped library.
Intended labels yangson disagrees with are DROPPED and reported,
never relabeled. Every batch is verified by fresh independent
checker code (`verify_v35_*.py`), not the generator's own logic.
PV is skipped (NO_RENDERER for AAA, unchanged). RS is NOT in this
tranche (IV/SR/TE only, the v32/v34 pattern).

Baseline (verified by line count): corpus total **81,115 train**
(v1 1,047 + v2 371 + v3 2,782 + v4 5,213 + v5 22,419 + v6 19,732 +
v7 3,562 + v8 3,508 + v9 3,283 + v10 2,833 + v11 2,317 + v12 1,626 +
v13 1,280 + v14 1,244 + v15 1,244 + v16 1,231 + v17 1,217 + v18
1,203 + v19 968 + v20 217 + v21 20 + v22 120 + v23 334 + v24 192 +
v25 335 + v26 297 + v27 335 + v28 426 + v29 335 + v30 310 + v31
335 + v32 330 + v33 335 + v34 114), dev (incl. base) 3,524,
holdouts total 3,570. Coverage after v34 (strict, v3_coverage.py):
**74,955 raw / 39,619 normalized** of 154,052 / 68,248 eligible
(goal 77,026 raw = 50%; 74,955 = 97.3% of the goal). This is a
DEPTH tranche: the leaves it exercises were already PM-evidenced
in v5/v6, so raw/normalized coverage is expected to stay ~flat —
the gain is instance-family depth (IV/SR/TE) on previously
PM-only AAA subtrees, reported as such.

## 1. Yangson arbitration probes (run pre-generation, 2026-12-03)

Probed with `validate_instances.py` (yangson, scoped library,
unmodified), 66 instances in two rounds, encoding as above. Round
1's proxy-timer instances were built WITHOUT the `timer` container
level and failed with RawMemberError at `/proxy/<leaf>` — a probe
construction error, not a schema NO-GO; round 2 rebuilt them as
`proxy/timer/…` and every class arbitrated at the expected node.

GO classes (yangson verdict + error node as shown; 20 range
classes in the IV rotation, §3, + 4 duplicate-key classes):

Radius group entries (`/native/aaa/group/server/radius`, key
`name`; descendants unqualified):

- `dscp/auth` uint32 1..63: 0 / 64 → YangTypeError at `/auth}`;
  46 valid. (Sibling of v32's probed `dscp/acct`.)
- `cache/expiry-time/expiry` uint32 0..2147483647: 2147483648 →
  YangTypeError at `/expiry}`; 3600 valid.

Tacacsplus group entries (`/native/aaa/group/server/tacacsplus`):

- `cache/expiry` uint32 0..2147483647: 2147483648 → YangTypeError
  at `/expiry}`; 3600 valid.

Radius server subtree (`/native/aaa/server/radius`):

- `dynamic-author/tls/port` uint16 0..65535: 65536 →
  YangTypeError at `/port}`; 2083 valid.
- `proxy/timer/disconnect/acct-stop` uint16 0..43200: 43201 →
  YangTypeError at `/acct-stop}`; 100 valid.
- `proxy/timer/disconnect/reauth-fail` uint16 0..43200: 43201 →
  YangTypeError at `/reauth-fail}`; 100 valid.
- `proxy/timer/ip-address` uint16 0..43200: 43201 → YangTypeError
  at `/ip-address}`; 100 valid.
- `proxy/timer/reconnect` uint16 0..43200: 43201 → YangTypeError
  at `/reconnect}`; 100 valid.
- `proxy/timer/request` uint16 0..43200: 43201 → YangTypeError at
  `/request}`; 100 valid.
- `proxy/timer/roaming` uint16 0..43200: 43201 → YangTypeError at
  `/roaming}`; 100 valid.
- `proxy/session-identifier/attribute` uint8 1..255: 0 / 256 →
  YangTypeError at `/attribute}`; 44 valid.
- `proxy/session-identifier/vsa/type` uint8 1..255: 0 →
  YangTypeError at `/type}`; 26 valid.
- `proxy/session-identifier/vsa/vendor` uint16 1..65535: 0 /
  65536 → YangTypeError at `/vendor}`; 9 valid.

Server-private list entries (key `name`, inside group entries):

- radius `server-private/acct-port` uint16 0..65534: 65535 →
  YangTypeError at `/acct-port}`; 1813 valid.
- radius `server-private/auth-port` uint16 0..65534: 65535 →
  YangTypeError at `/auth-port}`; 1812 valid.
- radius `server-private/retransmit` uint8 0..100: 101 →
  YangTypeError at `/retransmit}`; 3 valid.
- radius `server-private/timeout` uint16 1..1000: 0 / 1001 →
  YangTypeError at `/timeout}`; 5 valid.
- tacacsplus `server-private/port` uint16 1..65535: 0 / 65536 →
  YangTypeError at `/port}`; 49 valid.
- tacacsplus `server-private/timeout` uint16 1..1000: 0 →
  YangTypeError at `/timeout}`; 30 valid.

Attribute lists (`/native/aaa/attribute/list`, key `name`;
`attribute/type` entries keyed by `attr-name` + `attr-value`):

- `attribute/type/tag` uint8 1..31: 0 / 32 → YangTypeError at
  `/tag}`; 5 valid.

Duplicate keys (all SemanticError "non-unique-key" at the list
node; distinct keys valid):

- duplicate radius `server-private` name (two entries named
  10.0.0.1) at `/server-private}`; distinct names valid.
- duplicate tacacsplus `server-private` name at
  `/server-private}`; distinct names valid.
- duplicate `attribute/type` key pair (password, x) at `/type}`;
  distinct pairs valid.
- duplicate `attribute/list` name at `/list}`; distinct names
  valid.

NO-GO classes (probed or read, excluded — never relabeled):

- Unqualified `aaa` children and the qualified `aaa` container:
  RawMemberError (v32 §1, unchanged) — every state in this tranche
  qualifies the `Cisco-IOS-XE-aaa:` direct child of `aaa` and
  leaves descendants unqualified.
- Union-typed leaves as arbitrated VALUES (e.g. the
  `server-private` `name` key itself, group/cache server-group
  references): a bad value is still a valid string, so no clean
  invalid form exists; excluded at plan time. Union-typed KEY
  leaves are used only with valid members as entry keys.
- All must/when-bearing AAA facts (the task direction for this
  tranche is simple scalars with NO must/when): excluded at plan
  time — every §1 class was confirmed must/when-free in the
  pyang facts before probing.
- The proxy `client-ip` / `client-ip-mask` / `client-ip-vrf`
  subtrees (same timer/session-identifier leaves repeated under
  keyed client lists): the plain `proxy` forms above carry the
  same leaves; the client-list repetitions are not generated in
  this tranche (disclosed, not padded).

## 2. Reservations (fixed BEFORE any train generation)

Holdout-v35 is generated FIRST (batch 1), from reserved material
only; train generation mechanically excludes it:

- **Names**: train radius/tacacsplus groups GRP-CORE / GRP-EDGE,
  train attribute lists ATTR-CORE / ATTR-EDGE, train
  server-private names 10.0.0.1 / 10.0.0.3 (radius) and 10.0.0.2 /
  10.0.0.4 (tacacsplus). Holdout names are GRP-HOLDOUT /
  GRP-HOLDOUT-KEEP, ATTR-HOLDOUT / ATTR-HOLDOUT-KEEP, holdout
  server-private names 10.9.9.9 (radius) / 10.9.9.8 (tacacsplus)
  — the string "HOLDOUT" never appears in any train/dev record
  (the generator asserts this on every train batch; holdout
  server IPs are disjoint from the train pools by construction).
- **Value domains**: holdout IV/SR/TE use value pools disjoint
  from the train pools per class (listed in `gen_corpus_v35.py`:
  e.g. holdout dscp/auth bad 65, valid 42; train bad 0 / 64,
  valid 1 / 63 / 46 / 10). Every holdout IV state carries the
  holdout-only companion leaf `max-sessions` 4242 (the v32/v34
  holdout-companion precedent) so prompts stay distinct even
  where values might otherwise repeat. Disjointness is
  additionally enforced by the zero-prompt-overlap gate (prompts
  embed the full state).
- Holdout-v35 = IV + SR/TE on the reserved names/values only,
  split field `held_out_v35`, verified zero prompt overlap
  against every v1–v34 train/dev file, holdout-v3–v34, bench v1
  and test, in the generator AND by independent checker code,
  before it is committed.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v35** — IV + SR/TE from reserved material (§2):
   IV 48 (20 range classes × bad + valid, + 4 duplicate-key
   classes × invalid + valid), SR/TE 42 (21 scenarios × SR/TE
   pair, one holdout variant).
2. **IV AAA second subtree** — the §1 rotation classes (20 range
   classes × 8: two rounds over the train name/value domains —
   round B bads carry a companion leaf so prompts stay distinct —
   with matched valid controls, + 4 duplicate-key special classes
   × 4) = 176 planned.
3. **SR/TE AAA second subtree** — paired state_reconstruction /
   typed_edit records over the v32 transparent-path applier
   (keys-based list selection extended to the nested
   server-private / attribute-type lists): set dscp auth, set
   dynamic-author tls port, set proxy timer acct-stop /
   reauth-fail / ip-address / reconnect / request / roaming, set
   session-identifier attribute / vsa type / vsa vendor, set
   radius cache expiry, set tacacsplus cache expiry, set radius
   server-private acct-port / timeout, set tacacsplus
   server-private port, set attribute type tag, add radius
   server-private entry, remove radius server-private entry,
   add attribute type entry, remove attribute type entry —
   21 templates × 4 variants × SR/TE pair = 168 planned.
4. **Finalize** — additions assembly, manifest_v35_addendum with
   strict coverage before/after (same file-set convention as v34
   finalize — v34 set + v35 train/dev additions), BUILD_V35_LOG
   completion, git freeze check on v1–v34 files.

Every batch: generate → yangson validate (drops reported, never
relabeled) → prompt dedupe against ALL prior splits/parts/
holdouts → independent verification (fresh checker per batch) →
BUILD_V35_LOG.md entry → commit, direct to main. No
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
  code in BUILD_V35_LOG.md and are skipped, never stalled on.

## 5. After v35

With v35, the AAA tree's arbitrable range ground is close to
mined out on the current probe map (remaining: the proxy
client-list repetitions of the same leaves, method-list choice
nests, and must/when ground — all excluded by the standing
method). Remaining frontiers need a fresh methodology call:
second-pass depth in earlier families, cross-family compositions,
or new arbitrable ground in other families' un-probed subtrees.
Training stays held until Avinash says run it; the future run's
base model is NOT Qwen (US model, "Thinking Systems Inkling 2
Mini", name as he stated it).
