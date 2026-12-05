# Corpus v90 plan — DEPTH tranche 88 (IV + SR/TE, final smaller-subtree sweep: 36 tail trees)

Status: written 2026-12-05 BEFORE any v90 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v88/v89 closed the
errdisable/pnp/system/mac/service-template/mac-address-table/
username trees and named the next frontier as the 71 further GO
classes in smaller subtrees remaining from the v88 §1 probe. This
tranche takes ALL of that remaining supply in one final sweep, with
a FRESH inventory + probe session (2026-12-05, this plan §1):
**148 candidates inventoried across all remaining smaller /native
subtrees (scoped-module filter, covered trees excluded), 65 GO /
83 NO-GO, plus 2 PRE_EXCLUDED; for the 36 chosen trees (every tree
with at least one GO class): 85 candidates, 65 GO / 18 NO-GO, plus
2 PRE_EXCLUDED** (§1). The chosen trees are the tail of the
/native tree — alarm-contact, arp, authentication, boot,
device-sensor, eap, enable, energywise, fabric, facility-alarm,
fhrp, file, hw-switch, iox, key, l2, l2protocol-tunnel, l2tp-class,
l2vpn-config, mab, macro, network-clock, network-policy-v2,
port-channel, rep, sampler, service-group, stack-mac, stack-power,
standby, subscriber-config, switch, switch-global-config,
tacacs-server, time-range and transport-map — none of which has
ever had IV/SR/TE/RS depth (PM breadth only, v5/v6). RS profiles
over this ground are deferred to v91 (the v88→v89 pattern). No
Codex gate. Corpus v1–v89 files are FROZEN. All v90 work lands as
new files: `gen_corpus_v90.py`, `corpus/parts_v90/`,
`corpus/instances_v90/`, `corpus/train_v90_additions.jsonl`,
`corpus/dev_v90_additions.jsonl`, `corpus/holdout_v90.jsonl`,
`corpus/BUILD_V90_LOG.md`, `corpus/manifest_v90_addendum.json`,
`verify_v90_holdout.py`, `verify_v90_iv.py`, `verify_v90_srte.py`
(+ `verify_v90_common.py`).

Method is v88's, unchanged: facts ONLY from pyang (wide load via
`gen_corpus_v4.wide_facts`); verdicts ONLY from yangson against the
scoped library (`scoped-library.json`, 64 modules, UNMODIFIED —
blocker B1 stands: BGP/RIP PM-only). States are built by a generic
chain-driven builder (the v49/v53/v57/v74/v76/v78/v80/v84/v86/v88
pattern: each class carries its pyang schema chain —
containers/lists/keys, choice and case nodes elided in instance
JSON exactly as yangson expects — and states are built by walking
the chain, qualifying each node's JSON key iff its defining
module differs from its parent's). Intended labels yangson
disagrees with are DROPPED and reported, never relabeled. Every
batch is verified by fresh independent checker code
(`verify_v90_*.py`). PV is skipped (NO_RENDERER).

One eligibility refinement, disclosed here: the three
single-member enumeration GO classes (facility-alarm
exceed-action, facility-alarm severity, fhrp vrrp) are IV-only in
this tranche — an SR/TE set/add/unset over a one-member value pool
is degenerate (old == new), and every prior tranche's SR/TE supply
had no single-member enumeration (noted explicitly in the v88
plan §1). No class is dropped by this: all three keep full IV
depth plus holdout IV.

Baseline (verified 2026-12-05 by line count): corpus total
**112,973 train**, dev (incl. base) 5,417, holdouts total 13,427.
Coverage after v89 (strict, v3_coverage.py): **75,104 raw /
39,768 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 75,104 = 97.5% of the goal). This is a DEPTH tranche over
leaves already PM-evidenced, so coverage is expected to stay
~flat — the gain is instance-family depth, reported as such.

## 1. Yangson arbitration probes (run pre-generation, 2026-12-05)

Inventory: candidates are the wide pyang facts (via
`gen_corpus_v4.wide_facts`) with a range or enumeration type, no
must/when, no union, whose leaf is defined by a module present in
the scoped library, under a `/native` second-level subtree never
depth-covered in v22–v89 (the covered trees — router, policy,
crypto, snmp-server, aaa, flow, parameter-map, l2vpn, mpls,
segment-routing, cts, object-group, monitor, radius, tacacs, cef,
device-tracking, vlan, domain, hw-module, redundancy,
radius-server, ldap, access-session, clock, snmp, login, identity,
user-name, archive, exception, memory, process, scheduler,
service, buffers, errdisable, pnp, system, mac, service-template,
mac-address-table, username — and the large interface / ip / ipv6
trees are excluded). The full fresh inventory measured 148
candidates in the remaining smaller subtrees (146 buildable + 2
whose value pools the established `_values_for` derivation cannot
build). Every buildable candidate was probed FRESH in this
session with yangson against the scoped library (via
`validate_instances.py`; states built by the chain-driven builder
with a probe context): per class one valid value (first train
valid) and one bad value (first train bad), 296 instances in
total. **65 classes arbitrated exactly as intended** (valid
accepted; bad rejected with an error citing the target leaf);
**83 NO-GO** across the full inventory, excluded at plan time
wherever they fall. For the 36 chosen trees: 85 candidates,
**65 GO / 18 NO-GO**, plus **2 PRE_EXCLUDED** (the NO_GO and
PRE_EXCLUDED sets in `gen_corpus_v90.py`). The NO-GO classes in
the unchosen trees (openflow 11, mdns-sd 9, nat64 6, pfr 6,
service-insertion 6, avc 3, call-home 3, ntp 3, otv 3,
pseudowire-class 3, sccp-config 3, service-export 3, access-list
1, memory-size 1, mgmt-traffic 1, rmon 1, security 1, vtp 1 —
65 classes) are documented here as the exhausted tail: every one
failed arbitration in the same member/chain shapes as the
earlier B1 NO-GO sets (the chain-built state is rejected before
the target leaf's own constraint is reached, or the bad value is
not rejected at the target node). No class was relabelled and no
state was enriched to rescue a class — the v53/v55/v61/v76/v78/
v84/v86/v88 discipline.

SR/TE eligibility (the v49 §3 filter, plus the single-member
refinement above): the target leaf is a list key in 9 GO classes
and a further 15 GO classes carry a choice/case node in their
chain — those **24 classes are IV-only**, disclosed, not padded;
the 3 single-member enumerations are also IV-only (above). The
remaining **38 plain classes** (no key target, no choice/case in
chain, value pool of at least two) are IV + SR/TE eligible. All
65 GO classes are plain `leaf` kind.

GO classes (type from pyang wide facts, leaf must/when-free in
every case; "plain" = IV + SR/TE eligible). Long enumerations are
shown with member count and first/last members — the exact member
lists are the pyang facts the generator derives at runtime:

alarm-contact (3 GO):

- `/native/alarm-contact/name` — uint8 range 1..4 — IV-only (key target)
- `/native/alarm-contact/severity` — enumeration {critical, major, minor} — plain
- `/native/alarm-contact/trigger` — enumeration {open, closed} — plain

arp (1 GO):

- `/native/arp/arp-entry/arp-type` — enumeration {ARPA, SAP, SMDS, SNAP, SRP-A, SRP-B} — plain

authentication (1 GO):

- `/native/authentication/critical/recovery/delay` — uint32 range 1..10000 — plain

boot (3 GO):

- `/native/boot/enable-break-per-switch/enable-break/switch` — uint8 range 1..16 — IV-only (key target)
- `/native/boot/manual/switch` — uint8 range 1..9 — plain
- `/native/boot/system/switch/switch-number/range` — uint8 range 1..16 — IV-only (key target)

device-sensor (1 GO):

- `/native/device-sensor/tlv/limit` — uint16 range 1..1024 — plain

eap (3 GO):

- `/native/eap/method/fast/profile/local-key/type` — enumeration {0, 7, 6} — plain
- `/native/eap/method/fast/profile/pac-password/type` — enumeration {0, 7, 6} — plain
- `/native/eap/method/fast/profile/pac-ttl` — uint32 range 1..700000000 — plain

enable (2 GO):

- `/native/enable/last-resort` — enumeration {password, succeed} — plain
- `/native/enable/secret/type` — enumeration {0, 4, 5, 8, 9} — plain

energywise (1 GO):

- `/native/energywise/domain/security/shared-secret/zero/protocol/udp/port` — uint16 range 1..65000 — plain

fabric (1 GO):

- `/native/fabric/switching-mode/allow/truncated/threshold` — uint8 range 1..9 — IV-only (choice/case in chain)

facility-alarm (2 GO):

- `/native/facility-alarm/exceed-action` — enumeration {shutdown} — IV-only (single-member enumeration)
- `/native/facility-alarm/severity` — enumeration {critical} — IV-only (single-member enumeration)

fhrp (1 GO):

- `/native/fhrp/version/vrrp` — enumeration {v3} — IV-only (single-member enumeration)

file (2 GO):

- `/native/file/privilege` — uint8 range 1..15 — plain
- `/native/file/prompt` — enumeration {quiet, alert, noisy} — plain

hw-switch (1 GO):

- `/native/hw-switch/switch/switch-number/switch-number` — uint8 range 1..9 — IV-only (key target)

iox (1 GO):

- `/native/iox/switch` — uint8 range 1..16 — plain

key (1 GO):

- `/native/key/chain/key/key-string/encryption` — enumeration {0, 6, 7} — plain

l2 (3 GO):

- `/native/l2/vfi/bridge-domain` — uint16 range 1..16384 — plain
- `/native/l2/vfi/mode` — enumeration {autodiscovery, manual, point-to-point} — plain
- `/native/l2/vfi/neighbor/encapsulation` — enumeration {l2tpv3, mpls} — plain

l2protocol-tunnel (2 GO):

- `/native/l2protocol-tunnel/cos` — uint8 range 0..7 — plain
- `/native/l2protocol-tunnel/global/drop-threshold` — uint16 range 100..20000 — plain

l2tp-class (1 GO):

- `/native/l2tp-class/password/encryption` — enumeration {0, 7} — plain

l2vpn-config (1 GO):

- `/native/l2vpn-config/connect/connect-config/source-interface/source-service-instance-id/destination-interface/destination-service-instance-id` — uint16 range 1..8000 — IV-only (choice/case in chain)

mab (3 GO):

- `/native/mab/request/format/attribute/one/groupsize/case` — enumeration {lowercase, uppercase} — plain
- `/native/mab/request/format/attribute/one/groupsize/separator` — enumeration {-, ., :} — plain
- `/native/mab/request/format/attribute/two/type` — enumeration {0, 7, 6} — plain

macro (1 GO):

- `/native/macro/auto/execute/builtin/smart-port-configuration` — enumeration {13 members, CISCO_AP_AUTO_SMARTPORT … MS_VIDEO_CONF_AUTO_SMARTPORT} — plain

network-clock (6 GO):

- `/native/network-clock/input-source-list/interface/CEM-ACR` — uint8 range 0..255 — IV-only (choice/case in chain)
- `/native/network-clock/input-source-list/interface/Loopback` — uint32 range 0..2147483647 — IV-only (choice/case in chain)
- `/native/network-clock/input-source-list/interface/MFR` — uint32 range 0..2147483647 — IV-only (choice/case in chain)
- `/native/network-clock/input-source/interface/CEM-ACR` — uint8 range 0..255 — IV-only (choice/case in chain)
- `/native/network-clock/input-source/interface/Loopback` — uint32 range 0..2147483647 — IV-only (choice/case in chain)
- `/native/network-clock/input-source/interface/MFR` — uint32 range 0..2147483647 — IV-only (choice/case in chain)

network-policy-v2 (7 GO):

- `/native/network-policy-v2/profile-v2/profile-id` — uint32 range 1..4294967295 — IV-only (key target)
- `/native/network-policy-v2/profile-v2/voice-signaling/vlan/dot1p/cos` — uint8 range 0..7 — IV-only (choice/case in chain)
- `/native/network-policy-v2/profile-v2/voice-signaling/vlan/dot1p/dscp` — uint8 range 0..63 — IV-only (choice/case in chain)
- `/native/network-policy-v2/profile-v2/voice-signaling/vlan/vlan-id-parameters/vlan-id` — uint16 range 1..4094 — IV-only (choice/case in chain)
- `/native/network-policy-v2/profile-v2/voice/vlan/dot1p/cos` — uint8 range 0..7 — IV-only (choice/case in chain)
- `/native/network-policy-v2/profile-v2/voice/vlan/dot1p/dscp` — uint8 range 0..63 — IV-only (choice/case in chain)
- `/native/network-policy-v2/profile-v2/voice/vlan/vlan-id-parameters/vlan-id` — uint16 range 1..4094 — IV-only (choice/case in chain)

port-channel (1 GO):

- `/native/port-channel/load-balance/load-balance` — enumeration {19 members, dst-ip … vlan-src-mixed-ip-port} — plain

rep (1 GO):

- `/native/rep/admin/vlan/name` — uint16 range 2..4094 — IV-only (key target)

sampler (3 GO):

- `/native/sampler/mode/deterministic/out-of` — uint16 range 2..32768 — plain
- `/native/sampler/mode/hash/out-of` — uint16 range 1..65535 — plain
- `/native/sampler/mode/random/out-of` — uint16 range 2..32768 — plain

service-group (1 GO):

- `/native/service-group/group-id` — uint16 range 1..65532 — IV-only (key target)

stack-mac (1 GO):

- `/native/stack-mac/persistent/timer` — uint8 range 0..60 — plain

stack-power (1 GO):

- `/native/stack-power/switch/switch-id` — uint8 range 1..8 — IV-only (key target)

standby (1 GO):

- `/native/standby/redirects-config/redirect-enable-disable/redirects` — enumeration {enable, disable} — IV-only (choice/case in chain)

subscriber-config (2 GO):

- `/native/subscriber-config/policy/recording/rules-limit/rules/limit` — uint8 range 0..100 — plain
- `/native/subscriber-config/redundancy/bulk/limit/time` — uint32 range 1..3000 — plain

switch (2 GO):

- `/native/switch/number` — uint8 range 1..16 — IV-only (key target)
- `/native/switch/provision` — enumeration {96 members, ws-c2960x-24pd-l … c9500-24y4c} — plain

switch-global-config (1 GO):

- `/native/switch-global-config/switch/stack-speed` — enumeration {high, low} — plain

tacacs-server (1 GO):

- `/native/tacacs-server/key/encryption` — enumeration {0, 6, 7} — plain

time-range (1 GO):

- `/native/time-range/absolute/start/year` — uint16 range 1993..2035 — plain

transport-map (1 GO):

- `/native/transport-map/type/persistent/persistent-type-name/persistent-type` — enumeration {webui, ssh, telnet} — plain

NO-GO classes in the chosen trees (18, excluded at plan time —
probe kept-counts shown; 0/2 = both probe instances rejected
before/at the target leaf, 1/2 = one probe instance did not
arbitrate as intended):

- `/native/arp/vrf/arp-entry/arp-type` — enumeration {ARPA, SAP, SMDS, SNAP, SRP-A, SRP-B} — kept 0/2
- `/native/device-sensor/filter-list/cdp/list/tlv/name-list` — enumeration {23 members} — kept 1/2 (leaf-list)
- `/native/device-sensor/filter-list/dhcp/list/option/name-list` — enumeration {121 members} — kept 1/2 (leaf-list)
- `/native/device-sensor/filter-list/dhcpv6/list/option/name-list` — enumeration {36 members} — kept 1/2 (leaf-list)
- `/native/device-sensor/filter-list/lldp/list/tlv/name-list` — enumeration {9 members} — kept 1/2 (leaf-list)
- `/native/l2/vfi/neighbor/vc-id` — uint64 range 1..4294967295 — kept 1/2
- `/native/l2tp-class/hello` — uint16 range 0..1000 — kept 0/2
- `/native/l2vpn-config/connect/connect-config/source-interface/source-service-instance-id/service-instance-id` — uint16 range 1..8000 — kept 0/2
- `/native/network-clock/input-source-synce/interface/CEM-ACR` — uint8 range 0..255 — kept 0/2
- `/native/network-clock/input-source-synce/interface/Loopback` — uint32 range 0..2147483647 — kept 0/2
- `/native/network-clock/input-source-synce/interface/MFR` — uint32 range 0..2147483647 — kept 0/2
- `/native/network-clock/quality-level/ql-val-list/interface/CEM-ACR` — uint8 range 0..255 — kept 0/2
- `/native/network-clock/quality-level/ql-val-list/interface/Loopback` — uint32 range 0..2147483647 — kept 0/2
- `/native/network-clock/quality-level/ql-val-list/interface/MFR` — uint32 range 0..2147483647 — kept 0/2
- `/native/port-channel/load-balance/extended/extended` — enumeration {dst-ip, dst-mac, dst-port, ipv6-label, l3-proto, src-ip, src-mac, src-port} — kept 1/2
- `/native/port-channel/swport/load-balance/extended` — enumeration {dst-ip, dst-mac, dst-port, ipv6-label, l3-proto, src-ip, src-mac, src-port} — kept 0/2
- `/native/port-channel/swport/load-balance/load-balance` — enumeration {12 members} — kept 0/2
- `/native/tacacs-server/timeout` — uint16 range 1..1000 — kept 0/2

Generator bring-up amendment (pre-generation, 2026-12-05, the
v88 e700d616 precedent): the first `classes()` draft omitted the
§1 scoped-module filter and derived 100 classes by prefix alone
— the extra 35 are tail-tree leaves defined by modules absent
from the scoped library (chiefly the network-clock
interface-variant leaves), which the probe inventory never
counted. `gen_corpus_v90.py` now applies the §1 filter exactly as
probed (`defining_module(stmt)` in the scoped-library module set;
a concrete full path with no stmt does not claim its transp, the
probe's own rule), and the class table verifies at **65 classes /
38 SR/TE-eligible**, with PRE_EXCLUDED exactly the two classes
named below. No §1 GO/NO-GO/PRE set changed.

Two further candidates in the chosen trees are **PRE_EXCLUDED**
at plan time (the PRE_EXCLUDED mechanism in
`gen_corpus_v90.py`, disclosed here):

- `/native/l2tp-class/cookie/size` and
  `/native/mab/request/format/attribute/one/groupsize/size` —
  their pyang types carry range forms whose value pools the
  established `_values_for` derivation cannot build (the
  v84/v86/v88 precedent).

## 2. Reservations (holdout first)

Train key-dummy contexts: names EXP90A / EXP90B / EXP90C,
process-id dummy 1–3, ip 10.2.2.2 / 10.2.2.3 (the generic
`_dummy_for`/`_key_dummies` logic fills each list key from its
pyang type). Holdout-v90 is generated BEFORE any train part, from
NEW reservation material only: name HOLD90TAIL, pid 9000, ip
10.90.0.1, plus the disjoint holdout value pools of the
established `_values_for` pattern (range classes: bad a−2,
valids drawn from the reserved interior points; enumeration
classes: bad "not-a-real-value", first member as valid). For GO
classes whose chain-built state is identical under the train and
holdout contexts (no list ancestor, or list keys with
context-invariant dummies), disjointness rests on the disjoint
value pools plus the zero-prompt-overlap gate (any holdout prompt
colliding with a prior file aborts the build; independently
verified); those classes are enumerated in
`verify_v90_holdout.py` as CTX_INVARIANT_PATHS (the v72/v78/v84/
v86/v88 pattern), computed by direct state comparison under both
contexts at generator bring-up. One disclosed consequence of the
established pattern: the enumeration holdout valid is the first
member, whose train IV case carries the identical prompt for a
context-invariant class — that train record is removed by the
train-side dedupe gate and reported as a dedupe, never padded
(the v80/v84/v86/v88 precedent). Reserved holdout pools from
earlier tranches (the 20,220 reserved-list interface facts, the
2,300 reserved-hash non-interface facts) stay holdout-only and
are NOT used here — holdout-v90 reservations are fresh v90
material.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v90** — IV + SR/TE from the §2 reservations only,
   split `held_out_v90`, zero prompt overlap against every
   v1–v89 file, gated in-generator.
2. **IV tail trees** — the §1 classes, each with matched
   train-context cases (range: both boundary bads + valids split
   across two contexts; enumeration: bad + all members).
3. **SR/TE tail trees** — paired state_reconstruction /
   typed_edit over the 38 eligible classes, op rotation
   set/add/unset by class index, 4 variants each.
4. **Finalize** — additions assembly, manifest_v90_addendum with
   strict coverage before/after, BUILD_V90_LOG completion, git
   freeze check on v1–v89 files.

Split quotas: v88 used quota 26 for ~620 generated records and
v90's expected yield is larger (~890 generated before dedupe:
IV ~580, SR/TE ~304), so the v88 quotas are carried unchanged
and applied per batch with the v4 group-ordered rule:
**IV quota 26, SR/TE quota 26**. The realized splits are stated
in BUILD_V90_LOG.md.

Every batch: generate → yangson arbitration (validate4, drops
reported never relabeled) → prompt dedupe → independent
verification (fresh checker per batch) → BUILD_V90_LOG.md entry →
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
  Cisco-IOS-XE-multicast:pimstdmib member — v84 §1), for
  all 19 buffers candidates (v86 §1), and for the four mac
  NO-GO classes and two system mmode NO-GO classes (v88 §1).
  This plan §1 adds the full-inventory NO-GO set (83 classes
  across the remaining smaller subtrees, same member/key-dummy/
  choice failure shapes). Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v90

With v90 the 36 tail trees have IV/SR/TE depth over all 65
yangson-arbitrable classes probed in §1 (38 with SR/TE; the 24
key-target/choice classes and the 3 single-member enumerations
keep IV only). Next: RS profiles over the v90 range classes
(v91, the v88→v89 pattern). After v91 the smaller-subtree
arbitrable supply is exhausted on the current probe map: what
remains is the NO-GO/PRE_EXCLUDED sets above, the large
interface/ip/ipv6 trees, cross-family compositions, or a scoped
library extension (B1 — re-validating all prior verdicts, held).
Training stays held until Avinash says run it; the future run's
base model is NOT Qwen (US model, "Thinking Systems Inkling 2
Mini", name as he stated it). (The full-corpus Tinker run
launched 2026-12-04 at Avinash's direct word in chat is separate
work, observed and left untouched by this job; this tranche does
no training, $0 spend.)
