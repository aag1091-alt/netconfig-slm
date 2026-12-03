# Corpus v37 plan — DEPTH tranche 35 (IV + SR/TE, crypto rest-of-tree)

Status: written 2026-12-03 BEFORE any v37 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. v22–v36 completed the first full IV/SR/TE/RS depth pass over
the standing family order (IS-IS, LISP, policy, crypto, SNMP, AAA)
plus the AAA second subtree; the AAA tree is mined out on the
current probe map. This tranche takes the ground the v28 plan (§1)
explicitly left un-probed — "the rest of the crypto tree
(ipsec/isakmp profiles, pki, gdoi, ssl, dynamic-map, map) is out of
this tranche's scope: not probed, not generated" — and the v36
build log named first among the remaining frontiers ("the crypto
rest-of-tree named in v28 §1"). No Codex gate (the board does not
block generation). Corpus v1–v36 files are FROZEN: no earlier
corpus file, part, manifest, holdout or combined train file is
modified. All v37 work lands as new files:
`gen_corpus_v37.py`, `corpus/parts_v37/`,
`corpus/instances_v37/`, `corpus/train_v37_additions.jsonl`,
`corpus/dev_v37_additions.jsonl`, `corpus/holdout_v37.jsonl`,
`corpus/BUILD_V37_LOG.md`, `corpus/manifest_v37_addendum.json`,
`verify_v37_holdout.py`, `verify_v37_iv.py`, `verify_v37_srte.py`
(+ `verify_v37_common.py`).

Why this ground: PM train breadth is EXHAUSTED (v21 finalize:
0 train-eligible facts outside the reserved slices). v28/v29 gave
IV/SR/TE/RS depth to three crypto subtrees only (`call`, `ikev2`,
`ikev2/authorization`); the rest of `/native/crypto` — 618 wide
pyang facts — never had an instance family. Every candidate class
below is a pyang fact (wide load via `gen_corpus_v4.wide_facts`)
with a simple range / enumeration / pattern type and NO must/when
on the leaf, probed with yangson before this plan's GO list was
written (§1). The scoped library (`yang-learn/scoped-library.json`,
64 modules) stays UNMODIFIED — blocker B1 stands (BGP/RIP PM-only).

Encoding is v28's, unchanged: `/native/crypto` is an unqualified
container in Cisco-IOS-XE-native, augmented by
Cisco-IOS-XE-crypto; its children are QUALIFIED members — e.g.
`{"crypto": {"Cisco-IOS-XE-crypto:ipsec": {...}}}` validates, while
unqualified children fail with RawMemberError. Descendants below
that level are unqualified. uint64 leaves use the RFC 7951 JSON
STRING form everywhere (v28 §1 lesson). Lists used (keys read from
the cached pyang list-key map): `ipsec/profile` (key `name`),
`isakmp/policy` (key `number`), `isakmp/client/configuration/group`
(key `name`), `isakmp/profile` (key `name`), `dynamic-map` (keys
`name` + `sequence`), `ssl/ssl-authorization/policy` (key `name`),
`ssl/ssl-profile` (key `name`), `pki/server` (key `name`),
`pki/trustpoint` (key `id`), `pki/token/token-name` (key `name`),
`gdoi/group` (key `name`), `map/ipv6/map-seq/map` (keys `name` +
`seq`).

Method is v24/v26/v28/v30/v32/v35's, unchanged: facts ONLY from
pyang (wide load via `gen_corpus_v4.wide_facts`, run in the repo
`.venv`); verdicts ONLY from yangson against the scoped library.
Intended labels yangson disagrees with are DROPPED and reported,
never relabeled. Every batch is verified by fresh independent
checker code (`verify_v37_*.py`), not the generator's own logic.
PV is skipped (NO_RENDERER for crypto, unchanged). RS is NOT in
this tranche: crypto rest-of-tree RS profiles are deferred to v38
(the v28→v29 pattern), not padded.

Baseline (verified 2026-12-03 by line count): corpus total
**81,768 train** (v1 1,047 + v2 371 + v3 2,782 + v4 5,213 + v5
22,419 + v6 19,732 + v7 3,562 + v8 3,508 + v9 3,283 + v10 2,833 +
v11 2,317 + v12 1,626 + v13 1,280 + v14 1,244 + v15 1,244 + v16
1,231 + v17 1,217 + v18 1,203 + v19 968 + v20 217 + v21 20 + v22
120 + v23 334 + v24 192 + v25 335 + v26 297 + v27 335 + v28 426 +
v29 335 + v30 310 + v31 335 + v32 330 + v33 335 + v34 114 + v35
318 + v36 335), dev (incl. base) 3,575, holdouts total 3,780.
Coverage after v36 (strict, v3_coverage.py): **74,956 raw /
39,620 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 74,956 = 97.3% of the goal). This is a DEPTH tranche: the
crypto leaves it exercises were already PM-evidenced in v5/v6, so
raw/normalized coverage is expected to stay ~flat — the gain is
instance-family depth (IV/SR/TE) on previously PM-only crypto
subtrees, reported as such.

## 1. Yangson arbitration probes (run pre-generation, 2026-12-03)

Probed with `validate_instances.py` (yangson, scoped library,
unmodified), 277 instances in two rounds (255 single-leaf states +
22 duplicate-key states), encoding as above. Every bad value below
rejected with a YangTypeError at the shown node ("not in range" for
ranges, "expected enumeration" for enumerations, the
inet:ipv4-address pattern for patterns) and every valid value
accepted, unless the class is listed NO-GO. The probed GO pool is
much larger than the rotation (99 single-leaf classes + 10
duplicate-key classes arbitrated cleanly); the rotation below
takes 30 range classes + 16 enum/pattern special classes + 10
duplicate-key classes spanning all seven named subtrees, and the
remaining probed-GO classes are disclosed headroom for later
tranches (listed at the end of this section), not padded in here.

GO classes IN THE ROTATION (yangson verdict + error node):

ipsec top level (`/native/crypto/ipsec`):

- `optional/retry` uint32 60..86400: 59 / 86401 → YangTypeError
  at `/retry}`; 60 / 3600 valid.
- `security-association/idle-time` uint32 60..86400: 59 / 86401
  → YangTypeError at `/idle-time}`; 3600 valid.
- `security-association/lifetime/seconds` uint64 120..86400
  (JSON string form): "119" / "86401" → YangTypeError at
  `/seconds}`; "3600" valid.
- `df-bit` enumeration {clear, copy, set}: "bogus" →
  YangTypeError at `/df-bit}` ("expected enumeration"); clear
  valid. (special class)
- `fragmentation` enumeration {after-encryption,
  before-encryption}: "bogus" → YangTypeError at
  `/fragmentation}`; before-encryption valid. (special class)

ipsec profile (`/native/crypto/ipsec/profile`, list key `name`):

- `set/security-policy/limit` uint32 0..50000: 50001 →
  YangTypeError at `/limit}`; 1000 valid.
- `set/reverse-route/distance` uint8 1..255: 0 / 256 →
  YangTypeError at `/distance}`; 100 valid.
- duplicate `name` key: two entries named alike →
  SemanticError "non-unique-key" at `/profile}`; distinct names
  valid. (special class)

isakmp top level (`/native/crypto/isakmp`):

- `keepalive/number` uint16 10..3600: 9 / 3601 → YangTypeError
  at `/number}`; 60 valid.
- `diagnose/error` uint16 0..1000: 1001 → YangTypeError at
  `/error}`; 5 valid. (probed GO; headroom — not in rotation)

isakmp policy (`/native/crypto/isakmp/policy`, list key
`number`):

- `lifetime` uint32 60..86400: 59 / 86401 → YangTypeError at
  `/lifetime}`; 3600 valid.
- `hash` enumeration {md5, sha, sha256, sha384, sha512}:
  "bogus" → YangTypeError at `/hash}`; sha256 valid. (special)
- `group` enumeration {1, 2, 5, 14, 15, 16, 19, 20, 21, 24}
  (JSON string form): "3" → YangTypeError at `/group}`; "14"
  valid. (special class)
- `authentication` enumeration {pre-share, rsa-encr, rsa-sig}:
  "bogus" → YangTypeError at `/authentication}`; pre-share
  valid. (special class)
- duplicate `number` key: two entries numbered 10 →
  SemanticError "non-unique-key" at `/policy}`; distinct
  numbers valid. (special class)

isakmp client configuration group
(`/native/crypto/isakmp/client/configuration/group`, key `name`):

- `dhcp/timeout` uint8 4..30: 3 / 31 → YangTypeError at
  `/timeout}`; 10 valid.
- `max-users` uint32 1..5000: 0 / 5001 → YangTypeError at
  `/max-users}`; 100 valid.
- `dns/primary` inet:ipv4-address pattern: "999.1.1.1" →
  YangTypeError at `/primary}` (pattern); "10.1.1.1" valid.
  (special class)
- `netmask` inet:ipv4-address pattern: "999.255.255.0" →
  YangTypeError at `/netmask}` (pattern); "255.255.255.0"
  valid. (special class)
- duplicate `name` key: SemanticError "non-unique-key" at
  `/group}`; distinct names valid. (special class)

isakmp profile (`/native/crypto/isakmp/profile`, key `name`):

- `qos-group` uint16 1..1023: 0 / 1024 → YangTypeError at
  `/qos-group}`; 100 valid.
- duplicate `name` key: SemanticError "non-unique-key" at
  `/profile}`; distinct names valid. (special class)

dynamic-map (`/native/crypto/dynamic-map`, keys `name` +
`sequence`):

- `sequence` (the list key itself) uint16 1..65535: 0 / 65536 →
  YangTypeError at `/sequence}`; 10 valid.
- `set/reverse-route/distance` uint8 1..255: 0 / 256 →
  YangTypeError at `/distance}`; 100 valid.
- `set/security-association/idle-time` (transparent:
  `idle-time-container/idle-time`) uint32 60..86400: 59 /
  86401 → YangTypeError at `/idle-time}`; 3600 valid.
- `set/security-association/lifetime/seconds` uint64
  120..2592000 (string form): "119" / "2592001" → YangTypeError
  at `/seconds}`; "3600" valid.
- `set/ip/direction` enumeration {in, out}: "bogus" →
  YangTypeError at `/direction}`; in valid. (special class)
- `set/pfs/group` enumeration {group1, group2, group5, group14,
  group15, group16, group19, group20, group21, group24}:
  "bogus" → YangTypeError at `/group}`; group14 valid.
  (special class)
- `set/security-association/dfbit` enumeration {clear, copy,
  set}: "bogus" → YangTypeError at `/dfbit}`; set valid.
  (special class)
- duplicate (`name`, `sequence`) key pair: SemanticError
  "non-unique-key" at `/dynamic-map}`; distinct pairs valid.
  (special class)

ssl (`/native/crypto/ssl`):

- `diagnose/error` uint16 1..1000: 0 / 1001 → YangTypeError at
  `/error}`; 5 valid.
- `ssl-authorization/policy` (list key `name`)
  `dpd-interval/client` uint16 5..3600: 4 / 3601 → YangTypeError
  at `/client}`; 60 valid.
- `ssl-authorization/policy` `keepalive` uint32 10..600: 9 /
  601 → YangTypeError at `/keepalive}`; 60 valid.
- `ssl-authorization/policy` `mtu` uint32 576..1406: 575 /
  1407 → YangTypeError at `/mtu}`; 1000 valid.
- `ssl-authorization/policy` `timeout/session` uint32
  1..1209600: 0 / 1209601 → YangTypeError at `/session}`; 3600
  valid.
- `ssl-authorization/policy` `dns/primary-address`
  inet:ipv4-address pattern: "999.1.1.1" → YangTypeError at
  `/primary-address}` (pattern); "10.1.1.1" valid. (special)
- `ssl-authorization/policy` `module` enumeration {gina, dart}:
  "bogus" → YangTypeError at `/module}`; gina valid. (special)
- duplicate ssl-authorization `name` key: SemanticError
  "non-unique-key" at `/policy}`; distinct names valid.
  (special class)
- `ssl-profile` (list key `name`) `max-users` uint16 1..10000:
  0 / 10001 → YangTypeError at `/max-users}`; 100 valid.
- duplicate ssl-profile `name` key: SemanticError
  "non-unique-key" at `/ssl-profile}`; distinct names valid.
  (special class)

pki (`/native/crypto/pki`):

- `server` (list key `name`) `lifetime/days` uint16 0..7305:
  7306 → YangTypeError at `/days}`; 365 valid.
- `server` `hash` enumeration {md5, sha1, sha256, sha384,
  sha512}: "bogus" → YangTypeError at `/hash}`; sha256 valid.
  (special class)
- `crl/cache/size` uint32 0..131072: 131073 → YangTypeError at
  `/size}`; 1024 valid.
- `trustpoint` (list key `id`) `enrollment/retry/count` uint8
  1..100: 0 / 101 → YangTypeError at `/count}`; 3 valid.
- `trustpoint` `http-proxy/port` uint16 1..10000: 0 / 10001 →
  YangTypeError at `/port}`; 8080 valid.
- `trustpoint` `hash` enumeration {md5, sha1, sha256, sha384,
  sha512}: "bogus" → YangTypeError at `/hash}`; sha256 valid.
  (special class)
- duplicate trustpoint `id` key: SemanticError "non-unique-key"
  at `/trustpoint}`; distinct ids valid. (special class)
- `token/token-name` (list key `name`) `removal/timeout` uint16
  0..480: 481 → YangTypeError at `/timeout}`; 60 valid.

gdoi group (`/native/crypto/gdoi/group`, list key `name`):

- `client/recovery-check/interval` uint16 100..1000: 99 / 1001
  → YangTypeError at `/interval}`; 500 valid.
- `server/local/rekey/lifetime/seconds` uint64 300..2592000
  (string form): "299" / "2592001" → YangTypeError at
  `/seconds}`; "3600" valid.
- `server/local/redundancy/protocol/pdu` uint32 1..65000: 0 /
  65001 → YangTypeError at `/pdu}`; 100 valid.
- `server/local/sa/d3p/window/msec` uint32 1000..100000: 999 /
  100001 → YangTypeError at `/msec}`; 5000 valid.
- `identity/address/ipv4` inet:ipv4-address pattern:
  "999.1.1.1" → YangTypeError at `/ipv4}` (pattern);
  "10.1.1.1" valid. (special class)
- `client/transport-encrypt-key` enumeration {group-key,
  pair-wise-key}: "bogus" → YangTypeError at
  `/transport-encrypt-key}`; group-key valid. (special class)
- duplicate `name` key: SemanticError "non-unique-key" at
  `/group}`; distinct names valid. (special class)

map (`/native/crypto/map/ipv6/map-seq/map`, keys `name` +
`seq`; transparent path of the `name-ipv6/ipv6-case` raw fact):

- `seq` (the second list key) uint32 1..65535: 0 / 65536 →
  YangTypeError at `/seq}`; 10 valid.
- duplicate (`name`, `seq`) key pair: SemanticError
  "non-unique-key" at `/map}`; distinct pairs valid. (special
  class)

Probed-GO headroom (arbitrated cleanly, NOT in the v37
rotation; available to later tranches): ipsec sa dummy
pps/seconds, ipsec profile sa idle / lifetime-seconds / dummy
pps/seconds / pfs group / dfbit, ipsec ipv4-deny /
nat-transparency / sa ecn / sa replay window-size enumerations,
isakmp keepalive retry-number, nat keepalive, xauth timeout,
identity enumeration, isakmp group max-logins / route-metric /
configuration version, isakmp profile keepalive number /
virtual-template number, dynamic-map sa dummy pps/seconds /
lifetime days / ecn, ssl-auth dpd server / ipv6 prefix /
rekey time / timeout idle / timeout disconnect / netmask,
ssl-profile virtual-template, pki server lifetime hours/minutes
/ auto-rollover days/hours / database level, pki crl retries
interval/number, trustpoint retry period / enrollment proxy
port / crl delete-after / crl extend, gdoi track / identifier
value / identifier range lowest+highest / rekey days / rekey
retransmit / replay time window-size / local address ipv4.

NO-GO classes (probed or read, excluded — never relabeled):

- `pki/server` duplicate-key class: two entries named alike DO
  reject with "non-unique-key", but two DISTINCT server entries
  reject with SemanticError "too-many-elements" — the `server`
  list is max-elements 1, so no valid distinct-key control
  exists; the class is excluded (the server range/enum classes
  above use single entries and are unaffected).
- `crypto-map` subtree (`/native/crypto/crypto-map`): no simple
  range/enum/pattern leaf with no must/when exists in the wide
  pyang supply (every candidate is union-typed or
  must/when-bearing) — the subtree yields no GO classes and is
  skipped, not padded.
- Union-typed leaves as arbitrated VALUES (e.g. dynamic-map /
  map `set/peer/address`, `match/address`, ipsec profile
  reverse-route `gateway`, lifetime `kilobytes` unions): a bad
  value is still a valid string/number member, so no clean
  invalid form exists; excluded at plan time.
- Unqualified crypto children (`{"crypto": {"ipsec": ...}}`):
  RawMemberError — every state in this tranche qualifies the
  `Cisco-IOS-XE-crypto:` child names (v28 §1, unchanged).
- uint64 leaves in INTEGER form: yangson rejects every integer
  uint64 (RawTypeError "expected uint64 value") — string form
  only (v28 §1, unchanged).
- All must/when-bearing rest-of-tree facts: excluded at plan
  time — every §1 class was confirmed must/when-free on the
  leaf in the pyang facts before probing (ancestor choice/case
  segments are transparent and were resolved via the facts'
  transparent paths).

## 2. Reservations (fixed BEFORE any train generation)

Holdout-v37 is generated FIRST (batch 1), from reserved material
only; train generation mechanically excludes it:

- **Names**: train ipsec profiles IPSEC-CORE / IPSEC-EDGE,
  isakmp policies numbered 10 / 20, isakmp groups IKEGRP-CORE /
  IKEGRP-EDGE, isakmp profiles ISAPROF-CORE / ISAPROF-EDGE,
  dynamic-maps DMAP-CORE / DMAP-EDGE (sequences 10 / 20),
  ssl-authorization policies SSLAUTH-CORE / SSLAUTH-EDGE,
  ssl-profiles SSLPROF-CORE / SSLPROF-EDGE, pki servers
  PKISRV-CORE / PKISRV-EDGE, trustpoints TP-CORE / TP-EDGE,
  pki tokens TOKEN-CORE / TOKEN-EDGE, gdoi groups GDOI-CORE /
  GDOI-EDGE, maps MAP-CORE / MAP-EDGE (seqs 10 / 20). Holdout
  names are the same stems with -HOLDOUT (policies numbered 99,
  dynamic-map sequence 99, map seq 99) plus -HOLDOUT-KEEP
  pre-existing entries in add/remove scenarios — the string
  "HOLDOUT" never appears in any train/dev record (the
  generator asserts this on every train batch).
- **Value domains**: holdout IV/SR/TE use value pools disjoint
  from the train pools per class (listed in `gen_corpus_v37.py`:
  e.g. holdout ipsec retry bad 86402, valid 4242; train bad
  59 / 86401, valid 60 / 86400 / 3600 / 7200; holdout
  lifetime-seconds bad "100", valid "424242"; train bad "119" /
  "86401", valid "120" / "86400" / "3600" / "7200").
  Disjointness is additionally enforced by the zero-prompt-overlap
  gate (prompts embed the full state).
- Holdout-v37 = IV + SR/TE on the reserved names/values only,
  split field `held_out_v37`, verified zero prompt overlap
  against every v1–v36 train/dev file, holdout-v3–v36, bench v1
  and test, in the generator AND by independent checker code,
  before it is committed.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v37** — IV + SR/TE from reserved material (§2).
2. **IV crypto rest-of-tree** — the §1 rotation classes (30
   range classes × 8: two rounds over the train name/value
   domains — round B bads carry a companion leaf so prompts
   stay distinct — with matched valid controls, + 16
   enum/pattern special classes × 4 + 10 duplicate-key special
   classes × 4).
3. **SR/TE crypto rest-of-tree** — paired
   state_reconstruction / typed_edit records over the v4
   transparent-path applier (`apply_edit` as the apply-check):
   set ipsec retry, set ipsec sa idle-time, set ipsec sa
   lifetime seconds, set ipsec profile limit, set ipsec profile
   reverse-route distance, set isakmp keepalive number, set
   isakmp policy lifetime, set isakmp group dhcp timeout, set
   isakmp group max-users, set isakmp profile qos-group, set
   dynamic-map reverse-route distance, set dynamic-map sa
   idle-time, set dynamic-map sa lifetime seconds, set
   ssl-authorization dpd client, set ssl-authorization
   keepalive, set ssl-authorization mtu, set ssl-profile
   max-users, set pki server lifetime days, set trustpoint
   retry count, set gdoi recovery interval, set gdoi rekey
   seconds, set map reverse-route distance, add ipsec profile
   entry, remove ipsec profile entry, add dynamic-map entry,
   remove dynamic-map entry — 26 templates × 4 variants ×
   SR/TE pair.
4. **Finalize** — additions assembly, manifest_v37_addendum
   with strict coverage before/after (same file-set convention
   as v36 finalize — v36 set + v37 train/dev additions),
   BUILD_V37_LOG completion, git freeze check on v1–v36 files.

Every batch: generate → yangson validate (drops reported, never
relabeled) → prompt dedupe against ALL prior splits/parts/
holdouts → independent verification (fresh checker per batch) →
BUILD_V37_LOG.md entry → commit, direct to main. No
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
  code in BUILD_V37_LOG.md and are skipped, never stalled on.

## 5. After v37

Remaining depth frontiers: RS profiles over the crypto
rest-of-tree (deferred from this tranche, the v28→v29 pattern),
the probed-GO headroom classes of §1 (second-pass depth in this
same tree), cross-family compositions, or new arbitrable ground
in other families' un-probed subtrees. Training stays held until
Avinash says run it; the future run's base model is NOT Qwen
(US model, "Thinking Systems Inkling 2 Mini", name as he stated
it).
