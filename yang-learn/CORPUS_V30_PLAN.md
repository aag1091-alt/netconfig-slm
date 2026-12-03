# Corpus v30 plan — DEPTH tranche 28 (IV + SR/TE, SNMP)

Status: written 2026-12-03 BEFORE any v30 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method, in the standing order — IS-IS RS (v23), LISP IV/SR/TE (v24),
LISP RS (v25), policy IV/SR/TE (v26), policy RS (v27), crypto
IV/SR/TE (v28), crypto RS (v29), then SNMP, AAA. This tranche takes
SNMP IV/SR/TE. No Codex gate (the board does not block generation).
Corpus v1–v29 files are FROZEN: no earlier corpus file, part,
manifest, holdout or combined train file is modified. All v30 work
lands as new files: `gen_corpus_v30.py`, `corpus/parts_v30/`,
`corpus/instances_v30/`, `corpus/train_v30_additions.jsonl`,
`corpus/dev_v30_additions.jsonl`, `corpus/holdout_v30.jsonl`,
`corpus/BUILD_V30_LOG.md`, `corpus/manifest_v30_addendum.json`,
`verify_v30_holdout.py`, `verify_v30_iv.py`, `verify_v30_srte.py`
(+ `verify_v30_common.py`).

Why depth, why SNMP: PM train breadth is EXHAUSTED (v21 finalize:
0 train-eligible facts outside the reserved slices). v22–v29 added
IV/SR/TE/RS depth for IS-IS, LISP, policy and crypto. The standing
order names SNMP next. Cisco-IOS-XE-snmp IS in the scoped library
(verified 2026-12-03 in `scoped-library.json`), and 165
`/native/snmp-server` facts are in the wide pyang supply
(`gen_corpus_v4.wide_facts`) — but no instance family ever touched
the subtree.

Real structure (from pyang facts via `gen_corpus_v4.wide_facts` and
the module source, NOT assumed): `/native/snmp-server` is a native
container augmented by Cisco-IOS-XE-snmp
(`config-snmp-server-grouping`). In instance JSON its children are
QUALIFIED members — e.g.
`{"snmp-server": {"Cisco-IOS-XE-snmp:packetsize": 1000}}`
validates, while unqualified children fail with RawMemberError
(probed 2026-12-03). Descendants below the augment level are
unqualified. Two traps-subtree containers are NOT snmp members:
`ospf-config` / `ospfv3-config` under traps belong to the
Cisco-IOS-XE-ospf / Cisco-IOS-XE-ospfv3 augments and need their own
qualification. `enable/enable-choice` is a literal CONTAINER named
enable-choice (not a choice statement) — traps paths carry the
segment. Lists used: `community-config` (key `name`),
`view` (key `name mib` — two key leaves), `context` (key `name`),
`file-transfer/access-group-with-protocol` (key `protocol`); the
key names were read from the module source. The scoped library
(`yang-learn/scoped-library.json`, 64 modules) stays UNMODIFIED —
blocker B1 stands (BGP/RIP PM-only).

Method is v24/v26/v28's, unchanged: facts ONLY from pyang (wide
load via `gen_corpus_v4.wide_facts`, run in the repo `.venv`);
verdicts ONLY from yangson against the scoped library. Intended
labels yangson disagrees with are DROPPED and reported, never
relabeled. Every batch is verified by fresh independent checker
code (`verify_v30_*.py`), not the generator's own logic. PV is
skipped (NO_RENDERER for SNMP, unchanged). RS is NOT in this
tranche: SNMP RS profiles need new declarative predicate design
over SNMP instances; disclosed here, deferred to v31 (the
v24→v25 / v26→v27 / v28→v29 pattern), not padded.

Baseline (re-verified 2026-12-03 by line count): corpus total
**79,691 train** (v1 1,047 + v2 371 + v3 2,782 + v4 5,213 + v5
22,419 + v6 19,732 + v7 3,562 + v8 3,508 + v9 3,283 + v10 2,833 +
v11 2,317 + v12 1,626 + v13 1,280 + v14 1,244 + v15 1,244 + v16
1,231 + v17 1,217 + v18 1,203 + v19 968 + v20 217 + v21 20 + v22
120 + v23 334 + v24 192 + v25 335 + v26 297 + v27 335 + v28 426 +
v29 335), dev (incl. base) 3,400, holdouts total 3,114. Coverage
after v29 (strict, v3_coverage.py): **74,945 raw / 39,609
normalized** of 154,052 / 68,248 eligible (goal 77,026 raw = 50%;
74,945 = 97.3% of the goal). This is a DEPTH tranche: the SNMP
leaves it exercises were already PM-evidenced in v5/v6, so
raw/normalized coverage is expected to stay ~flat — the gain is
instance-family depth (IV/SR/TE) on a previously PM-only family,
reported as such.

## 1. Yangson arbitration probes (run pre-generation, 2026-12-03)

Probed with `validate_instances.py` (yangson, scoped library,
unmodified), 97 instances in three rounds. Base forms: empty
`snmp-server` container valid; qualified packetsize valid; a bare
community-config entry (name only) valid; two community entries
with distinct names valid; bare view / context entries valid.
Two encoding lessons: (a) numeric enumerations (community
`encryption` {0, 6, 7}, traps atm `mibversion` {1, 2}) arbitrate
ONLY in JSON STRING form — the integer form is a RawTypeError
("expected enumeration value") even in range, the v28 uint64
lesson; this tranche uses the string form everywhere; (b) the
traps `ospf-config` / `ospfv3-config` containers belong to other
modules' augments and validate only qualified
(`Cisco-IOS-XE-ospf:ospf-config`, `Cisco-IOS-XE-ospfv3:ospfv3-config`).

GO classes (yangson verdict + error node as shown):

Top-level scalars (`/native/snmp-server`, qualified member):

- `packetsize` uint32 484..17892: 483 / 17893 → YangTypeError at
  `/packetsize}`; 484 / 17892 valid.
- `queue-length` uint16 1..5000: 0 / 5001 → YangTypeError at
  `/queue-length}`; 100 valid.
- `ip/dscp` uint8 0..63: 64 → YangTypeError at `/dscp}`; 46 valid.
- `ip/precedence` uint8 0..7: 8 → YangTypeError at
  `/precedence}`; 5 valid.
- `manager/session-timeout` uint32 10..2147483: 9 / 2147484 →
  YangTypeError at `/session-timeout}`; 300 valid.
- `trap/timeout` uint16 1..1000: 0 / 1001 → YangTypeError at
  `/timeout}`; 30 valid.
- `subagent/cache/timeout` uint8 0..100: 101 → YangTypeError at
  `/timeout}`; 30 valid.
- `subagent/datastage/timeout` uint8 0..100: 101 → YangTypeError
  at `/timeout}`.
- `subagent/fetch/count` uint8 1..100: 0 / 101 → YangTypeError at
  `/count}`; 25 valid.

Enable traps (`/native/snmp-server/enable/enable-choice/traps`):

- `atm/pvc/interval` uint16 1..3600: 0 / 3601 → YangTypeError at
  `/interval}`; 60 valid.
- `atm/pvc/fail-interval` uint16 0..3600: 3601 → YangTypeError at
  `/fail-interval}`; 0 valid.
- `atm/subif/count` uint16 1..1000: 0 → YangTypeError at
  `/count}`; 10 valid.
- `atm/subif/interval` uint16 0..3600: 3601 → YangTypeError at
  `/interval}`.
- `errdisable/notification-rate` uint16 0..10000: 10001 →
  YangTypeError at `/notification-rate}`; 100 valid.
- `port-security/trap-rate` uint16 0..1000: 1001 → YangTypeError
  at `/trap-rate}`; 10 valid.
- `ospf-config/rate-limit/max-traps` uint16 0..300 (qualified
  Cisco-IOS-XE-ospf member): 301 → YangTypeError at
  `/max-traps}`; 10 valid.
- `ospf-config/rate-limit/window-size` uint8 2..60 (qualified):
  1 → YangTypeError at `/window-size}`; 30 valid.
- `ospfv3-config/rate-limit/max-traps` uint16 0..300 (qualified
  Cisco-IOS-XE-ospfv3 member): 301 → YangTypeError at
  `/max-traps}`; 10 valid.
- `ospfv3-config/rate-limit/window-size` uint8 2..60 (qualified):
  1 → YangTypeError at `/window-size}`.
- `atm/pvc/extension/mibversion` enumeration {"1", "2"} (STRING
  form): "3" → YangTypeError at `/mibversion}` ("expected
  enumeration"); "1" / "2" valid.

Lists:

- `community-config/permission` enumeration {ro, rw}: "bogus" →
  YangTypeError at `/permission}` ("expected enumeration"); ro /
  rw valid (entry keyed by `name`).
- `community-config/encryption` enumeration {"0", "6", "7"}
  (STRING form): "5" / "bogus" → YangTypeError at
  `/encryption}`; "0" / "6" / "7" valid.
- `community-config/view` string length 1..214: "" / 215 chars →
  YangTypeError at `/view}` ("invalid length"); 214 chars valid.
- `community-config/ipv6` string length 1..219: "" / 220 chars →
  YangTypeError at `/ipv6}` ("invalid length"); short name valid.
- `view/inc-exl` enumeration {excluded, included}: "bogus" →
  YangTypeError at `/inc-exl}`; both members valid (entry keyed
  by `name` + `mib`).
- `file-transfer/access-group-with-protocol/protocol`
  enumeration {tftp, rcp, scp, ftp, sftp}: "bogus" →
  YangTypeError at `/protocol}`; tftp / scp valid (entry keyed
  by `protocol`).
- `engineID/local` string pattern [0-9a-fA-F]* + length 10..64:
  "ZZZZZZZZZZZZ" → YangTypeError at `/local}` (pattern); "abcd"
  and 65 chars → YangTypeError at `/local}` ("invalid length");
  a 22-char hex string valid.
- duplicate `community-config` key: two entries named COMM-A →
  SemanticError "non-unique-key" at `/community-config}`;
  distinct names valid.
- duplicate `view` key: two entries (VIEW-A, ifMib) →
  SemanticError "non-unique-key" at `/view}`; distinct mib
  valid.
- duplicate `context` key: two entries named CTX-A →
  SemanticError "non-unique-key" at `/context}`; single valid.
- duplicate `access-group-with-protocol` key: two entries with
  protocol tftp → SemanticError "non-unique-key" at
  `/access-group-with-protocol}`; distinct protocols valid.

NO-GO classes (probed or read, excluded — never relabeled):

- Unqualified snmp-server children (`{"snmp-server":
  {"packetsize": ...}}`): RawMemberError — every state in this
  tranche qualifies the `Cisco-IOS-XE-snmp:` top-level member
  (and the ospf/ospfv3 traps containers with their own modules).
- Numeric enumerations in INTEGER form (encryption, mibversion):
  yangson rejects every integer (RawTypeError "expected
  enumeration value"), including in-range values — generated in
  string form only (GO above).
- Traps paths without the `enable-choice` container segment:
  RawMemberError at `enable/traps` — the segment is part of
  every traps path in this tranche.
- Traps `bgp/state-changes/suboptions`: RawTypeError "expected
  empty value" at `/bgp}` for both bad and valid forms — the
  node's raw shape conflicts with the fact type; excluded.
- `allow/vrf/vrf-name` must-gate: a vrf entry with no /native
  VRF definition → SemanticError "must-violation: Specified VRF
  must be created 1st, deleted last" — the VRF_DEF_MUST pattern;
  a valid control would need a full VRF definition subtree, out
  of scope; excluded.
- The rest of the snmp-server tree (host / host-config lists,
  group, user, engineID remote host lists, source-interface /
  trap-source interface choices, community access-list-name
  union) is out of this tranche's scope: not probed, not
  generated — later tranches may probe them.

## 2. Reservations (fixed BEFORE any train generation)

Holdout-v30 is generated FIRST (batch 1), from reserved material
only; train generation mechanically excludes it:

- **Names**: train communities COMM-CORE / COMM-EDGE, train
  views VIEW-CORE / VIEW-EDGE, train contexts CTX-CORE /
  CTX-EDGE. Holdout names are COMM-HOLDOUT / COMM-HOLDOUT-KEEP
  (pre-existing entry in add/remove scenarios), VIEW-HOLDOUT,
  CTX-HOLDOUT — the string "HOLDOUT" never appears in any
  train/dev record (the generator asserts this on every train
  batch).
- **Value domains**: holdout IV/SR/TE use value pools disjoint
  from the train pools per class (listed in `gen_corpus_v30.py`:
  e.g. holdout packetsize bad 17894, valid 4242; train packetsize
  bad 483 / 17893, valid 484 / 17892 / 1000 / 5000; holdout
  engineID local bad "GGGGGGGGGGGG", valid
  "800000090300aabbccdd"; train bad pattern "ZZZZZZZZZZZZ",
  bad length "abcd", valid hex strings from the train pool).
  Disjointness is additionally enforced by the zero-prompt-overlap
  gate (prompts embed the full state).
- Holdout-v30 = IV + SR/TE on the reserved names/values only,
  split field `held_out_v30`, verified zero prompt overlap
  against every v1–v29 train/dev file, holdout-v3–v29, bench v1
  and test, in the generator AND by independent checker code,
  before it is committed.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v30** — IV + SR/TE from reserved material (§2).
2. **IV SNMP** — the §1 classes, each with matched valid
   controls, two rounds over the train name/value domains
   (round B bads carry a companion leaf so prompts stay
   distinct).
3. **SR/TE SNMP** — paired state_reconstruction / typed_edit
   records over the transparent-path applier (v4 `apply_edit`
   as the apply-check): set packetsize, set queue-length, set
   ip dscp, set ip precedence, set manager session-timeout, set
   trap timeout, set subagent cache timeout, set subagent fetch
   count, set traps atm pvc interval, set traps errdisable
   notification-rate, set traps ospf max-traps, set engineID
   local, set community permission, set community encryption,
   add community entry, remove community entry, add view entry.
4. **Finalize** — additions assembly, manifest_v30_addendum
   with strict coverage before/after (same file-set convention
   as v29 finalize — v29 set + v30 train/dev additions),
   BUILD_V30_LOG completion, git freeze check on v1–v29 files.

Every batch: generate → yangson validate (drops reported, never
relabeled) → prompt dedupe against ALL prior splits/parts/
holdouts → independent verification (fresh checker per batch) →
BUILD_V30_LOG.md entry → commit, direct to main. No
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
  expressions (static routes; here also snmp-server allow/vrf)
  stay out of scope, unchanged.
- **NO_RENDERER**: no deterministic CLI renderer for the new
  families → PV skipped for them, unchanged.
- Reserved holdout pools (reserved-list interface facts,
  reserved-hash facts) stay holdout-only — never reused for
  train (hard rule, not surfaced as a decision).
- Subtrees whose shapes fail during generation get a reason
  code in BUILD_V30_LOG.md and are skipped, never stalled on.

## 5. After v30

Remaining depth frontiers: RS profiles over SNMP (deferred from
this tranche, the v24→v25 / v26→v27 / v28→v29 pattern), then
IV/SR/TE/RS depth probes for AAA (order per Avinash's 2026-12-02
clarification, Muse/Codex judgment), each plan-first with new
yangson probes per family. Training stays held until Avinash
says run it; the future run's base model is NOT Qwen (US model,
"Thinking Systems Inkling 2 Mini", name as he stated it).
