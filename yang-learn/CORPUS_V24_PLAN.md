# Corpus v24 plan — DEPTH tranche 22 (IV + SR/TE, router LISP)

Status: written 2026-12-02 BEFORE any v24 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs); when path-meaning breadth is exhausted, proceed into
IV/SR/TE/RS depth tranches by the established method — v23 took
IS-IS RS; this tranche takes LISP IV/SR/TE (the standing order:
LISP, then policy, crypto, SNMP, AAA). No Codex gate (the board
does not block generation). Corpus v1–v23 files are FROZEN: no
earlier corpus file, part, manifest, holdout or combined train
file is modified. All v24 work lands as new files:
`gen_corpus_v24.py`, `corpus/parts_v24/`,
`corpus/instances_v24/`, `corpus/train_v24_additions.jsonl`,
`corpus/dev_v24_additions.jsonl`, `corpus/holdout_v24.jsonl`,
`corpus/BUILD_V24_LOG.md`, `corpus/manifest_v24_addendum.json`,
`verify_v24_holdout.py`, `verify_v24_iv.py`, `verify_v24_srte.py`
(+ `verify_v24_common.py`).

Why depth, why LISP: PM train breadth is EXHAUSTED (v21 finalize:
0 train-eligible facts outside the reserved slices). v22 added
IV + SR/TE depth for `/native/router/isis`, v23 added IS-IS RS.
The v22 plan §5 / v23 plan §5 named LISP as the next depth
frontier. Cisco-IOS-XE-lisp IS in the scoped library (verified
2026-12-02 in `scoped-library.json`), and 1,822 LISP PM records
were emitted in v6 — but no instance family ever touched the
subtree.

Real structure (from pyang facts + the module, NOT assumed):
`/native/router` carries TWO forms from Cisco-IOS-XE-lisp — the
presence CONTAINER `Cisco-IOS-XE-lisp:lisp`
(`config-router-lisp-grouping`, presence "true") and the LIST
`Cisco-IOS-XE-lisp:lisp-list` (`config-router-lisp-list-grouping`,
key `lisp`, uint16 1..65520), both using
`config-lisp-main-grouping`. This tranche uses the container form
for IV/SR/TE (the v22 IS-IS precedent: container form, sibling
list form noted, not mixed), plus the lisp-list key range as one
IV class and one add-entry SR/TE template (with a pre-existing
entry in-state, so the transparent-path applier resolves the
qualified member name). The scoped library
(`yang-learn/scoped-library.json`, 64 modules) stays UNMODIFIED —
blocker B1 stands (BGP/RIP PM-only).

Method is v22's, unchanged: facts ONLY from pyang (wide load via
`gen_corpus_v4.wide_facts`, run in the repo `.venv`); verdicts
ONLY from yangson against the scoped library. Intended labels
yangson disagrees with are DROPPED and reported, never relabeled.
Every batch is verified by fresh independent checker code
(`verify_v24_*.py`), not the generator's own logic. PV is skipped
(NO_RENDERER for LISP, unchanged). RS is NOT in this tranche:
LISP RS profiles need new declarative predicate design over LISP
instances; disclosed here, deferred to a later tranche (the v22
pattern: IS-IS RS was deferred to v23), not padded.

Baseline (re-verified 2026-12-02 by line count): corpus total
**77,771 train** (v1 1,047 + v2 371 + v3 2,782 + v4 5,213 + v5
22,419 + v6 19,732 + v7 3,562 + v8 3,508 + v9 3,283 + v10 2,833 +
v11 2,317 + v12 1,626 + v13 1,280 + v14 1,244 + v15 1,244 + v16
1,231 + v17 1,217 + v18 1,203 + v19 968 + v20 217 + v21 20 + v22
120 + v23 334), dev (incl. base) 3,255, holdouts total 2,455.
Coverage after v23 (strict, v3_coverage.py): **74,934 raw /
39,598 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 74,934 = 97.3% of the goal). This is a DEPTH tranche: the
LISP leaves it exercises were already PM-evidenced in v5/v6, so
raw/normalized coverage is expected to stay flat — the gain is
instance-family depth (IV/SR/TE) on a previously PM-only family,
reported as such.

## 1. Yangson arbitration probes (run pre-generation, 2026-12-02)

Probed with `validate_instances.py` (yangson, scoped library,
unmodified), 55 instances. Every probed class behaved exactly as
intended — LISP is arbitrable. Base forms: empty presence
container valid; lisp-list entry valid.

GO classes (yangson verdict + error node as shown):

- `lisp-list` key `lisp` uint16 1..65520: 0 / 65521 →
  YangTypeError at `/lisp}`; 1 / 65520 valid.
- `control-packet/mtu` uint32 304..10000: 303 / 10001 →
  YangTypeError at `/mtu}`; 304 / 10000 valid.
- `ddt/cache-limit` uint32 1..100000: 0 / 100001 →
  YangTypeError at `/cache-limit}`; 1 valid.
- `domain-id` uint32 1..4294967038: 0 / 4294967039 →
  YangTypeError at `/domain-id}`; 1 valid.
- `multihoming-id` uint16 1..65535: 0 / 65536 → YangTypeError
  at `/multihoming-id}`; 65535 valid.
- `other-xtr-probe/period` uint16 5..900: 4 / 901 →
  YangTypeError at `/period}`; 5 valid.
- `publication-delete-timer` uint16 3..1440: 2 / 1441 →
  YangTypeError at `/publication-delete-timer}`; 1440 valid.
- `map-server/site-registration/warning-threshold` uint8
  1..100: 0 / 101 → YangTypeError at `/warning-threshold}`;
  100 valid.
- `ipv4/path-mtu-discovery/max` uint16 68..65535: 67 / 65536 →
  YangTypeError at `/max}`; 68 valid.
- `instance-container/instance-list` key `instance-id` uint32
  0..16777214: 16777215 → YangTypeError at `/instance-id}`;
  16777214 valid.
- `locator-set/ip-address/priority-and-weight/decrement` int16
  -255..-1 (with track-peers present): 0 → YangTypeError at
  `/decrement}`; -5 with track-peers valid.
- `service/ipv4/encapsulation` enumeration {lisp, vxlan}:
  "gre" → YangTypeError at `/encapsulation}` ("expected
  enumeration"); lisp / vxlan valid.
- `site/allow-locator-default-etr/address-family` enumeration
  {ipv4, ipv6}: "ipv5" → YangTypeError at `/address-family}`;
  ipv4 valid.
- `locator-down/address` union {ipv4-address, ipv6-address}:
  "999.1.1.1" → RawTypeError at `/address}` ("expected union
  value"); "10.1.1.1" valid. (RawTypeError is an accepted
  rejection class per REJECTION4.)
- `prefix-list/ipv4-prefix/prefix` inet:ipv4-prefix pattern:
  "10.0.0.0/33" / "999.0.0.0/24" → YangTypeError at `/prefix}`;
  "10.0.0.0/24" valid.
- `remote-locator-set/ipv4-address/address` inet:ipv4-address
  pattern: "999.1.1.1" → YangTypeError at `/address}`;
  "10.2.2.2" valid.
- `ddt/root` union {ipv4-address, ipv6-address}: "999.1.1.1" →
  RawTypeError at `/root}`; "10.3.3.3" valid.
- `extranet` provider/subscriber musts: eid-record-provider
  instance-id 7 AND eid-record-subscriber instance-id 7 in the
  same extranet → SemanticError must-violation at the provider
  `/instance-id}` ("Provider EID group cannot be same as other
  subscriber EID group"); 7 vs 8 valid.
- `map-server/session/passive-open` (must: names an existing
  locator-set): "NOPE" with no such locator-set → SemanticError
  at `/passive-open}`; the name of a configured locator-set
  valid.
- `service/ipv4/first-packet-petr/remote-locator-set` (must:
  names an existing remote-locator-set): "NOPE" → SemanticError
  at `/remote-locator-set}`; a configured name valid.
- `priority-and-weight/decrement` when-gate
  (`boolean(../track-peers)`): decrement -5 with NO track-peers
  → SchemaError "config member-not-allowed: decrement" at
  `/priority-and-weight}`; with track-peers valid.

NO-GO classes: none — every probed class arbitrated as intended,
so nothing probed is excluded. (SemanticError / SchemaError /
RawTypeError are accepted rejection classes per the v4 precedent
— REJECTION4 — when the detail cites the expected node; the
arbiter is still yangson.)

## 2. Reservations (fixed BEFORE any train generation)

Holdout-v24 is generated FIRST (batch 1), from reserved material
only; train generation mechanically excludes it:

- **Names**: train locator-sets LS-CORE / LS-EDGE, remote
  locator-sets RLS-CORE / RLS-EDGE, prefix-list PL-CORE, site
  S-CORE, extranet EXT-CORE. Holdout names are LS-HOLDOUT,
  RLS-HOLDOUT, PL-HOLDOUT, S-HOLDOUT, EXT-HOLDOUT — the string
  "HOLDOUT" never appears in any train/dev record (the generator
  asserts this on every train batch).
- **Instance ids / addresses**: train instance-container ids
  {100, 200, 300, 400, 0, 16777214}, extranet ids {7, 8, 11,
  12}, site instance-id {1, 2}, RLOC addresses 10.2.2.x, locator
  IPs 10.10.0.1. Holdout: instance-container id 4242 (the
  generator also asserts "4242" never appears in a train/dev
  record), extranet ids {77, 78}, site instance-id 99, addresses
  10.99.0.x (asserted likewise), lisp-list ids train {1000,
  2000, 3000, 4000} + pre-existing 999 vs holdout {4242} +
  pre-existing 8888.
- **Value domains**: holdout IV/SR/TE use value pools disjoint
  from the train pools per class (listed in
  `gen_corpus_v24.py`: e.g. holdout mtu bad 200 / valid 500,
  9000; train mtu bad 303 / 10001, valid 304 / 10000 / 1500 /
  1400). Disjointness is additionally enforced by the
  zero-prompt-overlap gate (prompts embed the full state).
- Holdout-v24 = IV + SR/TE on the reserved names/ids/values
  only, split field `held_out_v24`, verified zero prompt
  overlap against every v1–v23 train/dev file, holdout-v3–v23,
  bench v1 and test, in the generator AND by independent
  checker code, before it is committed.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v24** — IV + SR/TE from reserved material (§2).
2. **IV LISP** — the §1 classes, each with matched valid
   controls, two rounds over the train name/value domains
   (round B range bads carry a domain-id companion so prompts
   stay distinct).
3. **SR/TE LISP** — paired state_reconstruction / typed_edit
   records over the transparent-path applier (v4 `apply_edit`
   as the apply-check): set control-packet mtu, set ddt
   cache-limit, set domain-id, add other-xtr-probe period, set
   publication-delete-timer, add locator-set entry, remove
   locator-set entry, add remote-locator-set entry, set service
   ipv4 encapsulation, add instance-list entry, unset
   domain-id, set map-server passive-open (locator-set present),
   add lisp-list entry (pre-existing entry in-state).
4. **Finalize** — additions assembly, manifest_v24_addendum
   with strict coverage before/after (same file-set convention
   as v23 finalize — v23 set + v24 train/dev additions),
   BUILD_V24_LOG completion, git freeze check on v1–v23 files.

Every batch: generate → yangson validate (drops reported, never
relabeled) → prompt dedupe against ALL prior splits/parts/
holdouts → independent verification (fresh checker per batch) →
BUILD_V24_LOG.md entry → commit, direct to main. No
"Co-Authored-By: Muse" trailer on any commit. Publishing: push
to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche (it failed an execution-risk check in the v23
run — the v23/v24 log rows there stay pending). Hugging Face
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
  code in BUILD_V24_LOG.md and are skipped, never stalled on.

## 5. After v24

Remaining depth frontiers: RS profiles over LISP (deferred from
this tranche), then IV/SR/TE/RS depth probes for policy, crypto,
SNMP, AAA (order per Avinash's 2026-12-02 clarification,
Muse/Codex judgment), each plan-first with new yangson probes
per family. Training stays held until Avinash says run it; the
future run's base model is NOT Qwen (US model, "Thinking
Systems Inkling 2 Mini", name as he stated it).
