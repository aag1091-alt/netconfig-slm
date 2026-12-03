# Corpus v28 plan — DEPTH tranche 26 (IV + SR/TE, crypto)

Status: written 2026-12-02 BEFORE any v28 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method, in the standing order — IS-IS RS (v23), LISP IV/SR/TE (v24),
LISP RS (v25), policy IV/SR/TE (v26), policy RS (v27), then crypto,
SNMP, AAA. This tranche takes crypto IV/SR/TE. No Codex gate (the
board does not block generation). Corpus v1–v27 files are FROZEN:
no earlier corpus file, part, manifest, holdout or combined train
file is modified. All v28 work lands as new files:
`gen_corpus_v28.py`, `corpus/parts_v28/`,
`corpus/instances_v28/`, `corpus/train_v28_additions.jsonl`,
`corpus/dev_v28_additions.jsonl`, `corpus/holdout_v28.jsonl`,
`corpus/BUILD_V28_LOG.md`, `corpus/manifest_v28_addendum.json`,
`verify_v28_holdout.py`, `verify_v28_iv.py`, `verify_v28_srte.py`
(+ `verify_v28_common.py`).

Why depth, why crypto: PM train breadth is EXHAUSTED (v21 finalize:
0 train-eligible facts outside the reserved slices). v22–v27 added
IV/SR/TE/RS depth for IS-IS, LISP and policy. The standing order
names crypto next. Cisco-IOS-XE-crypto IS in the scoped library
(verified 2026-12-02 in `scoped-library.json`, revision
2026-08-01), and 946 constrained crypto facts are in the wide pyang
supply (`gen_corpus_v4.wide_facts`) — but no instance family ever
touched the subtree.

Real structure (from pyang facts via `gen_corpus_v4.wide_facts` and
the module source, NOT assumed): `/native/crypto` is an unqualified
container in Cisco-IOS-XE-native, augmented by
Cisco-IOS-XE-crypto (`config-crypto-grouping`). In instance JSON
its children are QUALIFIED members — e.g.
`{"crypto": {"Cisco-IOS-XE-crypto:call": {...}}}` validates, while
unqualified children fail with RawMemberError (probed 2026-12-02).
This tranche uses three subtrees: `call` (admission limits),
`ikev2` (cluster-options, dpd-container, fragmentation, nat,
cookie-challenge, redirect, diagnose) and `ikev2/authorization`
(the `policy` LIST, key `policy-name` — plain string; the key name
was read from the module source after a guessed `name` key proved
wrong). The scoped library (`yang-learn/scoped-library.json`, 64
modules) stays UNMODIFIED — blocker B1 stands (BGP/RIP PM-only).

Method is v24/v26's, unchanged: facts ONLY from pyang (wide load
via `gen_corpus_v4.wide_facts`, run in the repo `.venv`); verdicts
ONLY from yangson against the scoped library. Intended labels
yangson disagrees with are DROPPED and reported, never relabeled.
Every batch is verified by fresh independent checker code
(`verify_v28_*.py`), not the generator's own logic. PV is skipped
(NO_RENDERER for crypto, unchanged). RS is NOT in this tranche:
crypto RS profiles need new declarative predicate design over
crypto instances; disclosed here, deferred to v29 (the v24→v25 /
v26→v27 pattern), not padded.

Baseline (re-verified 2026-12-02 by line count): corpus total
**78,930 train** (v1 1,047 + v2 371 + v3 2,782 + v4 5,213 + v5
22,419 + v6 19,732 + v7 3,562 + v8 3,508 + v9 3,283 + v10 2,833 +
v11 2,317 + v12 1,626 + v13 1,280 + v14 1,244 + v15 1,244 + v16
1,231 + v17 1,217 + v18 1,203 + v19 968 + v20 217 + v21 20 + v22
120 + v23 334 + v24 192 + v25 335 + v26 297 + v27 335), dev
(incl. base) 3,353, holdouts total 2,868. Coverage after v27
(strict, v3_coverage.py): **74,943 raw / 39,607 normalized** of
154,052 / 68,248 eligible (goal 77,026 raw = 50%; 74,943 = 97.3%
of the goal). This is a DEPTH tranche: the crypto leaves it
exercises were already PM-evidenced in v5/v6, so raw/normalized
coverage is expected to stay ~flat — the gain is instance-family
depth (IV/SR/TE) on a previously PM-only family, reported as such.

## 1. Yangson arbitration probes (run pre-generation, 2026-12-02)

Probed with `validate_instances.py` (yangson, scoped library,
unmodified), 112 instances in three rounds. Base forms: empty
`crypto` container valid; empty `ikev2` container valid; a bare
authorization policy entry (policy-name only) valid; two policy
entries with distinct names valid. One encoding lesson:
`session-lifetime` is uint64, and yangson (RFC 7951) requires
uint64 values as JSON STRINGS — the integer form is a RawTypeError
("expected uint64 value") even in range; the string form
arbitrates on range exactly like the other classes, and this
tranche uses the string form everywhere.

GO classes (yangson verdict + error node as shown):

Call admission (`/native/crypto/call/admission/limit`):

- `ike/sa` uint32 0..99999: -1 / 100000 → YangTypeError at
  `/sa}`; 100 valid.
- `ike/in-negotiation-sa` uint32 10..99999: 9 / 100000 →
  YangTypeError at `/in-negotiation-sa}`; 500 valid.
- `ipsec/sa` uint32 0..99999: 100000 → YangTypeError at `/sa}`;
  200 valid.
- `all/in-negotiation-sa` uint32 10..99999: 5 → YangTypeError
  at `/in-negotiation-sa}`; 300 valid.

IKEv2 cluster-options (`/native/crypto/ikev2/cluster-options`):

- `holdtime` uint32 100..120000: 99 / 120001 → YangTypeError at
  `/holdtime}`; 5000 valid.
- `port` uint32 1..65535: 0 / 65536 → YangTypeError at `/port}`;
  4500 valid.
- `master/overload-limit` uint8 50..99: 49 / 100 → YangTypeError
  at `/overload-limit}`; 75 valid.
- `master/weight/crypto-load` uint8 0..100: 101 → YangTypeError
  at `/crypto-load}`; 50 valid.
- `master/weight/system-load` uint8 0..100: -1 → YangTypeError
  at `/system-load}`; 50 valid.
- `primary/overload-limit` uint8 50..99: 49 → YangTypeError at
  `/overload-limit}`; 60 valid.
- `primary/weight/crypto-load` uint8 0..100: 101 → YangTypeError
  at `/crypto-load}`; 10 valid.
- `primary/weight/system-load` uint8 0..100: 101 → YangTypeError
  at `/system-load}`; 20 valid.
- `secondary/hello` uint32 100..30000: 99 / 30001 →
  YangTypeError at `/hello}`; 1000 / 30000 valid.
- `secondary/update` uint32 100..60000: 60001 → YangTypeError at
  `/update}`; 5000 valid.
- `secondary/priority` uint16 1..100: 101 → YangTypeError at
  `/priority}`; 50 valid.
- `secondary/max-session` uint32 1..100000: 0 → YangTypeError at
  `/max-session}`; 5000 valid.
- `secondary/load-normalization` uint16 1..100: 101 →
  YangTypeError at `/load-normalization}`; 50 valid.
- `slave/hello` uint32 100..30000: 30001 → YangTypeError at
  `/hello}`; 1000 valid.
- `slave/update` uint32 100..60000: 99 → YangTypeError at
  `/update}`; 5000 valid.
- `slave/priority` uint16 1..100: 0 → YangTypeError at
  `/priority}`; 1 valid.
- `slave/max-session` uint32 1..100000: 100001 → YangTypeError
  at `/max-session}`; 100000 valid.

IKEv2 misc (`/native/crypto/ikev2`):

- `cookie-challenge` uint16 0..1000: 1001 → YangTypeError at
  `/cookie-challenge}`; 100 valid.
- `dpd-container/dpd` uint16 10..3600: 9 / 3601 → YangTypeError
  at `/dpd}`; 60 valid.
- `dpd-container/dpd-query` enumeration {on-demand, periodic}:
  "bogus" → YangTypeError at `/dpd-query}` ("expected
  enumeration"); periodic valid.
- `dpd-container/retry-interval` uint8 2..60: 61 → YangTypeError
  at `/retry-interval}`; 10 valid.
- `fragmentation/mtu` uint16 68..1500: 67 / 1501 → YangTypeError
  at `/mtu}`; 1400 valid.
- `nat/keepalive` uint16 5..3600: 4 / 3601 → YangTypeError at
  `/keepalive}`; 60 valid.
- `redirect/gateway` enumeration {auth, init}: "bogus" →
  YangTypeError at `/gateway}` ("expected enumeration"); auth
  valid.
- `redirect/client/max-redirects` uint8 1..255: 0 →
  YangTypeError at `/max-redirects}`; 10 valid.
- `diagnose/error` uint16 1..1000: 1001 → YangTypeError at
  `/error}`; 5 valid.

IKEv2 authorization policy
(`/native/crypto/ikev2/authorization/policy`, list key
`policy-name`):

- `session-lifetime` uint64 120..25920000 (JSON string form):
  "119" / "25920001" → YangTypeError at `/session-lifetime}`;
  "120" / "3600" / "25920000" valid.
- `dhcp/timeout` uint8 4..30: 3 / 31 → YangTypeError at
  `/timeout}`; 10 valid.
- `ipv6/prefix` uint8 1..128: 0 / 129 → YangTypeError at
  `/prefix}`; 64 valid.
- `configuration/version` uint32 1..32767: 32768 → YangTypeError
  at `/version}`; 5 valid.
- `configuration/url` string pattern (scheme prefix list):
  "gopher://…" → YangTypeError at `/url}` (pattern);
  "https://…" valid.
- `ipsec/flow-limit` uint32 0..50000: 50001 → YangTypeError at
  `/flow-limit}`; 1000 valid.
- `mobileopt-serv/port-number` uint32 1..65535: 65536 →
  YangTypeError at `/port-number}`; 443 valid.
- `route/accept/any-option/distance` uint16 1..255: 256 →
  YangTypeError at `/distance}`; 100 valid.
- `dns/primary` inet:ipv4-address pattern: "999.1.1.1" →
  YangTypeError at `/primary}` (pattern); "10.1.1.1" valid.
- `dns/secondary` inet:ipv4-address pattern (with primary
  present): "999.1.1.2" → YangTypeError at `/secondary}`;
  "10.1.1.2" valid.
- `wins/primary` inet:ipv4-address pattern: "999.1.1.1" →
  YangTypeError at `/primary}` (pattern); valid with primary.
- `netmask` inet:ipv4-address pattern: "999.255.255.0" →
  YangTypeError at `/netmask}` (pattern); "255.255.255.0" valid.
- `ipv6/dns/primary` inet:ipv6-address pattern: "999.1.1.1" →
  YangTypeError at `/primary}` (pattern); "2001:db8::5" valid.
- `wins/secondary` when-gate (`../primary`): secondary with NO
  primary → SchemaError "config member-not-allowed: secondary"
  at `/wins}`; with primary valid.
- `ipv6/dns/secondary` when-gate (`../primary`): secondary with
  NO primary → SchemaError "config member-not-allowed:
  secondary" at `/ipv6/dns}`; with primary valid.
- duplicate `policy-name` key: two entries named POL-A →
  SemanticError "non-unique-key" at `/policy}`; distinct names
  valid.

NO-GO classes (probed or read, excluded — never relabeled):

- `session-lifetime` in INTEGER form: yangson rejects every
  integer uint64 (RawTypeError "expected uint64 value"),
  including in-range values — the class is generated in string
  form only (GO above).
- Unqualified crypto children (`{"crypto": {"call": ...}}`):
  RawMemberError — every state in this tranche qualifies the
  `Cisco-IOS-XE-crypto:` child names.
- The rest of the crypto tree (ipsec/isakmp profiles, pki, gdoi,
  ssl, dynamic-map, map) is out of this tranche's scope: not
  probed, not generated — later tranches may probe them.

## 2. Reservations (fixed BEFORE any train generation)

Holdout-v28 is generated FIRST (batch 1), from reserved material
only; train generation mechanically excludes it:

- **Names**: train authorization policies POL-CORE / POL-EDGE.
  Holdout names are POL-HOLDOUT (policy entries) and
  POL-HOLDOUT-KEEP (the pre-existing entry in add/remove
  scenarios) — the string "HOLDOUT" never appears in any
  train/dev record (the generator asserts this on every train
  batch).
- **Value domains**: holdout IV/SR/TE use value pools disjoint
  from the train pools per class (listed in `gen_corpus_v28.py`:
  e.g. holdout ike sa bad 100001, valid 4242; train ike sa bad
  -1 / 100000, valid 0 / 99999 / 100 / 5000; holdout
  session-lifetime bad "100", valid "424242"; train bad "119" /
  "25920001", valid "120" / "25920000" / "3600" / "7200").
  Disjointness is additionally enforced by the zero-prompt-overlap
  gate (prompts embed the full state).
- Holdout-v28 = IV + SR/TE on the reserved names/values only,
  split field `held_out_v28`, verified zero prompt overlap
  against every v1–v27 train/dev file, holdout-v3–v27, bench v1
  and test, in the generator AND by independent checker code,
  before it is committed.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v28** — IV + SR/TE from reserved material (§2).
2. **IV crypto** — the §1 classes, each with matched valid
   controls, two rounds over the train name/value domains
   (round B bads carry a companion leaf so prompts stay
   distinct).
3. **SR/TE crypto** — paired state_reconstruction / typed_edit
   records over the transparent-path applier (v4 `apply_edit`
   as the apply-check): set call ike sa, set cluster holdtime,
   set cluster port, set master overload-limit, set secondary
   hello, set dpd, set dpd-query, set fragmentation mtu, set
   cookie-challenge, set nat keepalive, set policy
   session-lifetime, set policy dhcp timeout, set policy ipv6
   prefix, set policy dns primary, add policy entry, remove
   policy entry, unset policy session-lifetime.
4. **Finalize** — additions assembly, manifest_v28_addendum
   with strict coverage before/after (same file-set convention
   as v27 finalize — v27 set + v28 train/dev additions),
   BUILD_V28_LOG completion, git freeze check on v1–v27 files.

Every batch: generate → yangson validate (drops reported, never
relabeled) → prompt dedupe against ALL prior splits/parts/
holdouts → independent verification (fresh checker per batch) →
BUILD_V28_LOG.md entry → commit, direct to main. No
"Co-Authored-By: Muse" trailer on any commit. Publishing: push
to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits for
milestones.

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
  code in BUILD_V28_LOG.md and are skipped, never stalled on.

## 5. After v28

Remaining depth frontiers: RS profiles over crypto (deferred
from this tranche, the v24→v25 / v26→v27 pattern), then
IV/SR/TE/RS depth probes for SNMP, AAA (order per Avinash's
2026-12-02 clarification, Muse/Codex judgment), each plan-first
with new yangson probes per family. Training stays held until
Avinash says run it; the future run's base model is NOT Qwen
(US model, "Thinking Systems Inkling 2 Mini", name as he stated
it).
