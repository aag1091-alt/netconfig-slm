# Corpus v76 plan — DEPTH tranche 74 (IV + SR/TE, cef + device-tracking + vlan trees)

Status: written 2026-12-04 BEFORE any v76 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. With v75 the radius and tacacs
trees completed the in-library inventory named in the v72 plan §1
probe session (monitor, radius, tacacs), and v74/v75 §5 left the
frontier at "cross-family compositions, or new arbitrable ground".
This tranche opens NEW arbitrable ground: a fresh probe session
(2026-12-04, this plan §1) inventoried the remaining never-probed
`/native` subtrees whose defining modules ARE in the scoped library
and found three with candidate supply under the established §1
filter: `/native/cef/` (Cisco-IOS-XE-cef), `/native/device-tracking/`
(Cisco-IOS-XE-device-tracking) and `/native/vlan/`
(Cisco-IOS-XE-vlan). All three trees have PM breadth only (v5/v6)
and never IV/SR/TE/RS depth. RS profiles over this ground are
deferred to v77 (the v74→v75 pattern). No Codex gate. Corpus
v1–v75 files are FROZEN. All v76 work lands as new files:
`gen_corpus_v76.py`, `corpus/parts_v76/`, `corpus/instances_v76/`,
`corpus/train_v76_additions.jsonl`, `corpus/dev_v76_additions.jsonl`,
`corpus/holdout_v76.jsonl`, `corpus/BUILD_V76_LOG.md`,
`corpus/manifest_v76_addendum.json`, `verify_v76_holdout.py`,
`verify_v76_iv.py`, `verify_v76_srte.py` (+ `verify_v76_common.py`).

Method is v74's, unchanged: facts ONLY from pyang (wide load via
`gen_corpus_v4.wide_facts`); verdicts ONLY from yangson against the
scoped library (`scoped-library.json`, 64 modules, UNMODIFIED —
blocker B1 stands: BGP/RIP PM-only). States are built by a generic
chain-driven builder (the v49/v53/v57/v74 pattern: each class
carries its pyang schema chain — containers/lists/keys, choice and
case nodes elided in instance JSON exactly as yangson expects —
and states are built by walking the chain, qualifying each node's
JSON key iff its defining module differs from its parent's).
Intended labels yangson disagrees with are DROPPED and reported,
never relabeled. Every batch is verified by fresh independent
checker code (`verify_v76_*.py`). PV is skipped (NO_RENDERER).

Baseline (verified 2026-12-04 by line count): corpus total
**107,452 train**, dev (incl. base) 4,887, holdouts total 11,625.
Coverage after v75 (strict, v3_coverage.py): **75,081 raw /
39,745 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 75,081 = 97.4% of the goal). This is a DEPTH tranche over
leaves already PM-evidenced (the cef/device-tracking/vlan trees
were PM-covered in v5/v6), so coverage is expected to stay ~flat —
the gain is instance-family depth, reported as such.

## 1. Yangson arbitration probes (run pre-generation, 2026-12-04)

Candidate supply: the wide pyang facts under `/native/cef/`,
`/native/device-tracking/` and `/native/vlan/` (transparent form)
with a range or enumeration type, no must/when, no union — the
established §1 filter: **63 candidates** measured (cef 19,
device-tracking 21, vlan 23), none pre-excluded. All 63 were probed
FRESH in this session with yangson against the scoped library (via
`validate_instances.py`, the standalone validator; states built by
the chain-driven builder with a probe context): per class one valid
value (first train valid) and one bad value (first train bad), 126
instances. **54 classes arbitrated exactly as intended** (valid
accepted; bad rejected with an error citing the target leaf —
54/54 bad citations name the target leaf); **9 NO-GO**, all under
`/native/vlan/configuration-entry/`, excluded at plan time (the
NO_GO set in `gen_corpus_v76.py`):

- `/native/vlan/configuration-entry/arp`
- `/native/vlan/configuration-entry/mdns-sd/gateway/active-query-vlan/timer`
- `/native/vlan/configuration-entry/mdns-sd/gateway/service-mdns-query-vlan`
- `/native/vlan/configuration-entry/mdns-sd/gateway/source-interface/CEM-ACR`
- `/native/vlan/configuration-entry/mdns-sd/gateway/source-interface/Loopback`
- `/native/vlan/configuration-entry/mdns-sd/gateway/source-interface/MFR`
- `/native/vlan/configuration-entry/mdns-sd/gateway/transport-vlan`
- `/native/vlan/configuration-entry/member/evi-member/evpn-instance/manual-evi-config/evi`
- `/native/vlan/configuration-entry/member/vni`

The NO-GO shapes: (a) the first seven — yangson rejects even the
valid state with RawMemberError on the `configuration-entry` /
`mdns-sd` members (the mdns-sd subtree is defined by
Cisco-IOS-XE-mdns-gateway, absent from the scoped library — the B1
situation — and the `arp` leaf sits under the same list entry);
(b) the last two — the `configuration-entry` list key `vlan-id` is
a pattern-typed string (a VLAN range-list pattern), and the generic
chain builder's context-name key dummy fails that pattern with
YangTypeError before the target leaf is ever reached. No class was
relabelled and no state was enriched to rescue a class — the
v53/v55/v61 discipline.

SR/TE eligibility (the v49 §3 filter): the target leaf is a list
key in 4 GO classes, and 7 further GO classes carry a choice/case
node in their chain — those **11 classes are IV-only** here,
disclosed, not padded (the device-tracking lifetime `seconds`
classes via the `time-choice` choice, the device-tracking
enable-tracking reachable-lifetime class via the `tracking-enable`
choice, and the key-target classes binding/vlan/numbers,
access-map/value, configuration/vlan-id, vlan-list/id). The
remaining **43 plain classes** (no key target, no choice/case in
chain) are IV + SR/TE eligible. Note: the two device-tracking
pref-limit classes are single-member enumerations {high}; their
SR/TE scenarios follow the standard op rotation and any degenerate
or duplicate variants are dropped by the dedupe gate and reported,
never padded.

GO classes (type from pyang wide facts, leaf must/when-free in
every case; "plain" = IV + SR/TE eligible):

Cef (19 GO, all under `/native/cef`):

- `/native/cef/table/consistency-check/ipv4/auto-repair/delay` — uint16 range 10..300 — plain (IV + SR/TE)
- `/native/cef/table/consistency-check/ipv4/auto-repair/holddown` — uint16 range 300..3000 — plain (IV + SR/TE)
- `/native/cef/table/consistency-check/ipv4/type/scan-ios-rib/scan-opt/count` — uint16 range 2..10000 — plain (IV + SR/TE)
- `/native/cef/table/consistency-check/ipv4/type/scan-ios-rib/scan-opt/period` — uint16 range 30..3600 — plain (IV + SR/TE)
- `/native/cef/table/consistency-check/ipv4/type/scan-lc-rp/scan-opt/count` — uint16 range 2..10000 — plain (IV + SR/TE)
- `/native/cef/table/consistency-check/ipv4/type/scan-lc-rp/scan-opt/period` — uint16 range 30..3600 — plain (IV + SR/TE)
- `/native/cef/table/consistency-check/ipv4/type/scan-rib-ios/scan-opt/count` — uint16 range 2..10000 — plain (IV + SR/TE)
- `/native/cef/table/consistency-check/ipv4/type/scan-rib-ios/scan-opt/period` — uint16 range 30..3600 — plain (IV + SR/TE)
- `/native/cef/table/consistency-check/ipv4/type/scan-rp-lc/scan-opt/count` — uint16 range 2..10000 — plain (IV + SR/TE)
- `/native/cef/table/consistency-check/ipv4/type/scan-rp-lc/scan-opt/period` — uint16 range 30..3600 — plain (IV + SR/TE)
- `/native/cef/table/consistency-check/ipv6/auto-repair/delay` — uint16 range 10..300 — plain (IV + SR/TE)
- `/native/cef/table/consistency-check/ipv6/auto-repair/holddown` — uint16 range 300..3000 — plain (IV + SR/TE)
- `/native/cef/table/consistency-check/ipv6/type/scan-ios-rib/scan-opt/count` — uint16 range 2..10000 — plain (IV + SR/TE)
- `/native/cef/table/consistency-check/ipv6/type/scan-ios-rib/scan-opt/period` — uint16 range 30..3600 — plain (IV + SR/TE)
- `/native/cef/table/consistency-check/ipv6/type/scan-lc-rp/scan-opt/count` — uint16 range 2..10000 — plain (IV + SR/TE)
- `/native/cef/table/consistency-check/ipv6/type/scan-lc-rp/scan-opt/period` — uint16 range 30..3600 — plain (IV + SR/TE)
- `/native/cef/table/consistency-check/ipv6/type/scan-rp-lc/scan-opt/count` — uint16 range 2..10000 — plain (IV + SR/TE)
- `/native/cef/table/consistency-check/ipv6/type/scan-rp-lc/scan-opt/period` — uint16 range 30..3600 — plain (IV + SR/TE)
- `/native/cef/table/rate-monitor-period` — uint8 range 1..60 — plain (IV + SR/TE)

Device-tracking (21 GO, all under `/native/device-tracking`):

- `/native/device-tracking/binding/down-lifetime/seconds` — uint32 range 1..86400 — choice/case in chain (IV-only)
- `/native/device-tracking/binding/max-entries/entry` — uint32 range 1..1000000 — plain (IV + SR/TE)
- `/native/device-tracking/binding/max-entries/mac-limit` — uint32 range 1..100000 — plain (IV + SR/TE)
- `/native/device-tracking/binding/max-entries/port-limit` — uint32 range 1..100000 — plain (IV + SR/TE)
- `/native/device-tracking/binding/max-entries/vlan-limit` — uint32 range 1..200000 — plain (IV + SR/TE)
- `/native/device-tracking/binding/reachable-lifetime/down-lifetime/seconds` — uint32 range 1..86400 — choice/case in chain (IV-only)
- `/native/device-tracking/binding/reachable-lifetime/stale-lifetime/seconds` — uint32 range 1..86400 — choice/case in chain (IV-only)
- `/native/device-tracking/binding/reachable-lifetime/seconds` — uint32 range 1..86400 — choice/case in chain (IV-only)
- `/native/device-tracking/binding/stale-lifetime/down-lifetime/seconds` — uint32 range 1..86400 — choice/case in chain (IV-only)
- `/native/device-tracking/binding/stale-lifetime/seconds` — uint32 range 1..86400 — choice/case in chain (IV-only)
- `/native/device-tracking/binding/vlan/numbers` — uint16 range 1..4096 — key-target (IV-only)
- `/native/device-tracking/export/oper-data` — enumeration {enable, disable} — plain (IV + SR/TE)
- `/native/device-tracking/policy/device-role-config` — enumeration {node, switch, router} — plain (IV + SR/TE)
- `/native/device-tracking/policy/limit/address-count` — uint16 range 1..32000 — plain (IV + SR/TE)
- `/native/device-tracking/policy/limit/address-count-config/address-count` — uint16 range 1..32000 — plain (IV + SR/TE)
- `/native/device-tracking/policy/limit/address-count-config/ipv4-per-mac/address-count` — uint16 range 1..1000 — plain (IV + SR/TE)
- `/native/device-tracking/policy/limit/address-count-config/ipv4-per-mac/pref-limit` — enumeration {high} — plain (IV + SR/TE)
- `/native/device-tracking/policy/limit/address-count-config/ipv6-per-mac/address-count` — uint16 range 1..1000 — plain (IV + SR/TE)
- `/native/device-tracking/policy/limit/address-count-config/ipv6-per-mac/pref-limit` — enumeration {high} — plain (IV + SR/TE)
- `/native/device-tracking/policy/tracking/enable-tracking/reachable-lifetime/seconds` — uint32 range 1..86400 — choice/case in chain (IV-only)
- `/native/device-tracking/tracking/retry-interval` — uint16 range 1..3600 — plain (IV + SR/TE)

Vlan (14 GO, all under `/native/vlan`):

- `/native/vlan/access-log/maxflow` — uint16 range 0..2048 — plain (IV + SR/TE)
- `/native/vlan/access-log/ratelimit` — uint16 range 10..5000 — plain (IV + SR/TE)
- `/native/vlan/access-log/threshold` — uint32 range 0..2147483647 — plain (IV + SR/TE)
- `/native/vlan/access-map/action` — enumeration {drop, forward} — plain (IV + SR/TE)
- `/native/vlan/access-map/value` — uint16 range 0..65535 — key-target (IV-only)
- `/native/vlan/configuration/member/evpn-instance/evpn-instance` — uint16 range 1..65535 — plain (IV + SR/TE)
- `/native/vlan/configuration/member/evpn-instance/vni` — uint32 range 4096..16777215 — plain (IV + SR/TE)
- `/native/vlan/configuration/member/vni` — uint32 range 4096..16777215 — plain (IV + SR/TE)
- `/native/vlan/configuration/vlan-id` — uint16 range 1..4094 — key-target (IV-only)
- `/native/vlan/filter/vlan-lists` — uint16 range 1..4094 — plain (IV + SR/TE)
- `/native/vlan/internal/allocation/policy` — enumeration {ascending, descending} — plain (IV + SR/TE)
- `/native/vlan/vlan-list/id` — uint16 range 1..4094 — key-target (IV-only)
- `/native/vlan/vlan-list/state` — enumeration {active, suspend} — plain (IV + SR/TE)
- `/native/vlan/vlan-list/uni-vlan` — enumeration {community, isolated} — plain (IV + SR/TE)

## 2. Reservations (holdout first)

Train key-dummy contexts: names EXP76A / EXP76B / EXP76C,
process-id dummy 1–3, ip 10.2.2.2 / 10.2.2.3 (the generic
`_dummy_for`/`_key_dummies` logic fills each list key from its
pyang type — vlan `access-map`/`configuration` key draws the
context name where its key type is a string, numeric keys draw
the pid or the range floor). Holdout-v76 is generated BEFORE any
train part, from NEW reservation material only: name HOLD76VC,
pid 7600, ip 10.98.0.1, plus the disjoint holdout value pools of
the established `_values_for` pattern (range classes: bad a−2,
valids drawn from the reserved interior points; enumeration
classes: bad "not-a-real-value", first member as valid). For GO
classes whose chain-built state is identical under the train and
holdout contexts (no list ancestor, or list keys with
context-invariant dummies — most cef classes and several
device-tracking/vlan classes), disjointness rests on the disjoint
value pools plus the zero-prompt-overlap gate (any holdout prompt
colliding with a prior file aborts the build; independently
verified); those classes are enumerated in
`verify_v76_holdout.py` as CTX_INVARIANT_PATHS (the v72 pattern).
Reserved holdout pools from earlier tranches (the 20,220
reserved-list interface facts, the 2,300 reserved-hash
non-interface facts) stay holdout-only and are NOT used here —
holdout-v76 reservations are fresh v76 material.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v76** — IV + SR/TE from the §2 reservations only,
   split `held_out_v76`, zero prompt overlap against every
   v1–v75 file, gated in-generator.
2. **IV cef+device-tracking+vlan** — the §1 classes, each with
   matched train-context cases (range: both boundary bads +
   valids split across two contexts; enumeration: bad + all
   members).
3. **SR/TE cef+device-tracking+vlan** — paired
   state_reconstruction / typed_edit over the 43 eligible classes,
   op rotation set/add/unset by class index, 4 variants each.
4. **Finalize** — additions assembly, manifest_v76_addendum with
   strict coverage before/after, BUILD_V76_LOG completion, git
   freeze check on v1–v75 files.

Every batch: generate → yangson arbitration (validate4, drops
reported never relabeled) → prompt dedupe → independent
verification (fresh checker per batch) → BUILD_V76_LOG.md entry →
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
  and now also for Cisco-IOS-XE-mdns-gateway (this plan §1: the
  vlan configuration-entry mdns-sd subtree). Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v76

With v76 the cef, device-tracking and vlan trees have IV/SR/TE
depth over all 54 yangson-arbitrable classes probed in §1. Next:
RS profiles over the v76 range classes (v77, the v74→v75 pattern),
cross-family compositions, or new arbitrable ground. Training
stays held until Avinash says run it; the future run's base model
is NOT Qwen (US model, "Thinking Systems Inkling 2 Mini", name as
he stated it). (The full-corpus Tinker run launched 2026-12-04 at
Avinash's direct word in chat is separate work, observed running
and left untouched by this job; this tranche does no training,
$0 spend.)
