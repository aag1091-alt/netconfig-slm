# Corpus v236 plan — DEPTH tranche 233 (IV + SR/TE, /native/interface/VirtualPortGroup, interface-native subtrees)

Status: written 2026-12-12 BEFORE any v236 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v235 was PROBE-STOPPED
(Port-channel-subinterface, 340 candidates, 0 GO under the
chain-only method; blocker PCS_PARENT_MUST — the subinterface list
key carries a cross-tree must requiring a companion parent
Port-channel entry, a methodology extension not improvised in an
hourly run). The v235 log named the remaining frontier: cross-family
compositions, a planned companion-state extension, or the held B1
extension — and the inventory check for this tranche (2026-12-12,
wide load) found further SINGLE-LEVEL non-reserved interface list
types that have never had depth tranches, so the established
interface-type march continues first. This tranche continues that
frontier with VirtualPortGroup — the largest remaining non-reserved
single-level list type (1,019 wide facts, measured 2026-12-12 from
the wide load) and NOT one of the twenty-nine reserved holdout lists
(v21 plan §2, NO_TRAIN_LISTS21 in gen_corpus_v21.py — re-verified
2026-12-12: VirtualPortGroup is not in the set; the set is
AppNav-Compress, AppNav-UnCompress, Async, BD-VIF, BDI, Bundle,
Embedded-Service-Engine, Ethernet, Ethernet-Internal,
FiveGigabitEthernet, GMPLS, Group-Async, HSR-ring, HundredGigE,
L2LISP, LORAWAN, MFR, PRP-channel, SM, Service-Engine,
TwentyFiveGigE, TwoGigabitEthernet, Virtual-PPP, Virtual-WPAN,
WPAN, Wlan-GigabitEthernet, nve, vasileft, vasiright).
VirtualPortGroup is a single-level list whose key and subtree shape
match the established v93/v186/v196/v206/v216/v226 generator (the
v226 pattern). This tranche follows that pattern — **the
interface-native subtrees only**, with the protocol subtrees
(ip / ipv6 — VirtualPortGroup has no ospfv3/isis subtrees on the
probe map) deferred to their own later tranches. RS over the
in-scope classes is deferred to v237 (the v226→v227 pattern).
VirtualPortGroup is NOT one of the twenty-nine reserved holdout
lists, so no reserved pool is touched; reservations below are fresh
names/values only, as in v93/v104/v114/v124/v134/v144/v154/v164/
v174/v176/v178/v186/v196/v206/v216/v226.

Baseline (counted on disk 2026-12-12, manifest accounting):
train 185,437 / dev 11,094 / holdouts 34,889; coverage strict
75,189 raw / 39,775 normalized (97.6% of the 77,026 goal).

## 1. Yangson arbitration probe (run pre-generation, 2026-12-12)

Probe: `probe_v236.py` in the goal's hidden_files/v236probe/ — the
v226-style probe (unqualified-`interface` encoding) adapted only by
the list-type name (VirtualPortGroup), the version references and
the output directory; one valid + one bad instance per class,
yangson verdicts only, scoped library UNMODIFIED. Results
(probe_out.txt + probe_v236_result.json in
hidden_files/v236probe/):

- VirtualPortGroup slice: **91 candidates** (transp-distinct,
  range/enumeration, no must/when, no union, defining module in
  the scoped library), **0 PRE_EXCLUDED**.
- Arbitration: **78 GO / 13 NO-GO** (182 instances; drops 23 —
  class 10, verdict 12, node-mismatch 1).
- GO by subtree: plim 33, ip 18, carrier-delay 6, backup 3,
  ipv6 3, loopback 3, port-settings 3, uplink-extension 3,
  lacp 2, pagp 2, cts 1, eapol 1.
- NO-GO (13): channel-protocol, duplex (direct leaves),
  ip/igmp/filter, ip/igmp/max-groups/count (uint64 classes,
  the v226-precedent NO-GO pair), ipv6/nd/ns-interval,
  ipv6/nd/reachable-time, ipv6/nd/router-preference,
  port-settings/speed/auto-list, pppoe/max-sessons,
  pppoe-client/dial-pool-number-list/number,
  pppoe-session/threshold/loss-threshold,
  pppoe-session/threshold/percent/interval,
  pppoe-session/threshold/percent/percantage.

**Scope of this tranche: the 57 interface-native GO classes**
(39 range / 18 enumeration; **30 SR/TE-eligible** after the
generator rule excluding key-target, choice/case-ancestor and
single-member-enumeration classes — the 25 choice-ancestor
classes (backup/interface, uplink-extension/interface,
carrier-delay, loopback and plim precedence leaves) and the 2
single-member-enumeration classes (eapol/eth-type,
plim cos-range/range-val) keep IV depth only, the
v93/v186/v196/v206/v216/v226 precedent).

**Deferred, not NO-GO: the 21 protocol-subtree GO classes**
(ip 18, ipv6 3) — they arbitrate, but they are protocol-family
ground under an interface key and are left for their own future
tranches (the v93/v186/v196/v206/v216/v226 pattern; the generator
excludes them via DEFERRED_SUBTREES). The 13 NO-GO classes are
excluded at plan time in the generator (NO_GO set). Scoped
library UNMODIFIED (B1 stands). Note, disclosed: the many
VirtualPortGroup subtrees whose classes never reached the probe
are absent because their leaves' defining modules are not in the
scoped yangson library, the same B1-class limitation as before;
they are not arbitrable on the current map.

## 2. Reservations (holdout first)

Interface list key is the interface name, whose schema type is
**uint16 range 0..31** (re-verified from pyang wide facts
2026-12-12: /native/interface/VirtualPortGroup/name, uint16
0..31) — integer names fit VirtualPortGroup's key type (the
v178/v186/v196/v206/v216/v226 pattern). Train contexts:
VirtualPortGroup names **1, 2, 3** (VARIANT_CTXS rotation;
pid/ip dummy fields carried for non-name list keys). Holdout
context: name **24** ONLY — never in any train record (asserted
in-generator by the `"name": 24` marker check), with holdout IP
10.236.0.1 (new for v236; the v226 10.226.0.1 pool is not reused)
and the disjoint holdout value pools of the _values_for
derivation. The `_dummy_for` integer-name rule of
v178/v186/v196/v206/v216/v226 (context integer name for the
`name` list key) carries over unchanged. Holdout is generated
BEFORE the train parts; zero prompt overlap with any prior file
is gated in-generator and independently verified.
Reserved holdout pools (20,220 reserved-list interface facts,
2,300 reserved-hash non-interface facts) stay holdout-only and
are NOT used here — reservations are fresh names/values only.
Note: the interface NAME values (1/2/3) coincide with the
v178–v234 tranches' names, but every prompt carries the
VirtualPortGroup list key and full VirtualPortGroup path, so no
prompt can collide with a v93–v234 record (gated by the dedupe
check against every earlier file, as always).

## 3. Generation (the v226 method, unchanged)

- IV over all 57 in-scope classes (train: per class the
  _iv_cases_train rotation over 2 contexts; holdout: holdout
  pools, 1 bad + 1 valid).
- SR/TE over the 30 eligible classes only: op rotation
  set/add/unset by class index, 4 variants per class; holdout 1
  scenario per class. SR/TE states use the corrected
  unqualified-interface encoding throughout (build_state _qkey).
- Verdicts ONLY from yangson against the scoped library; intended
  labels yangson disagrees with are DROPPED, never relabeled.
  SR/TE additionally apply-checked (v4 transparent applier).
- Splits: per-part dev quota 26 (the v226 pattern). Prompt
  dedupe against every earlier split/part/holdout, gated
  in-generator; every batch independently verified by fresh
  checker code (verify_v236_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v236.py` (adapted from gen_corpus_v226.py;
disclosed adaptations: scope Loopback → VirtualPortGroup
interface-native subtrees, NO_GO set replaced with the 13
v236-probe VirtualPortGroup NO-GO classes, class-count assertions
15/8 → 57/30, part names iv_loopback/srte_loopback →
iv_vpg/srte_vpg, holdout IP 10.226.0.1 → 10.236.0.1, finalize
base-file set extended through v234 (v235 added no files —
probe-stopped tranche), probe references v226 → v236, RS
deferral v227 → v237, tranche 223 → 233, key-type texts updated
to VirtualPortGroup's uint16 0..31). The adapted generator is
diffed against gen_corpus_v226.py (normalizing the renamed
tokens) before any generation: only intended differences.
Verifiers: `verify_v236_common.py`, `verify_v236_holdout.py`,
`verify_v236_iv.py`, `verify_v236_srte.py` (adapted from the
v226 verifiers, same token changes; the holdout verifier's
key-type text updated to VirtualPortGroup's uint16 0..31).

Corpus v1–v234 files are FROZEN (v235 added no corpus files).
All v236 work lands as new files: `gen_corpus_v236.py`,
`corpus/parts_v236/`, `corpus/instances_v236/`,
`corpus/train_v236_additions.jsonl`,
`corpus/dev_v236_additions.jsonl`, `corpus/holdout_v236.jsonl`,
`corpus/BUILD_V236_LOG.md`, `corpus/manifest_v236_addendum.json`,
`verify_v236_*.py`.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for the modules/classes
  documented in v61/v65/v72/v76/v78/v80/v84/v86/v88/v90/v92/v93/
  v104/v174/v176/v178/v186/v196/v206/v216/v226 and the 13 NO-GO
  VirtualPortGroup classes of §1. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST** (v235): Port-channel-subinterface ground
  stays blocked under the chain-only method, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v236

With v236 the VirtualPortGroup interface-native subtrees have
IV/SR/TE depth over the v236 probe map (57 GO classes). RS
profiles over these classes follow in v237. What remains after
that: the deferred VirtualPortGroup protocol subtrees (ip
first, then ipv6 — 21 GO classes), the other remaining
non-reserved single-level interface list types (ucse, Serial,
vmi, LISP, Multilink, Vif, overlay and the smaller types, same
method; the subinterface types carry the v235 PCS_PARENT_MUST
risk), cross-family compositions, a planned companion-state
methodology extension for the Port-channel-subinterface ground,
or the held B1 library extension. Training stays held until
Avinash says run it in chat; v236 records land in later
snapshots.
