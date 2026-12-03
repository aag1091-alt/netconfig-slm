# Corpus v41 plan — DEPTH tranche 39 (IV + SR/TE, SNMP rest-of-tree)

Status: written 2026-12-03 BEFORE any v41 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. v22–v40 completed the first full IV/SR/TE/RS depth pass over
the standing family order (IS-IS, LISP, policy, crypto, SNMP, AAA),
the AAA second subtree, and both crypto second passes (rest-of-tree
+ headroom). This tranche takes the ground the v30 plan (§1,
NO-GO/last bullet) explicitly left un-probed — "the rest of the
snmp-server tree (host / host-config lists, group, user, engineID
remote host lists, source-interface / trap-source interface
choices, community access-list-name union) is out of this
tranche's scope: not probed, not generated — later tranches may
probe them" — and the v40 build log named first among the remaining
frontiers ("the SNMP rest-of-tree named in v30 §1"). No Codex gate
(the board does not block generation). Corpus v1–v40 files are
FROZEN: no earlier corpus file, part, manifest, holdout or combined
train file is modified. All v41 work lands as new files:
`gen_corpus_v41.py`, `corpus/parts_v41/`,
`corpus/instances_v41/`, `corpus/train_v41_additions.jsonl`,
`corpus/dev_v41_additions.jsonl`, `corpus/holdout_v41.jsonl`,
`corpus/BUILD_V41_LOG.md`, `corpus/manifest_v41_addendum.json`,
`verify_v41_holdout.py`, `verify_v41_iv.py`, `verify_v41_srte.py`
(+ `verify_v41_common.py`).

Why this ground: PM train breadth is EXHAUSTED (v21 finalize:
0 train-eligible facts outside the reserved slices). v30/v31 gave
IV/SR/TE/RS depth to the snmp-server scalars, traps ranges, four
lists (community-config, view, context, file-transfer) and
engineID/local only; the rest of `/native/snmp-server` — 165 wide
pyang facts in total for the subtree — never had an instance
family beyond those classes. Every candidate class below is a
pyang fact (wide load via `gen_corpus_v4.wide_facts`) with a
simple range / enumeration / pattern / length type and NO
must/when on the leaf, probed with yangson before this plan's GO
list was written (§1). The scoped library
(`yang-learn/scoped-library.json`, 64 modules) stays UNMODIFIED —
blocker B1 stands (BGP/RIP PM-only).

Encoding is v30's, unchanged: `/native/snmp-server` children are
QUALIFIED `Cisco-IOS-XE-snmp:` members — e.g.
`{"snmp-server": {"Cisco-IOS-XE-snmp:group": [...]}}` validates,
while unqualified children fail with RawMemberError; descendants
below the augment level are unqualified. Numeric enumerations
(encryption {0, 6, 7}, aes algorithm {128, 192, 256}, sha-2
{256, 384, 512}, host version member "3") arbitrate ONLY in JSON
STRING form (v30 §1 lesson). Traps paths carry the literal
`enable/enable-choice` container segments. Lists used (keys read
from the cached pyang list-key map): `group` (key `id`),
`group/v3/security-level-list-config` (key `security-level`),
`group/v3/security-level-list-context` (keys `security-level` +
`context`), `group/v3/security-level-list` (key
`security-level`), `host-config/ip-community` (keys `ip-address`
+ `community-or-user`), `host-config/ip-community-port` (keys
`ip-address` + `community-or-user` + `udp-port`),
`engineID/remote-conf/host-list` (key `ip-address`),
`engineID/remote-conf/host-udp-list` (key `ip-address`) with its
nested `udp-port` list (key `port-number`), `user/names` (keys
`username` + `grpname`). Two schema traps found in the module
source and respected by every state below: the user
`v3/auth-config` (and `v3/encrypted/auth-config`) `password`
leaf is MANDATORY — every auth-config state carries one; the
priv-config `aes` container's `algorithm` and `password` leaves
are likewise mandatory — every aes state carries both.

Method is v30/v37's, unchanged: facts ONLY from pyang (wide load
via `gen_corpus_v4.wide_facts`, run in the repo `.venv`); verdicts
ONLY from yangson against the scoped library. Intended labels
yangson disagrees with are DROPPED and reported, never relabeled.
Every batch is verified by fresh independent checker code
(`verify_v41_*.py`), not the generator's own logic. PV is skipped
(NO_RENDERER for SNMP, unchanged). RS is NOT in this tranche:
SNMP rest-of-tree RS profiles are deferred to a later tranche
(the v30→v31 pattern), not padded.

Baseline (verified 2026-12-03 by line count): corpus total
**83,482 train** (v40 finalize), dev (incl. base) 3,673, holdouts
total 4,340. Coverage after v40 (strict, v3_coverage.py):
**74,970 raw / 39,634 normalized** of 154,052 / 68,248 eligible
(goal 77,026 raw = 50%; 74,970 = 97.3% of the goal). This is a
DEPTH tranche: the SNMP leaves it exercises were already
PM-evidenced in v5/v6, so raw/normalized coverage is expected to
stay ~flat — the gain is instance-family depth (IV/SR/TE) on
previously PM-only SNMP subtrees, reported as such.

## 1. Yangson arbitration probes (run pre-generation, 2026-12-03)

Probed with `validate_instances.py` (yangson, scoped library,
unmodified), 102 instances in one round: 96 arbitrated exactly as
intended (every bad value rejected with a YangTypeError at the
shown node — "not in range" / "expected enumeration" / pattern /
"invalid length" — every valid value accepted, every duplicate
key rejected with SemanticError "non-unique-key"); the 6 traps
bgp-suboptions probes failed as a class and are NO-GO below.
The rotation takes 18 range classes + 22 enum/pattern/length
special classes + 8 duplicate-key special classes.

GO range classes (yangson verdict + error node as shown):

group (`/native/snmp-server/group`, list key `id`; the `v3`
container is the security-model choice's case container):

- `v3/security-level-list-config/access-config/standard-acl`
  uint32 1..99: 0 / 100 → YangTypeError at `/standard-acl}`;
  50 valid (entry keyed by `security-level`).
- `v3/security-level-list-context/access-config/standard-acl`
  uint32 1..99: 0 → YangTypeError at `/standard-acl}`; 50 valid
  (entry keyed by `security-level` + `context`).
- `v3/security-level-list/access-config/standard-acl` uint32
  1..99: 0 → YangTypeError at `/standard-acl}`; 50 valid.

user (`/native/snmp-server/user/names`, keys `username` +
`grpname`; auth-config states carry the mandatory `password`):

- `v3/auth-config/access-config/standard-acl` uint32 1..99:
  0 → YangTypeError at `/standard-acl}`; 50 valid.
- `v3/auth-config/priv-config/aes/access-config/standard-acl`
  uint32 1..99: 100 → YangTypeError at `/standard-acl}`; 50
  valid (aes states carry mandatory `algorithm` + `password`).
- `v3/encrypted/auth-config/access-config/standard-acl` uint32
  1..99: 0 → YangTypeError at `/standard-acl}`; 50 valid.
- `v3/encrypted/access-config/standard-acl` uint32 1..99: 0 →
  YangTypeError at `/standard-acl}`; 50 valid.
- `v3/encrypted/auth-config/priv-config/aes/access-config/
  standard-acl` uint32 1..99: 0 → YangTypeError at
  `/standard-acl}`; 50 valid.

source-interface / trap-source (interface choice leaves directly
under `informs` / `traps` / the trap-source container):

- `source-interface/informs/Loopback` uint32 0..2147483647:
  2147483648 → YangTypeError at `/Loopback}`; 5 valid.
- `source-interface/informs/MFR` uint32 0..2147483647:
  2147483648 → YangTypeError at `/MFR}`; 7 valid.
- `source-interface/informs/CEM-ACR` uint8 0..255: 256 →
  YangTypeError at `/CEM-ACR}`; 7 valid.
- `source-interface/traps/Loopback` uint32 0..2147483647:
  2147483648 → YangTypeError at `/Loopback}`; 5 valid.
- `source-interface/traps/MFR` uint32 0..2147483647: 2147483648
  → YangTypeError at `/MFR}`; 7 valid.
- `source-interface/traps/CEM-ACR` uint8 0..255: 256 →
  YangTypeError at `/CEM-ACR}`; 7 valid.
- `trap-source/Loopback` uint32 0..2147483647: 2147483648 →
  YangTypeError at `/Loopback}`; 5 valid.
- `trap-source/MFR` uint32 0..2147483647: 2147483648 →
  YangTypeError at `/MFR}`; 7 valid.
- `trap-source/CEM-ACR` uint8 0..255: 256 → YangTypeError at
  `/CEM-ACR}`; 7 valid.
- `trap-source/Vlan` uint16 1..4094: 0 / 4095 → YangTypeError
  at `/Vlan}`; 100 valid.

GO enum / pattern / length special classes:

- `engineID/remote-conf/host-list/engine-id` string pattern
  [0-9a-fA-F]* + length 10..64: "ZZZZZZZZZZZZ" → YangTypeError
  at `/engine-id}` (pattern); "abcd" → YangTypeError at
  `/engine-id}` ("invalid length"); a 22-char hex string valid
  (entry keyed by `ip-address`).
- `engineID/remote-conf/host-udp-list/udp-port/engine-id`
  string pattern + length 10..64: "ZZZZZZZZZZZZ" → YangTypeError
  at `/engine-id}`; hex valid (nested entry keyed by
  `port-number` under the `ip-address`-keyed host entry).
- group `security-level-list-config/security-level` (the list
  KEY itself) enumeration {auth, noauth, priv}: "bogus" →
  YangTypeError at `/security-level}`; "priv" valid.
- group `security-level-list-config/match` enumeration {exact,
  prefix}: "bogus" → YangTypeError at `/match}`; both valid.
- group `security-level-list-context/match` enumeration
  {exact, prefix}: "bogus" → YangTypeError at `/match}`; valid.
- group `security-level-list/match-node` enumeration {exact,
  prefix}: "bogus" → YangTypeError at `/match-node}`; valid.
- host-config `ip-community/version` enumeration {1, 2c, 3}:
  "bogus" → YangTypeError at `/version}`; "2c" / "3" valid.
- host-config `ip-community/security-level` enumeration {auth,
  noauth, priv}: "bogus" → YangTypeError at `/security-level}`;
  "priv" valid.
- host-config `ip-community/encryption` enumeration {0, 6, 7}
  (STRING form): "5" → YangTypeError at `/encryption}`; "6"
  valid.
- host-config `ip-community-port/version` enumeration
  {1, 2c, 3}: "bogus" → YangTypeError at `/version}`; "3"
  valid (entry also keyed by `udp-port`).
- host-config `ip-community-port/security-level` enumeration
  {auth, noauth, priv}: "bogus" → YangTypeError at
  `/security-level}`; valid.
- host-config `ip-community-port/encryption` enumeration
  {0, 6, 7} (STRING form): "5" → YangTypeError at
  `/encryption}`; "7" valid.
- user `v3/auth-config/algorithm` enumeration {md5, sha}:
  "bogus" → YangTypeError at `/algorithm}`; "sha" valid.
- user `v3/auth-config/sha-2` enumeration {256, 384, 512}
  (STRING form): "999" → YangTypeError at `/sha-2}`; "256"
  valid.
- user `v3/auth-config/priv-config/aes/algorithm` enumeration
  {128, 192, 256} (STRING form): "999" → YangTypeError at
  `/algorithm}`; "128" valid.
- user `v3/encrypted/auth-config/algorithm` enumeration
  {md5, sha}: "bogus" → YangTypeError at `/algorithm}`; valid.
- user `v3/encrypted/auth-config/sha-2` enumeration
  {256, 384, 512} (STRING form): "999" → YangTypeError at
  `/sha-2}`; "384" valid.
- user `v3/encrypted/auth-config/priv-config/aes/algorithm`
  enumeration {128, 192, 256} (STRING form): "999" →
  YangTypeError at `/algorithm}`; "256" valid.
- `source-interface/informs/CEM` string pattern
  '([0-9]/){2}[0-9]{2}': "bogus" → YangTypeError at `/CEM}`
  (pattern); "0/1/23" valid.
- `source-interface/traps/CEM` string pattern (same): "bogus"
  → YangTypeError at `/CEM}`; "0/1/23" valid.
- `trap-source/CEM` string pattern (same): "bogus" →
  YangTypeError at `/CEM}`; "0/1/23" valid.
- user `names/username` string length 1..32: a 33-char username
  → YangTypeError at `/username}` ("invalid length"); 32 chars
  valid (the `grpname` key leaf shares the type; the username
  class stands for both).

GO duplicate-key special classes (SemanticError
"non-unique-key" at the shown list node; distinct keys valid):

- `engineID/remote-conf/host-list` key `ip-address`: two
  entries addressed 10.1.1.1 → at `/host-list}`.
- `engineID/remote-conf/host-udp-list` key `ip-address`: two
  entries addressed 10.1.1.1 → at `/host-udp-list}`.
- `engineID/remote-conf/host-udp-list/udp-port` key
  `port-number`: two ports numbered 162 in one host entry →
  at `/udp-port}`.
- `group` key `id`: two groups id GRP-A → at `/group}`.
- group `security-level-list-config` key `security-level`:
  two "priv" entries in one group → at
  `/security-level-list-config}`.
- group `security-level-list-context` keys `security-level` +
  `context`: two (priv, CTX-A) entries → at
  `/security-level-list-context}`.
- host-config `ip-community` keys `ip-address` +
  `community-or-user`: two (10.1.1.1, COMM-A) entries → at
  `/ip-community}`.
- `user/names` keys `username` + `grpname`: two (USER-A,
  GRP-A) entries → at `/names}`.

NO-GO classes (probed or read, excluded — never relabeled):

- Traps `bgp/state-changes/suboptions`, `bgp-v2/state-changes/
  suboptions`, `bgp-v2/cbgp2/state-changes/suboptions`
  (leaf-list enumerations, obsolete): all 6 probes failed —
  `traps/bgp` is an EMPTY leaf in the traps grouping, so both
  the intended-valid leaf-list state and the bad state reject
  with RawTypeError "expected empty value" at `/bgp}`, and
  `bgp-v2` is not a traps member at all (RawMemberError). The
  v30 NO-GO on this shape is confirmed and stands; the
  suboptions facts have no arbitrable instance form here.
- `engineID/remote-conf/host-vrf-list` and
  `host-udp-vrf-list` subtrees: their nested `vrf/vrf-name` key
  leaf carries the VRF_DEF_MUST must ("/ios:native/ios:vrf/
  ios:definition[...] or /ios:native/ios:ip/ios:vrf[...]" —
  "VRF must be created 1st, deleted last"); a valid control
  would need a full VRF definition subtree, out of scope;
  excluded (their `engine-id` leaves are must-free but
  unreachable without the must-bearing key sibling).
- host-config `ip-vrf-community` / `ip-vrf-community-port`
  lists: the `vrf` KEY leaf carries the same VRF_DEF_MUST
  must; excluded for the same reason.
- Union-typed leaves as arbitrated values: host /
  host-config `ip-address` (ios-types:host-type union),
  community-config `access-list-name` (std-acl union),
  file-transfer `access-group`, the remote lists' `ip-address`
  keys, `tftp-server-list`: a bad value is still a valid
  string/number member, so no clean invalid form exists;
  excluded at plan time. (The `ip-address` leaves still appear
  as list KEYS with valid values — only their own arbitration
  is excluded.)
- Plain unconstrained leaves (group `read` / `write` /
  `notify` strings, host-config sibling leaves with no
  range/enum/pattern/length): no clean invalid form; excluded.
- Boolean / empty leaves (dbal/cache, subagent flags, traps
  enable leaves): no range/enum arbitration in the IV method;
  excluded, as in every prior tranche.
- Unqualified snmp-server children: RawMemberError — every
  state in this tranche qualifies the `Cisco-IOS-XE-snmp:`
  top-level member (v30 §1, unchanged).
- Numeric enumerations in INTEGER form: yangson rejects every
  integer (RawTypeError "expected enumeration value") — string
  form only (v30 §1, unchanged).
- All must/when-bearing rest-of-tree facts (allow/vrf,
  frame-relay traps subif classes with `when`, the ospf/ospfv3
  traps `empty` leaves under must-bearing containers):
  excluded at plan time — every §1 class was confirmed
  must/when-free on the leaf in the pyang facts before probing.

## 2. Reservations (fixed BEFORE any train generation)

Holdout-v41 is generated FIRST (batch 1), from reserved material
only; train generation mechanically excludes it:

- **Names / addresses**: train groups GRP-CORE / GRP-EDGE,
  train users USER-CORE / USER-EDGE (grpname GRP-CORE /
  GRP-EDGE), train host communities COMM-CORE / COMM-EDGE,
  train host addresses 10.1.1.1 / 10.1.1.2, train contexts
  CTX-CORE / CTX-EDGE, train engine hex strings from the train
  pool. Holdout names are GRP-HOLDOUT / USER-HOLDOUT /
  COMM-HOLDOUT / CTX-HOLDOUT (plus -HOLDOUT-KEEP pre-existing
  entries in add/remove scenarios), holdout host address
  10.99.0.1 — the string "HOLDOUT" never appears in any
  train/dev record (the generator asserts this on every train
  batch).
- **Value domains**: holdout IV/SR/TE use value pools disjoint
  from the train pools per class (listed in
  `gen_corpus_v41.py`: e.g. holdout standard-acl bad 101,
  valid 42; train bad 0 / 100, valid 1 / 99 / 50 / 25; holdout
  Loopback bad 2147483649, valid 4242; train bad 2147483648 /
  3000000000, valid 0 / 2147483647 / 5 / 7; holdout engine-id
  bad "GGGGGGGGGGGG", valid "800000090300aabbccdd"; train bad
  pattern "ZZZZZZZZZZZZ", bad length "abcd", valid hex strings
  from the train pool). Disjointness is additionally enforced
  by the zero-prompt-overlap gate (prompts embed the full
  state).
- Holdout-v41 = IV + SR/TE on the reserved names/values only,
  split field `held_out_v41`, verified zero prompt overlap
  against every v1–v40 train/dev file, holdout-v3–v40, bench v1
  and test, in the generator AND by independent checker code,
  before it is committed.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v41** — IV + SR/TE from reserved material (§2).
2. **IV SNMP rest-of-tree** — the §1 rotation classes (18
   range classes × 8: two rounds over the train name/value
   domains — round B bads carry a companion leaf so prompts
   stay distinct — with matched valid controls, + 22
   enum/pattern/length special classes × 4 + 8 duplicate-key
   special classes × 4).
3. **SR/TE SNMP rest-of-tree** — paired
   state_reconstruction / typed_edit records over the
   transparent-path applier (apply-check): set remote
   host-list engine-id, set remote host-udp-list engine-id,
   set group config match, set group config standard-acl, set
   group context match, set group list match-node, set
   host-config version, set host-config security-level, set
   host-config encryption, set host-config-port version, set
   user auth algorithm, set user auth sha-2, set user auth
   standard-acl, set user aes algorithm, set source-interface
   informs Loopback, set source-interface traps CEM-ACR, set
   trap-source Vlan, set trap-source Loopback, add
   host-config entry, remove host-config entry, add user
   entry, remove user entry — 22 templates × 4 variants ×
   SR/TE pair.
4. **Finalize** — additions assembly, manifest_v41_addendum
   with strict coverage before/after (same file-set convention
   as v40 finalize — v40 set + v41 train/dev additions),
   BUILD_V41_LOG completion, git freeze check on v1–v40 files.

Every batch: generate → yangson validate (drops reported, never
relabeled) → prompt dedupe against ALL prior splits/parts/
holdouts → independent verification (fresh checker per batch) →
BUILD_V41_LOG.md entry → commit, direct to main. No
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
  expressions (static routes; snmp-server allow/vrf; here also
  the remote host-vrf lists and host-config ip-vrf lists) stay
  out of scope, unchanged.
- **NO_RENDERER**: no deterministic CLI renderer for the new
  families → PV skipped for them, unchanged.
- Reserved holdout pools (reserved-list interface facts,
  reserved-hash facts) stay holdout-only — never reused for
  train (hard rule, not surfaced as a decision).
- Subtrees whose shapes fail during generation get a reason
  code in BUILD_V41_LOG.md and are skipped, never stalled on.

## 5. After v41

Remaining depth frontiers: RS profiles over the SNMP
rest-of-tree (deferred from this tranche, the v30→v31 pattern),
cross-family compositions, or new arbitrable ground in other
families' un-probed subtrees. Training stays held until Avinash
says run it; the future run's base model is NOT Qwen (US model,
"Thinking Systems Inkling 2 Mini", name as he stated it).
