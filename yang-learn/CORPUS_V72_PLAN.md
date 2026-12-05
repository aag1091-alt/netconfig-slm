# Corpus v72 plan — DEPTH tranche 70 (IV + SR/TE, monitor tree)

Status: written 2026-12-04 BEFORE any v72 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. With v71 the last subtree named
in the v61 plan §1 probe session (object-group) has depth, so this
tranche opens NEW arbitrable ground: a fresh probe session
(2026-12-04, this plan §1) inventoried the never-probed `/native`
subtrees against the scoped library. Most are defined by modules
ABSENT from the scoped library (template, voice, line, controller,
alarm-profile, diagnostic, bridge-domain, ethernet CFM/OAM, logging,
route-map — the B1 situation) and cannot be arbitrated. Three
subtrees are defined entirely by in-library modules: `/native/monitor/`
(Cisco-IOS-XE-crypto + Cisco-IOS-XE-native), `/native/radius/` and
`/native/tacacs/` (both Cisco-IOS-XE-aaa). This tranche takes the
`/native/monitor/` tree (SPAN / ERSPAN sessions + event-trace),
which has PM breadth only (v5/v6) and never IV/SR/TE/RS depth. RS
profiles over this ground are deferred to v73 (the v69→v70 pattern);
radius + tacacs depth follows after. No Codex gate. Corpus v1–v71
files are FROZEN. All v72 work lands as new files:
`gen_corpus_v72.py`, `corpus/parts_v72/`, `corpus/instances_v72/`,
`corpus/train_v72_additions.jsonl`, `corpus/dev_v72_additions.jsonl`,
`corpus/holdout_v72.jsonl`, `corpus/BUILD_V72_LOG.md`,
`corpus/manifest_v72_addendum.json`, `verify_v72_holdout.py`,
`verify_v72_iv.py`, `verify_v72_srte.py` (+ `verify_v72_common.py`).

Method is v69's, unchanged: facts ONLY from pyang (wide load via
`gen_corpus_v4.wide_facts`); verdicts ONLY from yangson against the
scoped library (`scoped-library.json`, 64 modules, UNMODIFIED —
blocker B1 stands: BGP/RIP PM-only). States are built by a generic
chain-driven builder (the v49/v53/v57/v59/v61/v63/v65/v67/v69
pattern: each class carries its pyang schema chain —
containers/lists/keys, choice and case nodes elided in instance JSON
exactly as yangson expects — and states are built by walking the
chain, qualifying each node's JSON key iff its defining module
differs from its parent's). Intended labels yangson disagrees with
are DROPPED and reported, never relabeled. Every batch is verified
by fresh independent checker code (`verify_v72_*.py`). PV is
skipped (NO_RENDERER).

Baseline (verified 2026-12-04 by line count): corpus total
**105,406 train**, dev (incl. base) 4,727, holdouts total 10,987.
Coverage after v71 (strict, v3_coverage.py): **75,079 raw /
39,743 normalized** of 154,052 / 68,248 eligible (goal 77,026 raw
= 50%; 75,079 = 97.4% of the goal). This is a DEPTH tranche over
leaves already PM-evidenced (the monitor tree was PM-covered in
v5/v6), so coverage is expected to stay ~flat — the gain is
instance-family depth, reported as such.

## 1. Yangson arbitration probes (run pre-generation, 2026-12-04)

Candidate supply: the wide pyang facts under `/native/monitor/`
(transparent form) with a range or enumeration type, no must/when,
no union — the established §1 filter: **81 candidates** measured,
none pre-excluded. All 81 were probed with yangson against the
scoped library (via `validate_instances.py`, the standalone
validator; states built by the chain-driven builder with a probe
context): per class one valid value (first train valid) and one
bad value (first train bad), 162 instances. **78 classes arbitrated
exactly as intended** (valid accepted; bad rejected with an error
citing the target leaf — 78/78 bad citations name the target leaf);
**3 NO-GO**, excluded at plan time (the NO_GO set in
`gen_corpus_v72.py`):

- `/native/monitor/event-trace/isis/adj-trace/adj/stacktrace/stack-depth`
- `/native/monitor/event-trace/isis/mfi-trace/mfi/stacktrace/stack-depth`
- `/native/monitor/event-trace/isis/sr-trace/sr/stacktrace/stack-depth`

The NO-GO shape: the chain passes through Cisco-IOS-XE-isis
groupings and yangson rejects even the valid state with
RawMemberError on the `stacktrace` member (qualified
Cisco-IOS-XE-native by the builder's module-difference rule) — the
sibling `size` classes under the same traces arbitrate cleanly.
No class was relabelled and no state was enriched to rescue a
class — the v53/v55/v61 discipline. (The same probe session also
arbitrated radius 21 GO / 1 NO-GO of 22 candidates and tacacs
11 GO / 0 NO-GO of 11 — that ground is inventoried for the next
tranches, not built here.)

Note on multi-part ranges: three GO classes carry a two-part
range (`2..1001 | 1006..4094`, `1..1001 | 1006..4094`). The
established `_values_for` derivation uses the first part for the
train/holdout value pools; the second train bad (1002) sits in the
gap between the parts and is genuinely invalid, and every
generated record is still yangson-arbitrated by validate4 —
any disagreement is dropped and reported, never relabeled.

SR/TE eligibility (the v49 §3 filter): the target leaf is a list
key in 7 classes — those **7 classes are IV-only** here, disclosed,
not padded. No GO class has a choice/case node in its chain. The
remaining **71 plain classes** (no key target, no choice/case in
chain) are IV + SR/TE eligible.

GO classes (all under `/native/monitor`; type from pyang wide
facts, leaf must/when-free in every case; "plain" = IV + SR/TE
eligible):

- `/native/monitor/drop/match/ip/interval` — uint32 range 0..4294967295 — plain (IV + SR/TE)
- `/native/monitor/drop/match/ip/threshold-count` — uint32 range 1..4294967295 — plain (IV + SR/TE)
- `/native/monitor/event-trace/crypto/ikev2/error/size` — uint32 range 1..1000000 — plain (IV + SR/TE)
- `/native/monitor/event-trace/crypto/ikev2/error/stacktrace/depth` — uint8 range 1..16 — plain (IV + SR/TE)
- `/native/monitor/event-trace/crypto/ikev2/event/size` — uint32 range 1..1000000 — plain (IV + SR/TE)
- `/native/monitor/event-trace/crypto/ikev2/event/stacktrace/depth` — uint8 range 1..16 — plain (IV + SR/TE)
- `/native/monitor/event-trace/crypto/ikev2/exception/size` — uint32 range 1..1000000 — plain (IV + SR/TE)
- `/native/monitor/event-trace/crypto/ikev2/exception/stacktrace/depth` — uint8 range 1..16 — plain (IV + SR/TE)
- `/native/monitor/event-trace/crypto/ipsec/error/size` — uint32 range 1..1000000 — plain (IV + SR/TE)
- `/native/monitor/event-trace/crypto/ipsec/error/stacktrace/depth` — uint8 range 1..16 — plain (IV + SR/TE)
- `/native/monitor/event-trace/crypto/ipsec/event/size` — uint32 range 1..1000000 — plain (IV + SR/TE)
- `/native/monitor/event-trace/crypto/ipsec/event/stacktrace/depth` — uint8 range 1..16 — plain (IV + SR/TE)
- `/native/monitor/event-trace/crypto/ipsec/exception/size` — uint32 range 1..1000000 — plain (IV + SR/TE)
- `/native/monitor/event-trace/crypto/ipsec/exception/stacktrace/depth` — uint8 range 1..16 — plain (IV + SR/TE)
- `/native/monitor/event-trace/dmvpn/crypto-options/crypto/size` — uint32 range 1..1000000 — plain (IV + SR/TE)
- `/native/monitor/event-trace/dmvpn/crypto-options/crypto/stacktrace/depth` — uint8 range 1..16 — plain (IV + SR/TE)
- `/native/monitor/event-trace/dmvpn/nhrp/error-options/error/size` — uint32 range 1..1000000 — plain (IV + SR/TE)
- `/native/monitor/event-trace/dmvpn/nhrp/error-options/error/stacktrace/depth` — uint8 range 1..16 — plain (IV + SR/TE)
- `/native/monitor/event-trace/dmvpn/nhrp/event-options/event/size` — uint32 range 1..1000000 — plain (IV + SR/TE)
- `/native/monitor/event-trace/dmvpn/nhrp/event-options/event/stacktrace/depth` — uint8 range 1..16 — plain (IV + SR/TE)
- `/native/monitor/event-trace/dmvpn/nhrp/exception-options/exception/size` — uint32 range 1..1000000 — plain (IV + SR/TE)
- `/native/monitor/event-trace/dmvpn/nhrp/exception-options/exception/stacktrace/depth` — uint8 range 1..16 — plain (IV + SR/TE)
- `/native/monitor/event-trace/dmvpn/tunnel-options/tunnel/size` — uint32 range 1..1000000 — plain (IV + SR/TE)
- `/native/monitor/event-trace/dmvpn/tunnel-options/tunnel/stacktrace/depth` — uint8 range 1..16 — plain (IV + SR/TE)
- `/native/monitor/event-trace/eigrp/perf-events-options/perf-events/rate-limiting` — uint8 range 1..100 — plain (IV + SR/TE)
- `/native/monitor/event-trace/eigrp/perf-events-options/perf-events/size` — uint32 range 1..1000000 — plain (IV + SR/TE)
- `/native/monitor/event-trace/eigrp/perf-events-options/perf-events/stacktrace/stacktrace_value` — uint8 range 1..16 — plain (IV + SR/TE)
- `/native/monitor/event-trace/flexvpn/crypto-options/crypto/size` — uint32 range 1..1000000 — plain (IV + SR/TE)
- `/native/monitor/event-trace/flexvpn/crypto-options/crypto/stacktrace/depth` — uint8 range 1..16 — plain (IV + SR/TE)
- `/native/monitor/event-trace/flexvpn/nhrp/error-options/error/size` — uint32 range 1..1000000 — plain (IV + SR/TE)
- `/native/monitor/event-trace/flexvpn/nhrp/error-options/error/stacktrace/depth` — uint8 range 1..16 — plain (IV + SR/TE)
- `/native/monitor/event-trace/flexvpn/nhrp/event-options/event/size` — uint32 range 1..1000000 — plain (IV + SR/TE)
- `/native/monitor/event-trace/flexvpn/nhrp/event-options/event/stacktrace/depth` — uint8 range 1..16 — plain (IV + SR/TE)
- `/native/monitor/event-trace/flexvpn/nhrp/exception-options/exception/size` — uint32 range 1..1000000 — plain (IV + SR/TE)
- `/native/monitor/event-trace/flexvpn/nhrp/exception-options/exception/stacktrace/depth` — uint8 range 1..16 — plain (IV + SR/TE)
- `/native/monitor/event-trace/flexvpn/tunnel-options/tunnel/size` — uint32 range 1..1000000 — plain (IV + SR/TE)
- `/native/monitor/event-trace/flexvpn/tunnel-options/tunnel/stacktrace/depth` — uint8 range 1..16 — plain (IV + SR/TE)
- `/native/monitor/event-trace/gdoi/coop/size` — uint32 range 1..1000000 — plain (IV + SR/TE)
- `/native/monitor/event-trace/gdoi/coop/stacktrace/depth` — uint8 range 1..16 — plain (IV + SR/TE)
- `/native/monitor/event-trace/gdoi/infra/size` — uint32 range 1..1000000 — plain (IV + SR/TE)
- `/native/monitor/event-trace/gdoi/infra/stacktrace/depth` — uint8 range 1..16 — plain (IV + SR/TE)
- `/native/monitor/event-trace/gdoi/registration/size` — uint32 range 1..1000000 — plain (IV + SR/TE)
- `/native/monitor/event-trace/gdoi/registration/stacktrace/depth` — uint8 range 1..16 — plain (IV + SR/TE)
- `/native/monitor/event-trace/gdoi/rekey/size` — uint32 range 1..1000000 — plain (IV + SR/TE)
- `/native/monitor/event-trace/gdoi/rekey/stacktrace/depth` — uint8 range 1..16 — plain (IV + SR/TE)
- `/native/monitor/event-trace/isis/adj-trace/adj/size` — uint32 range 1..1000000 — plain (IV + SR/TE)
- `/native/monitor/event-trace/isis/mfi-trace/mfi/size` — uint32 range 1..1000000 — plain (IV + SR/TE)
- `/native/monitor/event-trace/isis/sr-trace/sr/size` — uint32 range 1..1000000 — plain (IV + SR/TE)
- `/native/monitor/event-trace/tunnel/tunnel-options/size` — uint32 range 1..1000000 — plain (IV + SR/TE)
- `/native/monitor/event-trace/tunnel/tunnel-options/stacktrace/depth` — uint8 range 1..16 — plain (IV + SR/TE)
- `/native/monitor/session/destination/interface/encapsulation` — enumeration {dot1q, isl, replicate} — plain (IV + SR/TE)
- `/native/monitor/session/destination/remote/vlan` — uint16 range 2..1001 | 1006..4094 — plain (IV + SR/TE)
- `/native/monitor/session/filter/packet-type/direction` — enumeration {rx, tx} — plain (IV + SR/TE)
- `/native/monitor/session/filter/packet-type/status` — enumeration {good, bad} — plain (IV + SR/TE)
- `/native/monitor/session/filter/vlan/id` — uint16 range 1..4094 — key-target (IV-only)
- `/native/monitor/session/id` — uint8 range 1..66 — key-target (IV-only)
- `/native/monitor/session/source/interface/direction` — enumeration {both, rx, tx} — plain (IV + SR/TE)
- `/native/monitor/session/source/remote/vlan` — uint16 range 1..1001 | 1006..4094 — plain (IV + SR/TE)
- `/native/monitor/session/source/vlan-list/direction_set` — enumeration {both, rx, tx} — plain (IV + SR/TE)
- `/native/monitor/session/source/vlan-list/vlan_set` — uint16 range 1..4094 — key-target (IV-only)
- `/native/monitor/session/source/vlan/direction` — enumeration {both, rx, tx} — plain (IV + SR/TE)
- `/native/monitor/session/source/vlan/vlan` — uint16 range 1..4094 — plain (IV + SR/TE)
- `/native/monitor/session/type/erspan-destination/destination/vlan` — uint16 range 1..1001 | 1006..4094 — plain (IV + SR/TE)
- `/native/monitor/session/type/erspan-destination/source/erspan-id` — uint16 range 1..1023 — plain (IV + SR/TE)
- `/native/monitor/session/type/erspan-source/destination/erspan-id` — uint16 range 1..1023 — plain (IV + SR/TE)
- `/native/monitor/session/type/erspan-source/destination/ip/dscp` — uint16 range 0..63 — plain (IV + SR/TE)
- `/native/monitor/session/type/erspan-source/destination/ip/ttl` — uint16 range 2..255 — plain (IV + SR/TE)
- `/native/monitor/session/type/erspan-source/destination/mtu` — uint16 range 176..9000 — plain (IV + SR/TE)
- `/native/monitor/session/type/erspan-source/filter/sgt` — uint16 range 0..65535 — plain (IV + SR/TE)
- `/native/monitor/session/type/erspan-source/filter/vlan/vlan1` — uint16 range 1..4094 — key-target (IV-only)
- `/native/monitor/session/type/erspan-source/header-type` — uint8 range 2..3 — plain (IV + SR/TE)
- `/native/monitor/session/type/erspan-source/source/interface/direction` — enumeration {both, rx, tx} — plain (IV + SR/TE)
- `/native/monitor/session/type/erspan-source/source/vlan/direction` — enumeration {both, rx, tx} — plain (IV + SR/TE)
- `/native/monitor/session/type/erspan-source/source/vlan/vlan1` — uint16 range 1..4094 — key-target (IV-only)
- `/native/monitor/session/type/local/filter/vlan/vlan1` — uint16 range 1..4094 — key-target (IV-only)
- `/native/monitor/session/type/local/source/interface/direction` — enumeration {both, rx, tx} — plain (IV + SR/TE)
- `/native/monitor/session/type/local/source/vlan/direction` — enumeration {both, rx, tx} — plain (IV + SR/TE)
- `/native/monitor/session/type/local/source/vlan/vlan1` — uint16 range 1..4094 — key-target (IV-only)

## 2. Reservations (holdout first)

Train key-dummy contexts: names EXP72A / EXP72B / EXP72C,
process-id dummy 1–3, ip 10.2.2.2 / 10.2.2.3 (the generic
`_dummy_for`/`_key_dummies` logic fills each list key from its
pyang type). Holdout-v72 is generated BEFORE any train part, from
NEW reservation material only: name HOLD72MN, pid 7200, ip
10.98.0.1, plus the disjoint holdout value pools of the established
`_values_for` pattern (range classes: bad a−2, valids drawn from
the reserved interior points; enumeration classes: bad
"not-a-real-value", first member as valid). For GO classes whose
chain-built state is identical under the train and holdout contexts
(no list ancestor, or list keys with context-invariant dummies),
disjointness rests on the disjoint value pools plus the
zero-prompt-overlap gate (gated in-generator: any holdout prompt
colliding with a prior file aborts the build; independently
verified). Reserved holdout pools from earlier tranches (the
20,220 reserved-list interface facts, the 2,300 reserved-hash
non-interface facts) stay holdout-only and are NOT used here —
holdout-v72 reservations are fresh v72 material.

## 3. Batch order

0. This plan (commit before generating).
1. **Holdout-v72** — IV + SR/TE from the §2 reservations only,
   split `held_out_v72`, zero prompt overlap against every
   v1–v71 file, gated in-generator.
2. **IV monitor** — the §1 classes, each with matched train-context
   cases (range: both boundary bads + valids split across two
   contexts; enumeration: bad + all members).
3. **SR/TE monitor** — paired state_reconstruction / typed_edit over
   the 71 eligible classes, op rotation set/add/unset by class
   index, 4 variants each.
4. **Finalize** — additions assembly, manifest_v72_addendum with
   strict coverage before/after, BUILD_V72_LOG completion, git
   freeze check on v1–v71 files.

Every batch: generate → yangson arbitration (validate4, drops
reported never relabeled) → prompt dedupe → independent
verification (fresh checker per batch) → BUILD_V72_LOG.md entry →
commit, direct to main. No "Co-Authored-By: Muse" trailer.
Publishing: push to origin + coverage Pages refresh is authorized
(Avinash, 2026-12-02); the slm.aag1091.com public-log clone is NOT
touched in this tranche. Hugging Face publishing still waits.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for EIGRP, NHRP,
  Cisco-IOS-XE-ip and Cisco-IOS-XE-umbrella (v61 §1), and — per
  this plan's inventory — for the defining modules of most other
  never-probed subtrees (template, voice, line, controller,
  alarm-profile, diagnostic, bridge-domain, ethernet CFM/OAM,
  logging, route-map). Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v72

With v72 the monitor tree has IV/SR/TE depth over all 78
yangson-arbitrable classes probed in §1. Next: RS profiles over
the v72 range classes (v73, the v69→v70 pattern), then radius
(21 GO) + tacacs (11 GO) depth from this plan's probe inventory,
cross-family compositions, or new arbitrable ground. Training
stays held until Avinash says run it; the future run's base model
is NOT Qwen (US model, "Thinking Systems Inkling 2 Mini", name as
he stated it).
