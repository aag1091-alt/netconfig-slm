# Corpus v88 plan — DEPTH tranche 86 (IV + SR/TE, errdisable + pnp + system + mac + service-template + mac-address-table + username trees)

Status: written 2026-12-05 BEFORE any v88 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v86/v87 closed the archive /
exception / memory / process / scheduler / service trees and named
the next frontier as further new arbitrable ground from the
remaining v78 §1 inventory supply (~105 further GO classes in
smaller subtrees). This tranche takes the next coherent group in
that supply — the seven platform / L2 / access trees
`/native/errdisable/`, `/native/pnp/`, `/native/system/`,
`/native/mac/`, `/native/service-template/`,
`/native/mac-address-table/` and `/native/username/` — with a
FRESH inventory + probe session (2026-12-05, this plan §1):
**199 candidates inventoried across all remaining smaller
/native subtrees (194 buildable + 5 PRE_EXCLUDED in the full
inventory), 113 GO / 81 NO-GO in the full inventory; for the seven
chosen trees: 49 candidates, 42 GO / 4 NO-GO, plus 3
PRE_EXCLUDED** (§1). A supplementary probe at generator bring-up
covered the two system-tree candidates the source-module filter
had excluded (the Cisco-IOS-XE-mmode maintenance classes, §1):
both are NO-GO, so the chosen-tree totals as built are
**51 candidates, 42 GO / 6 NO-GO, plus 3 PRE_EXCLUDED**. All seven chosen trees have PM breadth only
(v5/v6) and never IV/SR/TE/RS depth. RS profiles over this ground
are deferred to v89 (the v86→v87 pattern). No Codex gate. Corpus
v1–v87 files are FROZEN. All v88 work lands as new files:
`gen_corpus_v88.py`, `corpus/parts_v88/`, `corpus/instances_v88/`,
`corpus/train_v88_additions.jsonl`, `corpus/dev_v88_additions.jsonl`,
`corpus/holdout_v88.jsonl`, `corpus/BUILD_V88_LOG.md`,
`corpus/manifest_v88_addendum.json`, `verify_v88_holdout.py`,
`verify_v88_iv.py`, `verify_v88_srte.py` (+ `verify_v88_common.py`).

Method is v86's, unchanged: facts ONLY from pyang (wide load via
`gen_corpus_v4.wide_facts`); verdicts ONLY from yangson against the
scoped library (`scoped-library.json`, 64 modules, UNMODIFIED —
blocker B1 stands: BGP/RIP PM-only). States are built by a generic
chain-driven builder (the v49/v53/v57/v74/v76/v78/v80/v84/v86
pattern: each class carries its pyang schema chain —
containers/lists/keys, choice and case nodes elided in instance
JSON exactly as yangson expects — and states are built by walking
the chain, qualifying each node's JSON key iff its defining
module differs from its parent's). Intended labels yangson
disagrees with are DROPPED and reported, never relabeled. Every
batch is verified by fresh independent checker code
(`verify_v88_*.py`). PV is skipped (NO_RENDERER).

Baseline (verified 2026-12-05 by line count): corpus total
**112,076 train**, dev (incl. base) 5,336, holdouts total 13,143.
Coverage after v87 (strict, v3_coverage.py): **75,100 raw /
39,764 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 75,100 = 97.5% of the goal). This is a DEPTH tranche over
leaves already PM-evidenced, so coverage is expected to stay
~flat — the gain is instance-family depth, reported as such.

## 1. Yangson arbitration probes (run pre-generation, 2026-12-05)

Inventory: candidates are the wide pyang facts (via
`gen_corpus_v4.wide_facts`) with a range or enumeration type, no
must/when, no union, whose leaf is defined by a module present in
the scoped library, under a `/native` second-level subtree never
depth-covered in v22–v87 (the covered trees — router, policy,
crypto, snmp-server, aaa, flow, parameter-map, l2vpn, mpls,
segment-routing, cts, object-group, monitor, radius, tacacs, cef,
device-tracking, vlan, domain, hw-module, redundancy,
radius-server, ldap, access-session, clock, snmp, login, identity,
user-name, archive, exception, memory, process, scheduler,
service, buffers — and the large interface / ip / ipv6 trees are
excluded). The full fresh inventory measured 199 candidates in
dozens of smaller subtrees (194 buildable + 5 whose value pools
the established `_values_for` derivation cannot build). Every
buildable candidate was probed FRESH in this session with
yangson against the scoped library (via
`validate_instances.py`; states built by the chain-driven builder
with a probe context): per class one valid value (first train
valid) and one bad value (first train bad), 388 instances in
total. **113 classes arbitrated exactly as intended** (valid
accepted; bad rejected with an error citing the target leaf);
**81 NO-GO** across the full inventory, excluded at plan time
wherever they fall. For the seven chosen trees: 49 candidates,
**42 GO / 4 NO-GO**, plus **3 PRE_EXCLUDED** (the NO_GO and
PRE_EXCLUDED sets in `gen_corpus_v88.py`). The supplementary
bring-up probe (same method, no source-module filter, system
tree only) additionally probed the two system candidates below
the filter line; both are NO-GO, bringing the as-built chosen
totals to 51 candidates / 6 NO-GO:

- `/native/system/mode/maintenance/config-maintenance/failsafe`
  and `/native/system/mode/maintenance/config-maintenance/timeout`
  (both uint8 range 15..180, defined by Cisco-IOS-XE-mmode) —
  the chain-built state fails with RawMemberError on the
  `Cisco-IOS-XE-mmode:mode` member of the system container:
  that member does not resolve in the scoped library (the B1
  situation), so even the valid instance is rejected before the
  target leaf's own constraint is reached.

- `/native/mac/access-list/extended/entry/action` and
  `/native/mac/access-list/extended/entry-v2/action`
  (enumeration {deny, permit}) — the chain-built valid state
  fails with YangTypeError on the sibling `values` leaf of the
  extended entry list (its pattern-typed dummy, filled by the
  generic context-name logic, fails the MAC-address pattern)
  before the target leaf's own constraint is reached.
- `/native/mac/address-table/aging-time/aging-time-list/vlan`
  (uint16 range 1..4094) — the chain-built state fails with
  RawTypeError on the aging-time-list entry's `val` leaf
  (yangson expects a uint32 value; the builder's context-name
  dummy fills the entry before the target leaf is reached).
- `/native/mac/address-table/static/vlan` (uint16 range
  1..4094) — the chain-built state fails with YangTypeError on
  the static entry's `mac-address` key (the context-name dummy
  fails its dotted-MAC pattern) before the target leaf is
  reached.

Three further candidates in the chosen trees are **PRE_EXCLUDED**
at plan time (the PRE_EXCLUDED mechanism in
`gen_corpus_v88.py`, disclosed here):

- `/native/mac/address-table/aging-time/aging-time-list/val`
  and `/native/mac/address-table/aging-time/val` — their pyang
  types carry a range form whose value pool the established
  `_values_for` derivation cannot build (the v84/v86 precedent).
- `/native/system/mtu/routing` — the same `_values_for`
  limitation in the full inventory's PRE_EXCLUDED set.

No class was relabelled and no state was enriched to rescue a
class — the v53/v55/v61/v76/v78/v84/v86 discipline.

SR/TE eligibility (the v49 §3 filter): the target leaf is a list
key in exactly 2 GO classes (the two mac-address-table
learning/limit classes) — those **2 classes are IV-only**,
disclosed, not padded. No GO class carries a choice/case node in
its chain. The remaining **40 plain classes** (no key target, no
choice/case in chain) are IV + SR/TE eligible. All 42 GO classes
are plain `leaf` kind. No GO class is a single-member
enumeration.

GO classes (type from pyang wide facts, leaf must/when-free in
every case; "plain" = IV + SR/TE eligible):

Errdisable (7 GO, all under `/native/errdisable`):

- `/native/errdisable/flap-setting/cause/dtp-flap/max-flaps` — uint8 range 1..100 — plain (IV + SR/TE)
- `/native/errdisable/flap-setting/cause/dtp-flap/time` — uint8 range 1..120 — plain (IV + SR/TE)
- `/native/errdisable/flap-setting/cause/link-flap/max-flaps` — uint8 range 1..100 — plain (IV + SR/TE)
- `/native/errdisable/flap-setting/cause/link-flap/time` — uint8 range 1..120 — plain (IV + SR/TE)
- `/native/errdisable/flap-setting/cause/pagp-flap/max-flaps` — uint8 range 1..100 — plain (IV + SR/TE)
- `/native/errdisable/flap-setting/cause/pagp-flap/time` — uint8 range 1..120 — plain (IV + SR/TE)
- `/native/errdisable/recovery/interval` — uint32 range 30..86400 — plain (IV + SR/TE)

PnP (7 GO, all under `/native/pnp`):

- `/native/pnp/profile/transport/http/host/port` — uint16 range 1..65535 — plain (IV + SR/TE)
- `/native/pnp/profile/transport/http/ipv4/port` — uint16 range 1..65535 — plain (IV + SR/TE)
- `/native/pnp/profile/transport/http/ipv6/port` — uint16 range 1..65535 — plain (IV + SR/TE)
- `/native/pnp/profile/transport/https/host/port` — uint16 range 1..65535 — plain (IV + SR/TE)
- `/native/pnp/profile/transport/https/ipv4/port` — uint16 range 1..65535 — plain (IV + SR/TE)
- `/native/pnp/profile/transport/https/ipv6/port` — uint16 range 1..65535 — plain (IV + SR/TE)
- `/native/pnp/startup-vlan` — uint16 range 2..4094 — plain (IV + SR/TE)

System (7 GO, all under `/native/system`):

- `/native/system/debug/shell/switch/switch-number` — uint8 range 1..9 — plain (IV + SR/TE)
- `/native/system/disable/password/recovery/switch/number` — uint8 range 1..9 — plain (IV + SR/TE)
- `/native/system/environment/temperature/threshold/yellow/delta-value` — uint8 range 5..25 — plain (IV + SR/TE)
- `/native/system/ignore/startupconfig/switch/number` — uint8 range 1..9 — plain (IV + SR/TE)
- `/native/system/mtu/jumbo` — uint16 range 1500..9000 — plain (IV + SR/TE)
- `/native/system/mtu/size` — uint16 range 1500..9216 — plain (IV + SR/TE)
- `/native/system/security/mode/warning/periodicity` — uint16 range 24..720 — plain (IV + SR/TE)

MAC (6 GO, all under `/native/mac`):

- `/native/mac/address-table/learning/vlan` — uint16 range 1..4094 — plain (IV + SR/TE)
- `/native/mac/address-table/notification/change/history-size` — uint16 range 0..500 — plain (IV + SR/TE)
- `/native/mac/address-table/notification/change/interval` — uint32 range 0..2147483647 — plain (IV + SR/TE)
- `/native/mac/address-table/notification/threshold/interval` — uint32 range 120..1000000 — plain (IV + SR/TE)
- `/native/mac/address-table/notification/threshold/limit/interval` — uint32 range 120..1000000 — plain (IV + SR/TE)
- `/native/mac/address-table/notification/threshold/limit/percentage` — uint8 range 0..100 — plain (IV + SR/TE)

Service-template (6 GO, all under `/native/service-template`):

- `/native/service-template/absolute-timer` — uint32 range 1..1073741823 — plain (IV + SR/TE)
- `/native/service-template/inactivity-timer/value` — uint16 range 1..65535 — plain (IV + SR/TE)
- `/native/service-template/linksec/policy` — enumeration {must-not-secure, must-secure, should-secure} — plain (IV + SR/TE)
- `/native/service-template/redirect/url/match/action` — enumeration {one-time-redirect, redirect-on-no-match} — plain (IV + SR/TE)
- `/native/service-template/sgt` — uint16 range 2..65519 — plain (IV + SR/TE)
- `/native/service-template/vlan` — uint16 range 1..4094 — plain (IV + SR/TE)

MAC address table (5 GO, all under `/native/mac-address-table`):

- `/native/mac-address-table/learning/vlan/id` — uint16 range 1..4094 — key-target (IV-only)
- `/native/mac-address-table/learning/vlan/module` — uint8 range 1..9 — plain (IV + SR/TE)
- `/native/mac-address-table/limit/bdomain/action` — enumeration {warning, limit, shutdown} — plain (IV + SR/TE)
- `/native/mac-address-table/limit/bdomain/maximum` — uint32 range 0..16000 — plain (IV + SR/TE)
- `/native/mac-address-table/limit/bdomain/number` — uint16 range 1..4095 — key-target (IV-only)

Username (4 GO, all under `/native/username`):

- `/native/username/common-criteria-policy/password/encryption` — enumeration {0, 7, 6} — plain (IV + SR/TE)
- `/native/username/password/encryption` — enumeration {0, 7, 6} — plain (IV + SR/TE)
- `/native/username/privilege` — uint8 range 0..15 — plain (IV + SR/TE)
- `/native/username/secret/encryption` — enumeration {0, 5, 8, 9} — plain (IV + SR/TE)

## 2. Reservations (holdout first)

Train key-dummy contexts: names EXP88A / EXP88B / EXP88C,
process-id dummy 1–3, ip 10.2.2.2 / 10.2.2.3 (the generic
`_dummy_for`/`_key_dummies` logic fills each list key from its
pyang type). Holdout-v88 is generated BEFORE any train part, from
NEW reservation material only: name HOLD88SYS, pid 8800, ip
10.98.0.1, plus the disjoint holdout value pools of the
established `_values_for` pattern (range classes: bad a−2,
valids drawn from the reserved interior points; enumeration
classes: bad "not-a-real-value", first member as valid). For GO
classes whose chain-built state is identical under the train and
holdout contexts (no list ancestor, or list keys with
context-invariant dummies), disjointness rests on the disjoint
value pools plus the zero-prompt-overlap gate (any holdout prompt
colliding with a prior file aborts the build; independently
verified); those classes are enumerated in
`verify_v88_holdout.py` as CTX_INVARIANT_PATHS (the v72/v78/v84/
v86 pattern), computed by direct state comparison under both
contexts at generator bring-up. One disclosed consequence of the
established pattern: the enumeration holdout valid is the first
member, whose train IV case carries the identical prompt for a
context-invariant class — that train record is removed by the
train-side dedupe gate and reported as a dedupe, never padded
(the v80/v84/v86 precedent). Reserved holdout pools from earlier
tranches (the 20,220 reserved-list interface facts, the 2,300
reserved-hash non-interface facts) stay holdout-only and are NOT
used here — holdout-v88 reservations are fresh v88 material.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v88** — IV + SR/TE from the §2 reservations only,
   split `held_out_v88`, zero prompt overlap against every
   v1–v87 file, gated in-generator.
2. **IV errdisable+pnp+system+mac+service-template+
   mac-address-table+username** — the §1 classes, each with
   matched train-context cases (range: both boundary bads +
   valids split across two contexts; enumeration: bad + all
   members).
3. **SR/TE errdisable+pnp+system+mac+service-template+
   mac-address-table+username** — paired state_reconstruction /
   typed_edit over the 40 eligible classes, op rotation
   set/add/unset by class index, 4 variants each.
4. **Finalize** — additions assembly, manifest_v88_addendum with
   strict coverage before/after, BUILD_V88_LOG completion, git
   freeze check on v1–v87 files.

Split quotas: v86 used quota 26 for ~535 generated records and
v88's expected yield is of the same order (~600 generated before
dedupe: IV ~360, SR/TE ~320), so the v86 quotas are carried
unchanged and applied per batch with the v4 group-ordered rule:
**IV quota 26, SR/TE quota 26**. The realized splits are stated
in BUILD_V88_LOG.md.

Every batch: generate → yangson arbitration (validate4, drops
reported never relabeled) → prompt dedupe → independent
verification (fresh checker per batch) → BUILD_V88_LOG.md entry →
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
  Cisco-IOS-XE-track (v78 §1), for the three direct
  radius-server leaves (deadtime / retransmit / timeout — v80 §1
  member-level case), for the five snmp pimstdmib
  notification-period period leaves (RawMemberError on the
  Cisco-IOS-XE-multicast:pimstdmib member — v84 §1), and for
  all 19 buffers candidates (v86 §1). This plan §1 adds the
  full-inventory NO-GO set (81 classes across the unchosen
  smaller subtrees, same member/key-dummy failure shapes) and
  the four mac NO-GO classes above. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v88

With v88 the errdisable, pnp, system, mac, service-template,
mac-address-table and username trees have IV/SR/TE depth over
all 42 yangson-arbitrable classes probed in §1 (40 with SR/TE;
the 2 key-target mac-address-table classes keep IV only). Next:
RS profiles over the v88 range classes (v89, the v86→v87
pattern), cross-family compositions, or further new arbitrable
ground (the rest of the §1 inventory supply — 71 further GO
classes in smaller subtrees remain from this session's probe).
Training stays held until Avinash says run it; the future run's
base model is NOT Qwen (US model, "Thinking Systems Inkling 2
Mini", name as he stated it). (The full-corpus Tinker run
launched 2026-12-04 at Avinash's direct word in chat is separate
work, observed and left untouched by this job; this tranche does
no training, $0 spend.)
