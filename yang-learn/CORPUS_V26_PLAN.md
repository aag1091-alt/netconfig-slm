# Corpus v26 plan — DEPTH tranche 24 (IV + SR/TE, policy)

Status: written 2026-12-02 BEFORE any v26 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method, in the standing order — IS-IS RS (v23), LISP IV/SR/TE (v24),
LISP RS (v25), then policy, crypto, SNMP, AAA. This tranche takes
policy IV/SR/TE. No Codex gate (the board does not block generation).
Corpus v1–v25 files are FROZEN: no earlier corpus file, part,
manifest, holdout or combined train file is modified. All v26 work
lands as new files: `gen_corpus_v26.py`, `corpus/parts_v26/`,
`corpus/instances_v26/`, `corpus/train_v26_additions.jsonl`,
`corpus/dev_v26_additions.jsonl`, `corpus/holdout_v26.jsonl`,
`corpus/BUILD_V26_LOG.md`, `corpus/manifest_v26_addendum.json`,
`verify_v26_holdout.py`, `verify_v26_iv.py`, `verify_v26_srte.py`
(+ `verify_v26_common.py`).

Why depth, why policy: PM train breadth is EXHAUSTED (v21 finalize:
0 train-eligible facts outside the reserved slices). v22–v25 added
IV/SR/TE/RS depth for IS-IS and LISP. The standing order names policy
next. Cisco-IOS-XE-policy IS in the scoped library (verified
2026-12-02 in `scoped-library.json`, revision 2026-08-01), and LISP-
scale PM records were emitted for the policy subtree in v5/v6 — but
no instance family ever touched it.

Real structure (from pyang facts via `gen_corpus_v4.wide_facts` and
the module source, NOT assumed): `/native/policy` is an empty
container in Cisco-IOS-XE-native, augmented by Cisco-IOS-XE-policy
(`config-class-map-grouping` + `config-policy-map-grouping`). In
instance JSON the two lists are qualified members of the unqualified
`policy` container: `Cisco-IOS-XE-policy:class-map` (list, key
`name`, string length 1..205) and `Cisco-IOS-XE-policy:policy-map`
(list, key `name`, plain string). Class-map entries carry a
MANDATORY `prematch` leaf (enumeration {match-all, match-any,
match-none}) — every class-map state in this tranche includes it.
Policy-map entries carry a `class` list (key `name`), whose entries
carry an `action-list` list (key `action-type`, typedef
policy-action-type); the per-action parameter leaves live under
choice/case segments in the full schema path (e.g. bandwidth bits is
`/native/policy/policy-map/class/action-list/action-param/
bandwidth-case/bandwidth/bits`) while instance data and edits use
the transparent path (`.../action-list/bandwidth/bits`). The scoped
library (`yang-learn/scoped-library.json`, 64 modules) stays
UNMODIFIED — blocker B1 stands (BGP/RIP PM-only).

Method is v24's, unchanged: facts ONLY from pyang (wide load via
`gen_corpus_v4.wide_facts`, run in the repo `.venv`); verdicts ONLY
from yangson against the scoped library. Intended labels yangson
disagrees with are DROPPED and reported, never relabeled. Every
batch is verified by fresh independent checker code
(`verify_v26_*.py`), not the generator's own logic. PV is skipped
(NO_RENDERER for policy, unchanged). RS is NOT in this tranche:
policy RS profiles need new declarative predicate design over policy
instances; disclosed here, deferred to v27 (the v24→v25 pattern:
LISP IV/SR/TE in v24, LISP RS in v25), not padded.

Baseline (re-verified 2026-12-02 by line count): corpus total
**78,298 train** (v1 1,047 + v2 371 + v3 2,782 + v4 5,213 + v5
22,419 + v6 19,732 + v7 3,562 + v8 3,508 + v9 3,283 + v10 2,833 +
v11 2,317 + v12 1,626 + v13 1,280 + v14 1,244 + v15 1,244 + v16
1,231 + v17 1,217 + v18 1,203 + v19 968 + v20 217 + v21 20 + v22
120 + v23 334 + v24 192 + v25 335), dev (incl. base) 3,306,
holdouts total 2,644. Coverage after v25 (strict, v3_coverage.py):
**74,936 raw / 39,600 normalized** of 154,052 / 68,248 eligible
(goal 77,026 raw = 50%; 74,936 = 97.3% of the goal). This is a
DEPTH tranche: the policy leaves it exercises were already
PM-evidenced in v5/v6, so raw/normalized coverage is expected to
stay ~flat — the gain is instance-family depth (IV/SR/TE) on a
previously PM-only family, reported as such.

## 1. Yangson arbitration probes (run pre-generation, 2026-12-02)

Probed with `validate_instances.py` (yangson, scoped library,
unmodified), 98 instances in three rounds. Base forms: a class-map
entry with name + prematch valid; a policy-map entry with name
valid; a policy-map class entry with no class-map configured valid
(the class name carries no leafref). Deviations in the scoped
library DO narrow base ranges — the transparent-path fact supply
already reflects them (e.g. bandwidth bits transp range is
100..40000000, not the module's 1..100000000; probed boundaries
100 / 40000000 valid, 99 / 40000001 rejected).

GO classes (yangson verdict + error node as shown):

Class-map (`/native/policy/class-map`, entry always carries
prematch unless the class is the prematch class itself):

- `prematch` mandatory: entry with no prematch → SchemaError
  "missing-data: expected 'prematch'" at the entry; with prematch
  valid.
- `prematch` enumeration {match-all, match-any, match-none}:
  "match-some" → YangTypeError at `/prematch}`; match-any valid.
- `type` enumeration {access-control, appnav, control, inspect,
  multicast-flows, stack, traffic, site-manager, ngsw-qos}:
  "bogus" → YangTypeError at `/type}`; traffic valid.
- `protocol` enumeration {aol, edonkey, fasttrack, gnutella,
  http, imap, kazaa2, msnmsgr, pop3, smtp, sunrpc, ymsgr}: "ftp"
  → YangTypeError at `/protocol}`; http valid.
- `name` string length 1..205: 206 chars → YangTypeError at
  `/name}` ("invalid length"); 205 chars valid.
- `description` string length 1..200: 201 chars → YangTypeError
  at `/description}`; 200 chars valid.
- `match/cos` leaf-list uint8 0..7: [8] → YangTypeError at
  `/cos[`; [7] valid.
- `match/dscp` leaf-list union {uint8 0..63, dscp enum}: [64] →
  RawTypeError at `/dscp/` ("expected union value"); [46] and
  ["af11"] valid. (RawTypeError is an accepted rejection class
  per REJECTION4.)
- `match/precedence` leaf-list union {uint8 0..7, enum}: [8] →
  RawTypeError at `/precedence/`; [5] valid.
- `match/fr-dlci` leaf-list uint16 16..1007: [15] → YangTypeError
  at `/fr-dlci[`; [16] valid.
- `match/qos-group` leaf-list uint16 0..99: [100] → YangTypeError
  at `/qos-group[`; [99] valid.
- `match/traffic-class` leaf-list uint8 1..7: [0] → YangTypeError
  at `/traffic-class[`; [7] valid.
- `match/discard-class` leaf-list uint8 0..7: [8] → YangTypeError
  at `/discard-class[`; [7] valid.
- `match/access-group/index` uint32 1..2799: 0 → YangTypeError at
  `/index}`; 2799 valid.
- `match/sgt-name` leaf-list uint16 2..65519: [1] → YangTypeError
  at `/sgt-name[`; [2] valid.
- `match/service/efp` uint16 1..4000 (`service` is a LIST keyed by
  efp, not a container — probed): 0 / 4001 → YangTypeError at
  `/efp}`; 4000 valid.
- `match/eap-type` leaf-list enumeration {fast, gtc, leap, md5,
  mschapv2, peap, tls}: ["bogus"] → YangTypeError at
  `/eap-type[`; ["peap"] valid.
- `match/day` leaf-list enumeration {Daily, Fri, Mon, Sat, Sun,
  Thurs, Tue, Wed, Weekdays, Weekends}: ["Funday"] →
  YangTypeError at `/day[`; ["Mon"] valid.
- `match/ip-address-list` leaf-list inet:ipv4-address pattern:
  ["999.1.1.1"] → YangTypeError at `/ip-address-list[` (pattern);
  ["10.1.1.1"] valid.
- `match/source-address/mac` leaf-list yang:mac-address pattern:
  ["not-a-mac"] → YangTypeError at `/mac[` (pattern);
  ["00:11:22:33:44:55"] valid.
- `match/class-map` leaf-list leafref: naming an unconfigured
  class-map → SemanticError "instance-required" at
  `/class-map[`; naming a configured class-map valid.
- `match/authorizing-method-priority/equal` leaf-list uint8
  1..254: [0] / [255] → YangTypeError at `/equal[`; [100] valid.
- `match/vlan/value` leaf-list union {uint16 1..4094, string}:
  [0] / [4095] → RawTypeError at `/value/`; [100] valid.
- `match/session-type-name` leaf-list enumeration {wired,
  wireless}: ["satellite"] → YangTypeError at
  `/session-type-name[`; ["wired"] valid.
- `match/client-type-list` leaf-list enumeration {data, switch,
  video, voice}: ["hologram"] → YangTypeError at
  `/client-type-list[`; ["voice"] valid.

Policy-map (`/native/policy/policy-map`):

- `type` enumeration {access-control, appnav, inspect, control,
  epbr, packet-service, performance-monitor, service,
  service-chain, umbrella, queueing, ngsw-qos}: "bogus" →
  YangTypeError at `/type}`; queueing valid.
- `protocol` enumeration {avc, http, im, imap, p2p, pop3, smtp,
  sunrpc}: "ftp" → YangTypeError at `/protocol}`; http valid.
- `description` string length 1..200: 201 chars → YangTypeError
  at `/description}`.
- `optimized` (empty, must `../type = 'inspect'`): optimized with
  type queueing → SemanticError must-violation at `/optimized}`;
  with type inspect valid.
- `class/action-list/action-type` enumeration (typedef
  policy-action-type): "bogus" → YangTypeError at
  `/action-type}` ("expected policy-action-type(enumeration)").
- `class/action-list/bandwidth/bits` uint32 100..40000000
  (deviation-narrowed; see above): 99 / 40000001 → YangTypeError
  at `/bits}`; 100 / 40000000 valid.
- `class/action-list/bandwidth/percent` uint8 1..100: 101 →
  YangTypeError at `/percent}`; 100 valid.
- `class/action-list/priority/level` uint8 1..2: 3 →
  YangTypeError at `/level}`; 2 valid.
- `class/action-list/priority/percent` uint16 1..100: 0 / 101 →
  YangTypeError at `/percent}`; 50 valid.
- `class/action-list/priority/burst` uint32 32..2000000: 31 →
  YangTypeError at `/burst}`; 2000 valid.
- `class/action-list/fair-queue/queue-limit` uint16 1..32768:
  0 / 32769 → YangTypeError at `/queue-limit}`; 100 valid.
- `class/action-list/trust` enumeration {cos, dscp,
  ip-precedence}: "bogus" → YangTypeError at `/trust}`; dscp
  valid.
- `event/class-number/number` uint8 1..254: 0 → YangTypeError at
  `/number}`; 1 valid.
- `event/class-number/execution-type` enumeration {do-all,
  do-until-failure, do-until-success}: "do-sometimes" →
  YangTypeError at `/execution-type}`; do-all valid.

NO-GO classes (probed, excluded — never relabeled):

- `class/action-list/queue-limit/queue-limit-value` as a bare
  action: the queue-limit container carries a must requiring a
  bandwidth/shape/priority command, so value 0 surfaced a
  SemanticError must-violation at `/queue-limit}` instead of the
  range rejection at the value node. Excluded; the fair-queue
  queue-limit class above covers the same range idea in an
  arbitrable shape.
- `match/service/efp` in CONTAINER form: `service` is a list —
  the container shape is a RawTypeError ("expected array"). The
  class is generated in list form only (GO above).

## 2. Reservations (fixed BEFORE any train generation)

Holdout-v26 is generated FIRST (batch 1), from reserved material
only; train generation mechanically excludes it:

- **Names**: train class-maps CM-CORE / CM-EDGE, policy-maps
  PM-CORE / PM-EDGE (policy-map class entries also use CM-CORE /
  CM-EDGE as class names; the nested class-map leafref target is
  CM-CORE). Holdout names are CM-HOLDOUT / PM-HOLDOUT, with the
  leafref target CM-HOLDOUT-TARGET — the string "HOLDOUT" never
  appears in any train/dev record (the generator asserts this on
  every train batch).
- **Value domains**: holdout IV/SR/TE use value pools disjoint
  from the train pools per class (listed in `gen_corpus_v26.py`:
  e.g. holdout cos bad [9], valid [3]; train cos bad [8], valid
  [0, 5, 7]; holdout bandwidth bits bad 50, valid 200000 /
  300000; train bits bad 99 / 40000001, valid 100 / 40000000 /
  8000 / 16000). Disjointness is additionally enforced by the
  zero-prompt-overlap gate (prompts embed the full state).
- Holdout-v26 = IV + SR/TE on the reserved names/values only,
  split field `held_out_v26`, verified zero prompt overlap
  against every v1–v25 train/dev file, holdout-v3–v25, bench v1
  and test, in the generator AND by independent checker code,
  before it is committed.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v26** — IV + SR/TE from reserved material (§2).
2. **IV policy** — the §1 classes, each with matched valid
   controls, two rounds over the train name/value domains
   (round B bads carry a companion leaf so prompts stay
   distinct).
3. **SR/TE policy** — paired state_reconstruction / typed_edit
   records over the transparent-path applier (v4 `apply_edit`
   as the apply-check): set class-map match cos, set class-map
   match dscp, set class-map prematch, set class-map
   description, add class-map entry, remove class-map entry,
   set policy-map type, set bandwidth bits, set bandwidth
   percent, add policy-map class entry, remove policy-map class
   entry, add policy-map entry, set trust.
4. **Finalize** — additions assembly, manifest_v26_addendum
   with strict coverage before/after (same file-set convention
   as v25 finalize — v25 set + v26 train/dev additions),
   BUILD_V26_LOG completion, git freeze check on v1–v25 files.

Every batch: generate → yangson validate (drops reported, never
relabeled) → prompt dedupe against ALL prior splits/parts/
holdouts → independent verification (fresh checker per batch) →
BUILD_V26_LOG.md entry → commit, direct to main. No
"Co-Authored-By: Muse" trailer on any commit. Publishing: push
to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche (it failed an execution-risk check in the v23
run — the v23–v26 log rows there stay pending). Hugging Face
publishing still waits for milestones.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: Cisco-IOS-XE-bgp / Cisco-IOS-XE-rip absent
  from the scoped yangson library → no BGP/RIP instance
  arbitration; BGP/RIP stay PM-only. Library unmodified.
- **VRF_DEF_MUST**: VRF static routes need a full /native/vrf
  definition subtree in-state; out of scope, unchanged.
- **NO_RENDERER**: no deterministic CLI renderer for the new
  families → PV skipped for them, unchanged.
- Reserved holdout pools (reserved-list interface facts,
  reserved-hash facts) stay holdout-only — never reused for
  train (hard rule, not surfaced as a decision).
- Subtrees whose shapes fail during generation get a reason
  code in BUILD_V26_LOG.md and are skipped, never stalled on.

## 5. After v26

Remaining depth frontiers: RS profiles over policy (deferred
from this tranche, the v24→v25 pattern), then IV/SR/TE/RS depth
probes for crypto, SNMP, AAA (order per Avinash's 2026-12-02
clarification, Muse/Codex judgment), each plan-first with new
yangson probes per family. Training stays held until Avinash
says run it; the future run's base model is NOT Qwen (US model,
"Thinking Systems Inkling 2 Mini", name as he stated it).
