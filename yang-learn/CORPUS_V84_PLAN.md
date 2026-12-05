# Corpus v84 plan — DEPTH tranche 82 (IV + SR/TE, snmp + login + identity + user-name trees)

Status: written 2026-12-05 BEFORE any v84 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v82/v83 closed the clock tree
(full IV/SR/TE/RS depth over the v82 probe map) and named the next
frontier as further new arbitrable ground from the remaining
v78 §1 inventory supply. This tranche takes the next four trees in
that supply — `/native/snmp/` (the snmp tree, DISTINCT from
`/native/snmp-server`, which v30/v31 already covered; snmp-server
is NOT touched here), `/native/login/`, `/native/identity/` and
`/native/user-name/` — with a FRESH inventory + probe session
(2026-12-05, this plan §1): **52 candidates, 46 GO / 5 NO-GO,
plus 1 PRE_EXCLUDED**. The candidate counts per tree (snmp 17,
login 13, identity 12, user-name 10) match the v78 §1 inventory
exactly — no discrepancy. All four trees have PM breadth only
(v5/v6) and never IV/SR/TE/RS depth. RS profiles over this ground
are deferred to v85 (the v82→v83 pattern). No Codex gate. Corpus
v1–v83 files are FROZEN. All v84 work lands as new files:
`gen_corpus_v84.py`, `corpus/parts_v84/`,
`corpus/instances_v84/`, `corpus/train_v84_additions.jsonl`,
`corpus/dev_v84_additions.jsonl`, `corpus/holdout_v84.jsonl`,
`corpus/BUILD_V84_LOG.md`, `corpus/manifest_v84_addendum.json`,
`verify_v84_holdout.py`, `verify_v84_iv.py`, `verify_v84_srte.py`
(+ `verify_v84_common.py`).

Method is v80's, unchanged: facts ONLY from pyang (wide load via
`gen_corpus_v4.wide_facts`); verdicts ONLY from yangson against the
scoped library (`scoped-library.json`, 64 modules, UNMODIFIED —
blocker B1 stands: BGP/RIP PM-only). States are built by a generic
chain-driven builder (the v49/v53/v57/v74/v76/v78/v80 pattern: each
class carries its pyang schema chain — containers/lists/keys,
choice and case nodes elided in instance JSON exactly as yangson
expects — and states are built by walking the chain, qualifying
each node's JSON key iff its defining module differs from its
parent's). Intended labels yangson disagrees with are DROPPED and
reported, never relabeled. Every batch is verified by fresh
independent checker code (`verify_v84_*.py`). PV is skipped
(NO_RENDERER).

Baseline (verified 2026-12-05 by line count): corpus total
**110,436 train**, dev (incl. base) 5,172, holdouts total 12,611.
Coverage after v83 (strict, v3_coverage.py): **75,096 raw /
39,760 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 75,096 = 97.5% of the goal). This is a DEPTH tranche over
leaves already PM-evidenced, so coverage is expected to stay
~flat — the gain is instance-family depth, reported as such.

## 1. Yangson arbitration probes (run pre-generation, 2026-12-05)

Inventory: candidates are the wide pyang facts (via
`gen_corpus_v4.wide_facts`) with a range or enumeration type, no
must/when, no union, under the prefixes `/native/snmp/`,
`/native/login/`, `/native/identity/` and `/native/user-name/` —
52 candidates (snmp 17, login 13, identity 12, user-name 10),
matching the v78 §1 inventory counts for these trees exactly.
Every candidate was probed FRESH in this session with yangson
against the scoped library (via `validate_instances.py`; states
built by the v80 chain-driven builder with a probe context): per
class one valid value (first train valid) and one bad value
(first train bad), 102 instances over the 51 classes whose value
pools build. **46 classes arbitrated exactly as intended** (valid
accepted; bad rejected with an error citing the target leaf);
**5 NO-GO**, all in snmp, excluded at plan time (the NO_GO set in
`gen_corpus_v84.py`):

- `/native/snmp/mib/pimstdmib/notification-period/interface-election/period`
  (uint16 range 0..65535), `/native/snmp/mib/pimstdmib/notification-period/invalid-join-prune/period`
  (uint16 range 10..65535), `/native/snmp/mib/pimstdmib/notification-period/invalid-register/period`
  (uint16 range 10..65535), `/native/snmp/mib/pimstdmib/notification-period/neighbor-loss/period`
  (uint16 range 0..65535) and `/native/snmp/mib/pimstdmib/notification-period/rp-mapping-change/period`
  (uint16 range 0..65535) — the chain-built state fails with
  RawMemberError on the `Cisco-IOS-XE-multicast:pimstdmib` member
  of the snmp `mib` container
  (`/Cisco-IOS-XE-native:native/snmp/Cisco-IOS-XE-snmp:mib/Cisco-IOS-XE-multicast:pimstdmib`):
  that member does not resolve in the scoped library, so even the
  valid instance is rejected before the target leaf's own
  constraint is reached.

One further candidate is **PRE_EXCLUDED** at plan time (the
PRE_EXCLUDED mechanism in `gen_corpus_v84.py`, disclosed here):

- `/native/snmp/mib/expression/delta/minimum` — its pyang type is
  the multi-part range `int16 range -1..None | 1..600`, whose
  value pool the established `_values_for` cannot build.

No class was relabelled and no state was enriched to rescue a
class — the v53/v55/v61/v76/v78/v80 discipline.

SR/TE eligibility (the v49 §3 filter): the target leaf is a list
key in exactly 2 GO classes (the two identity
service-policy/qos/direction classes) and 7 further GO classes
carry a choice/case node in their chain (the user-name
guest-user lifetime / max-login-limit classes) — those **9
classes are IV-only**, disclosed, not padded. The remaining
**37 plain classes** (no key target, no choice/case in chain)
are IV + SR/TE eligible. All 46 GO classes are plain `leaf`
kind — there is no leaf-list class in this tranche, so the v78
group/vpn citation / applier drop shape is not expected here
(any drop that does occur is reported per batch, never padded
around). No GO class is a single-member enumeration.

GO classes (type from pyang wide facts, leaf must/when-free in
every case; "plain" = IV + SR/TE eligible):

SNMP (11 GO, all under `/native/snmp` — NOT snmp-server):

- `/native/snmp/mib/community-map/community-map-list/encryption` — enumeration {0, 6, 7} — plain (IV + SR/TE)
- `/native/snmp/mib/event/sample/instance/maximum` — uint32 range 0..4294967295 — plain (IV + SR/TE)
- `/native/snmp/mib/event/sample/minimum` — uint32 range 1..2147483647 — plain (IV + SR/TE)
- `/native/snmp/mib/expression/delta/wildcard/maximum` — uint32 range 0..4294967295 — plain (IV + SR/TE)
- `/native/snmp/mib/expression/owner/owner-name-list/value/type` — enumeration {counter32, counter64, integer32, ipaddress, objectid, octetstring, timeticks, unsigned32} — plain (IV + SR/TE)
- `/native/snmp/mib/flash/cache/interval` — uint8 range 1..60 — plain (IV + SR/TE)
- `/native/snmp/mib/flowmon/alarmhistorysize` — uint32 range 1..1000000 — plain (IV + SR/TE)
- `/native/snmp/mib/notification-log/globalageout` — uint32 range 1..4294967295 — plain (IV + SR/TE)
- `/native/snmp/mib/notification-log/globalsize` — uint16 range 1..15000 — plain (IV + SR/TE)
- `/native/snmp/mib/persist/persist-enum` — enumeration {cbqos, circuit, v3mibs} — plain (IV + SR/TE)
- `/native/snmp/monitor/response` — uint16 range 1000..10000 — plain (IV + SR/TE)

Login (13 GO, all under `/native/login`):

- `/native/login/block-config/attempts` — uint16 range 1..65535 — plain (IV + SR/TE)
- `/native/login/block-config/block-for` — uint16 range 1..65535 — plain (IV + SR/TE)
- `/native/login/block-config/within` — uint16 range 1..65535 — plain (IV + SR/TE)
- `/native/login/delay` — uint8 range 1..10 — plain (IV + SR/TE)
- `/native/login/on-failure/log/every` — uint16 range 1..65535 — plain (IV + SR/TE)
- `/native/login/on-success/log/every` — uint16 range 1..65535 — plain (IV + SR/TE)
- `/native/login/password-reuse-interval` — uint16 range 1..365 — plain (IV + SR/TE)
- `/native/login/password-warning-interval/days` — uint8 range 0..30 — plain (IV + SR/TE)
- `/native/login/password-warning-interval/hours` — uint8 range 0..23 — plain (IV + SR/TE)
- `/native/login/password-warning-interval/minutes` — uint8 range 0..59 — plain (IV + SR/TE)
- `/native/login/password-warning-interval/months` — uint8 range 0..11 — plain (IV + SR/TE)
- `/native/login/password-warning-interval/seconds` — uint8 range 0..59 — plain (IV + SR/TE)
- `/native/login/password-warning-interval/years` — uint8 range 0..99 — plain (IV + SR/TE)

Identity (12 GO, all under `/native/identity`):

- `/native/identity/policy/absolute-timer` — uint16 range 1..65535 — plain (IV + SR/TE)
- `/native/identity/policy/inactivity-timer` — uint16 range 0..65535 — plain (IV + SR/TE)
- `/native/identity/policy/linksec/policy` — enumeration {must-not-secure, must-secure, should-secure} — plain (IV + SR/TE)
- `/native/identity/policy/no/absolute-timer` — uint16 range 1..65535 — plain (IV + SR/TE)
- `/native/identity/policy/no/inactivity-timer` — uint16 range 0..65535 — plain (IV + SR/TE)
- `/native/identity/policy/no/linksec/policy` — enumeration {must-not-secure, must-secure, should-secure} — plain (IV + SR/TE)
- `/native/identity/policy/no/service-policy/qos/direction` — enumeration {input, output} — key-target (IV-only)
- `/native/identity/policy/no/sgt` — uint16 range 2..65519 — plain (IV + SR/TE)
- `/native/identity/policy/no/vlan` — uint16 range 1..4094 — plain (IV + SR/TE)
- `/native/identity/policy/service-policy/qos/direction` — enumeration {input, output} — key-target (IV-only)
- `/native/identity/policy/sgt` — uint16 range 2..65519 — plain (IV + SR/TE)
- `/native/identity/policy/vlan` — uint16 range 1..4094 — plain (IV + SR/TE)

User-name (10 GO, all under `/native/user-name`):

- `/native/user-name/password/encryption` — enumeration {0, 7, 6} — plain (IV + SR/TE)
- `/native/user-name/privilege` — uint8 range 0..15 — plain (IV + SR/TE)
- `/native/user-name/secret/encryption` — enumeration {0, 5, 8, 9} — plain (IV + SR/TE)
- `/native/user-name/type/network-user/guest-user/lifetime/day` — uint8 range 0..30 — choice/case (IV-only)
- `/native/user-name/type/network-user/guest-user/lifetime/hour` — uint8 range 0..23 — choice/case (IV-only)
- `/native/user-name/type/network-user/guest-user/lifetime/minute` — uint8 range 0..59 — choice/case (IV-only)
- `/native/user-name/type/network-user/guest-user/lifetime/month` — uint8 range 0..11 — choice/case (IV-only)
- `/native/user-name/type/network-user/guest-user/lifetime/second` — uint8 range 0..59 — choice/case (IV-only)
- `/native/user-name/type/network-user/guest-user/lifetime/year` — uint8 range 0..1 — choice/case (IV-only)
- `/native/user-name/type/network-user/guest-user/max-login-limit` — uint8 range 0..64 — choice/case (IV-only)

## 2. Reservations (holdout first)

Train key-dummy contexts: names EXP84A / EXP84B / EXP84C,
process-id dummy 1–3, ip 10.2.2.2 / 10.2.2.3 (the generic
`_dummy_for`/`_key_dummies` logic fills each list key from its
pyang type). Holdout-v84 is generated BEFORE any train part, from
NEW reservation material only: name HOLD84SN, pid 8400, ip
10.98.0.1, plus the disjoint holdout value pools of the
established `_values_for` pattern (range classes: bad a−2,
valids drawn from the reserved interior points; enumeration
classes: bad "not-a-real-value", first member as valid). For GO
classes whose chain-built state is identical under the train and
holdout contexts (no list ancestor, or list keys with
context-invariant dummies — here the 22 login + snmp classes
computed by direct state comparison under both contexts,
2026-12-05), disjointness rests on the disjoint value pools plus
the zero-prompt-overlap gate (any holdout prompt colliding with a
prior file aborts the build; independently verified); those
classes are enumerated in `verify_v84_holdout.py` as
CTX_INVARIANT_PATHS (the v72/v78/v80 pattern). One disclosed
consequence of the established pattern: the enumeration holdout
valid is the first member, whose train IV case carries the
identical prompt for a context-invariant class — that train
record is removed by the train-side dedupe gate and reported as
a dedupe, never padded (the v80 precedent). Reserved holdout
pools from earlier tranches (the 20,220 reserved-list interface
facts, the 2,300 reserved-hash non-interface facts) stay
holdout-only and are NOT used here — holdout-v84 reservations are
fresh v84 material.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v84** — IV + SR/TE from the §2 reservations only,
   split `held_out_v84`, zero prompt overlap against every
   v1–v83 file, gated in-generator.
2. **IV snmp+login+identity+user-name** — the §1 classes, each
   with matched train-context cases (range: both boundary bads +
   valids split across two contexts; enumeration: bad + all
   members).
3. **SR/TE snmp+login+identity+user-name** — paired
   state_reconstruction / typed_edit over the 37 eligible
   classes, op rotation set/add/unset by class index, 4 variants
   each.
4. **Finalize** — additions assembly, manifest_v84_addendum with
   strict coverage before/after, BUILD_V84_LOG completion, git
   freeze check on v1–v83 files.

Split quotas: v80 used quota 26 for ~483 records and v84's
expected yield is of the same order (~660 generated before
dedupe: IV ~370, SR/TE ~296), so the v80 quotas are carried
unchanged and applied per batch with the v4 group-ordered rule:
**IV quota 26, SR/TE quota 26**. The realized splits are stated
in BUILD_V84_LOG.md.

Every batch: generate → yangson arbitration (validate4, drops
reported never relabeled) → prompt dedupe → independent
verification (fresh checker per batch) → BUILD_V84_LOG.md entry →
commit, direct to main. No "Co-Authored-By: Muse" trailer.
Publishing: push to origin + coverage Pages refresh is authorized
(Avinash, 2026-12-02); the slm.aag1091.com public-log clone is NOT
touched in this tranche. Hugging Face publishing still waits.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for EIGRP, NHRP,
  Cisco-IOS-XE-ip and Cisco-IOS-XE-umbrella (v61 §1), for the
  defining modules of most other never-probed subtrees (template,
  voice, line, controller, alarm-profile, diagnostic,
  bridge-domain, ethernet CFM/OAM, logging, route-map — v72 §1),
  for Cisco-IOS-XE-mdns-gateway (v76 §1), for
  Cisco-IOS-XE-track (v78 §1), and for the three direct
  radius-server leaves (deadtime / retransmit / timeout — v80 §1
  member-level case). This plan §1 adds a narrower member-level
  case in the same family: the five snmp pimstdmib
  notification-period period leaves fail RawMemberError on the
  `Cisco-IOS-XE-multicast:pimstdmib` member of the snmp mib
  container. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v84

With v84 the snmp, login, identity and user-name trees have
IV/SR/TE depth over all 46 yangson-arbitrable classes probed in
§1 (37 with SR/TE; the 2 key-target identity direction classes
and the 7 choice/case user-name guest-user classes keep IV
only). Next: RS profiles over the v84 range classes (v85, the
v82→v83 pattern), cross-family compositions, or further new
arbitrable ground (the rest of the v78 §1 inventory supply —
dozens of smaller subtrees remain). Training stays held until
Avinash says run it; the future run's base model is NOT Qwen
(US model, "Thinking Systems Inkling 2 Mini", name as he stated
it). (The full-corpus Tinker run launched 2026-12-04 at
Avinash's direct word in chat is separate work, observed running
and left untouched by this job; this tranche does no training,
$0 spend.)
