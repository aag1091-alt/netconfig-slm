# Corpus v78 plan — DEPTH tranche 76 (IV + SR/TE, domain + hw-module + redundancy trees)

Status: written 2026-12-05 BEFORE any v78 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v77 closed the cef /
device-tracking / vlan trees and left the frontier at "cross-family
compositions, or new arbitrable ground". This tranche opens NEW
arbitrable ground: a fresh inventory + probe session (2026-12-05,
this plan §1) enumerated every `/native` second-level subtree that
(a) has constrained facts under the established §1 filter, (b) is
defined by modules PRESENT in the scoped library, and (c) has never
had IV/SR/TE/RS depth in v22–v77. The probe arbitrated 333
candidates across 60+ never-covered subtrees: **285 GO / 48 NO-GO**
(plus 6 pre-excluded multi-part-range classes whose value pools the
established `_values_for` derivation cannot build). The largest
3-tree arbitrable supply is `/native/domain/` (Cisco-IOS-XE-native),
`/native/hw-module/` (Cisco-IOS-XE-native + Cisco-IOS-XE-switch)
and `/native/redundancy/` (Cisco-IOS-XE-native): **58 candidates,
51 GO**. All three trees have PM breadth only (v5/v6) and never
IV/SR/TE/RS depth. RS profiles over this ground are deferred to
v79 (the v76→v77 pattern). No Codex gate. Corpus v1–v77 files are
FROZEN. All v78 work lands as new files: `gen_corpus_v78.py`,
`corpus/parts_v78/`, `corpus/instances_v78/`,
`corpus/train_v78_additions.jsonl`, `corpus/dev_v78_additions.jsonl`,
`corpus/holdout_v78.jsonl`, `corpus/BUILD_V78_LOG.md`,
`corpus/manifest_v78_addendum.json`, `verify_v78_holdout.py`,
`verify_v78_iv.py`, `verify_v78_srte.py` (+ `verify_v78_common.py`).

Method is v76's, unchanged: facts ONLY from pyang (wide load via
`gen_corpus_v4.wide_facts`); verdicts ONLY from yangson against the
scoped library (`scoped-library.json`, 64 modules, UNMODIFIED —
blocker B1 stands: BGP/RIP PM-only). States are built by a generic
chain-driven builder (the v49/v53/v57/v74/v76 pattern: each class
carries its pyang schema chain — containers/lists/keys, choice and
case nodes elided in instance JSON exactly as yangson expects —
and states are built by walking the chain, qualifying each node's
JSON key iff its defining module differs from its parent's).
Intended labels yangson disagrees with are DROPPED and reported,
never relabeled. Every batch is verified by fresh independent
checker code (`verify_v78_*.py`). PV is skipped (NO_RENDERER).

Baseline (verified 2026-12-05 by line count): corpus total
**108,398 train**, dev (incl. base) 4,970, holdouts total 11,936.
Coverage after v77 (strict, v3_coverage.py): **75,085 raw /
39,749 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 75,085 = 97.4% of the goal). This is a DEPTH tranche over
leaves already PM-evidenced, so coverage is expected to stay
~flat — the gain is instance-family depth, reported as such.

## 1. Yangson arbitration probes (run pre-generation, 2026-12-05)

Inventory: second-level `/native` subtrees never depth-covered in
v22–v77 whose candidate leaves are defined by in-library modules
include radius-server (17 candidates), ldap (9), snmp (17 —
distinct from the v30-covered snmp-server tree), access-session
(10), clock (14), login (13), identity (12), user-name (10),
domain (18), hw-module (21), redundancy (19) and dozens of smaller
native/switch trees. Known absent-from-library (B1, skipped):
bgp, rip, eigrp, nhrp, ip (Cisco-IOS-XE-ip), umbrella,
mdns-gateway, template, voice, line, controller, alarm-profile,
diagnostic, bridge-domain, ethernet CFM/OAM, logging, route-map;
vrf skipped (VRF_DEF_MUST out of scope). All 333 filter-passing
candidates in the inventoried subtrees were probed FRESH in this
session with yangson against the scoped library (via
`validate_instances.py`; states built by the chain-driven builder
with a probe context): per class one valid value (first train
valid) and one bad value (first train bad), 666 instances.
**285 classes arbitrated exactly as intended** (valid accepted;
bad rejected with an error citing the target leaf); **48 NO-GO**
across the full inventory, excluded at plan time wherever they
fall. For the three chosen trees: 58 candidates, **51 GO / 7
NO-GO** (the NO_GO set in `gen_corpus_v78.py`):

- `/native/domain/vrf/master/class/match/dscp/policy` — the
  chain-built state fails with RawTypeError on the `class` list
  key `sequence` (the builder's context-name dummy fills the
  two-key `class` list entry and yangson expects a uint16
  sequence value before the target leaf is reached).
- `/native/hw-module/slot/port-group/range/select-speed/speed`
  and `/native/hw-module/switch/slot/port-group/range/select-speed/speed`
  — the `range` list key `range-value` is a pattern-typed string
  (port-range pattern); the context-name dummy fails that pattern
  with YangTypeError before the target leaf is reached.
- `/native/hw-module/subslot/breakout/none/port/all` —
  RawMemberError on the `breakout` member of the `subslot` entry.
- `/native/hw-module/subslot/ethernet/mode` — the `subslot` list
  key `subslot-number` is a length-constrained string; the
  context-name dummy fails its length with YangTypeError.
- `/native/redundancy/application/redundancy/group/track/decrement`
  — RawMemberError on the `Cisco-IOS-XE-track:track` member
  (Cisco-IOS-XE-track is absent from the scoped library — the B1
  situation).
- `/native/redundancy/interchassis/group/group-number` —
  RawTypeError: yangson expects a uint64 value for the
  `group-number` key leaf itself; the chain builder's key handling
  does not arbitrate this key-target class.

No class was relabelled and no state was enriched to rescue a
class — the v53/v55/v61/v76 discipline.

SR/TE eligibility (the v49 §3 filter): the target leaf is a list
key in 14 GO classes, and 10 further GO classes carry a
choice/case node in their chain — those **24 classes are
IV-only** here, disclosed, not padded (nearly all hw-module
classes are key-target or choice-chain; the redundancy protocol
classes carry choice chains). The remaining **27 plain classes**
(no key target, no choice/case in chain) are IV + SR/TE eligible.
Note: three GO classes are single-member enumerations
(domain mitigation-mode {aggressive}, hw-module uplink mode
{shared-backplane}, hw-module switch network-module mode {50G} —
the last is IV-only anyway); their SR/TE scenarios follow the
standard op rotation and any degenerate or duplicate variants
are dropped by the dedupe gate and reported, never padded.

GO classes (type from pyang wide facts, leaf must/when-free in
every case; "plain" = IV + SR/TE eligible):

Domain (17 GO, all under `/native/domain`):

- `/native/domain/vrf/border/advanced/monitor-cache-percent` — uint8 range 1..100 — plain (IV + SR/TE)
- `/native/domain/vrf/border/password/encryption` — enumeration {0, 7} — plain (IV + SR/TE)
- `/native/domain/vrf/master/advanced/byte-loss-threshold` — uint16 range 0..5600 — plain (IV + SR/TE)
- `/native/domain/vrf/master/advanced/channel-unreachable-timer` — uint16 range 1..65535 — plain (IV + SR/TE)
- `/native/domain/vrf/master/advanced/minimum-mask-length` — uint8 range 1..32 — plain (IV + SR/TE)
- `/native/domain/vrf/master/advanced/mitigation-mode` — enumeration {aggressive} — plain (IV + SR/TE)
- `/native/domain/vrf/master/advanced/packet-loss-threshold` — uint8 range 1..100 — plain (IV + SR/TE)
- `/native/domain/vrf/master/advanced/smart-probes/destination-port` — uint16 range 1..65535 — plain (IV + SR/TE)
- `/native/domain/vrf/master/advanced/smart-probes/source-port` — uint16 range 1..65535 — plain (IV + SR/TE)
- `/native/domain/vrf/master/advanced/syslog/tca-time-min` — uint32 range 30..36000 — plain (IV + SR/TE)
- `/native/domain/vrf/master/advanced/tcp/mc-port` — uint16 range 1..65535 — plain (IV + SR/TE)
- `/native/domain/vrf/master/advanced/threshold-variance` — uint8 range 0..100 — plain (IV + SR/TE)
- `/native/domain/vrf/master/advanced/traffic-class-ageout-timer/interval` — uint16 range 5..65535 — plain (IV + SR/TE)
- `/native/domain/vrf/master/advanced/traffic-class-ageout-timer/interval-unit` — enumeration {hours, minutes} — plain (IV + SR/TE)
- `/native/domain/vrf/master/load-balance/advanced/match/dscp/policy` — enumeration {best-effort, bulk-data, custom, low-latency-data, real-time-video, scavenger, voice} — plain (IV + SR/TE)
- `/native/domain/vrf/master/password/encryption` — enumeration {0, 7} — plain (IV + SR/TE)
- `/native/domain/vrf/master/transit` — uint8 range 1..64 — choice/case in chain (IV-only)

Hw-module (17 GO, all under `/native/hw-module`):

- `/native/hw-module/breakout-cnfg/module/module-number` — uint8 range 1..31 — key-target (IV-only)
- `/native/hw-module/breakout-cnfg/module/port/port-number` — uint8 range 1..32 — key-target (IV-only)
- `/native/hw-module/breakout-cnfg/module/port/switch/switch-number` — uint8 range 1..32 — key-target (IV-only)
- `/native/hw-module/breakout-cnfg/range/start-endport/end-port` — uint8 range 1..64 — key-target (IV-only)
- `/native/hw-module/breakout-cnfg/range/start-endport/start-port` — uint8 range 1..64 — key-target (IV-only)
- `/native/hw-module/breakout/port-number` — uint8 range 1..32 — key-target (IV-only)
- `/native/hw-module/slot/port-group/single-port-group/port-group-value` — uint8 range 1..32 — key-target (IV-only)
- `/native/hw-module/slot/port-group/single-port-group/select/speed` — enumeration {10G, 25G, 40G, 50G} — choice/case in chain (IV-only)
- `/native/hw-module/switch/breakout/port` — uint8 range 1..64 — choice/case in chain (IV-only)
- `/native/hw-module/switch/breakout/range/start-endport/end-port` — uint8 range 1..64 — key-target (IV-only)
- `/native/hw-module/switch/breakout/range/start-endport/start-port` — uint8 range 1..64 — key-target (IV-only)
- `/native/hw-module/switch/network-module/mode/mode` — enumeration {50G} — key-target (IV-only)
- `/native/hw-module/switch/network-module/network-module` — enumeration {C9350-NM-8Y} — key-target (IV-only)
- `/native/hw-module/switch/slot/port-group/single-port-group/port-group-value` — uint8 range 1..32 — key-target (IV-only)
- `/native/hw-module/switch/slot/port-group/single-port-group/select/speed` — enumeration {10G, 25G, 40G, 50G} — choice/case in chain (IV-only)
- `/native/hw-module/switch/switch-number` — uint8 range 1..8 — key-target (IV-only)
- `/native/hw-module/uplink/mode` — enumeration {shared-backplane} — plain (IV + SR/TE)

Redundancy (17 GO, all under `/native/redundancy`):

- `/native/redundancy/application/redundancy/dampening` — uint16 range 100..10000 — plain (IV + SR/TE)
- `/native/redundancy/application/redundancy/group/id` — uint8 range 1..2 — key-target (IV-only)
- `/native/redundancy/application/redundancy/group/priority/value` — uint8 range 1..255 — plain (IV + SR/TE)
- `/native/redundancy/application/redundancy/group/timers/delay` — uint16 range 0..10000 — plain (IV + SR/TE)
- `/native/redundancy/application/redundancy/group/tloc-change/increase-preference` — uint32 range 1..4294967295 — plain (IV + SR/TE)
- `/native/redundancy/application/redundancy/group/track-enable` — uint16 range 1..32767 — plain (IV + SR/TE)
- `/native/redundancy/application/redundancy/group/vpn` — uint32 range 0..65535 — plain (IV + SR/TE)
- `/native/redundancy/application/redundancy/protocol/authentication/md5/key-string/encrypt` — enumeration {0, 7} — choice/case in chain (IV-only)
- `/native/redundancy/application/redundancy/protocol/authentication/md5/key-string/timeout` — uint16 range 0..32767 — choice/case in chain (IV-only)
- `/native/redundancy/application/redundancy/protocol/authentication/text/encrypt` — enumeration {7, 6} — choice/case in chain (IV-only)
- `/native/redundancy/application/redundancy/protocol/id` — uint8 range 1..8 — key-target (IV-only)
- `/native/redundancy/application/redundancy/protocol/timers/hellotime/hellotime-config/hellotime-value` — uint16 range 1..254 — choice/case in chain (IV-only)
- `/native/redundancy/application/redundancy/protocol/timers/hellotime/msec/msec-value` — uint16 range 250..1000 — choice/case in chain (IV-only)
- `/native/redundancy/main-cpu/standby/initialization/delay/second` — uint16 range 30..1800 — plain (IV + SR/TE)
- `/native/redundancy/mode` — enumeration {rpr, rpr-plus, sso, none} — plain (IV + SR/TE)
- `/native/redundancy/notification-timer` — uint16 range 8000..30000 — plain (IV + SR/TE)
- `/native/redundancy/timer/rpso` — uint16 range 120..1200 — plain (IV + SR/TE)

## 2. Reservations (holdout first)

Train key-dummy contexts: names EXP78A / EXP78B / EXP78C,
process-id dummy 1–3, ip 10.2.2.2 / 10.2.2.3 (the generic
`_dummy_for`/`_key_dummies` logic fills each list key from its
pyang type). Holdout-v78 is generated BEFORE any train part, from
NEW reservation material only: name HOLD78DM, pid 7800, ip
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
`verify_v78_holdout.py` as CTX_INVARIANT_PATHS (the v72/v76
pattern). Reserved holdout pools from earlier tranches (the
20,220 reserved-list interface facts, the 2,300 reserved-hash
non-interface facts) stay holdout-only and are NOT used here —
holdout-v78 reservations are fresh v78 material.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v78** — IV + SR/TE from the §2 reservations only,
   split `held_out_v78`, zero prompt overlap against every
   v1–v77 file, gated in-generator.
2. **IV domain+hw-module+redundancy** — the §1 classes, each with
   matched train-context cases (range: both boundary bads +
   valids split across two contexts; enumeration: bad + all
   members).
3. **SR/TE domain+hw-module+redundancy** — paired
   state_reconstruction / typed_edit over the 27 eligible classes,
   op rotation set/add/unset by class index, 4 variants each.
4. **Finalize** — additions assembly, manifest_v78_addendum with
   strict coverage before/after, BUILD_V78_LOG completion, git
   freeze check on v1–v77 files.

Every batch: generate → yangson arbitration (validate4, drops
reported never relabeled) → prompt dedupe → independent
verification (fresh checker per batch) → BUILD_V78_LOG.md entry →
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
  for Cisco-IOS-XE-mdns-gateway (v76 §1), and now also for
  Cisco-IOS-XE-track (this plan §1: the redundancy group/track
  subtree). Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged. (The `/native/domain/
  vrf` list here is the PfR domain list, not a `/native/vrf`
  definition; its classes arbitrate on their own chain states.)
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v78

With v78 the domain, hw-module and redundancy trees have IV/SR/TE
depth over all 51 yangson-arbitrable classes probed in §1. Next:
RS profiles over the v78 range classes (v79, the v76→v77 pattern),
cross-family compositions, or further new arbitrable ground (the
§1 inventory leaves 234 further GO classes in smaller subtrees —
radius-server/ldap/snmp/access-session/clock/login/identity/
user-name and others — for later tranches). Training stays held
until Avinash says run it; the future run's base model is NOT
Qwen (US model, "Thinking Systems Inkling 2 Mini", name as he
stated it). (The full-corpus Tinker run launched 2026-12-04 at
Avinash's direct word in chat is separate work, observed running
and left untouched by this job; this tranche does no training,
$0 spend.)
