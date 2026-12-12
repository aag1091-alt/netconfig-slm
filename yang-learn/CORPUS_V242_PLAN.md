# Corpus v242 plan — DEPTH tranche 239 (IV + SR/TE, /native/interface/ucse, interface-native subtrees)

Status: written 2026-12-12 BEFORE any v242 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v241 completed the
VirtualPortGroup tree on the v236 probe map (interface-native
v236/v237, ip v238/v239, ipv6 v240/v241) and named the next
frontier: the other remaining non-reserved single-level interface
list types. The inventory check for this tranche (2026-12-12, wide
load) found ucse the largest of those (921 wide facts) and NOT one
of the twenty-nine reserved holdout lists (v21 plan §2,
NO_TRAIN_LISTS21 in gen_corpus_v21.py — re-verified 2026-12-12:
ucse is not in the set; the set is AppNav-Compress,
AppNav-UnCompress, Async, BD-VIF, BDI, Bundle,
Embedded-Service-Engine, Ethernet, Ethernet-Internal,
FiveGigabitEthernet, GMPLS, Group-Async, HSR-ring, HundredGigE,
L2LISP, LORAWAN, MFR, PRP-channel, SM, Service-Engine,
TwentyFiveGigE, TwoGigabitEthernet, Virtual-PPP, Virtual-WPAN,
WPAN, Wlan-GigabitEthernet, nve, vasileft, vasiright).
ucse is a single-level list keyed by `name` whose subtree shape
matches the established v93/v236 generator pattern (the v236
pattern, with the v93 string-name contexts). This tranche follows
that pattern — **the interface-native subtrees only**, with the
protocol subtree (ipv6 — ucse has no ospfv3/isis candidates on the
probe map, and its ip subtree produced no candidates at all)
deferred to its own later tranche. RS over the in-scope classes
is deferred to v243 (the v236→v237 pattern).
ucse is NOT one of the twenty-nine reserved holdout lists, so no
reserved pool is touched; reservations below are fresh
names/values only, as in v93/v104/v114/v124/v134/v144/v154/v164/
v174/v176/v178/v186/v196/v206/v216/v226/v236.

Baseline (counted on disk 2026-12-12, manifest accounting):
train 187,274 / dev 11,322 / holdouts 35,495; coverage strict
75,189 raw / 39,775 normalized (97.6% of the 77,026 goal).

## 1. Yangson arbitration probe (run pre-generation, 2026-12-12)

Probe: `probe_v242.py` in the goal's hidden_files/v242probe/ — the
v236-style probe (unqualified-`interface` encoding) adapted only by
the list-type name (ucse), the version references and the output
directory; one valid + one bad instance per class, yangson
verdicts only, scoped library UNMODIFIED. Results
(probe_out.txt + probe_v242_result.json in
hidden_files/v242probe/):

- ucse slice: **82 candidates** (transp-distinct, range/enumeration,
  no must/when, no union, defining module in the scoped library),
  **0 PRE_EXCLUDED**.
- Arbitration: **71 GO / 11 NO-GO** (164 instances; drops 21 —
  class 10, verdict 10, node-mismatch 1).
- GO by subtree: plim 33, switchport-config 16, carrier-delay 6,
  backup 3, loopback 3, port-settings 3, uplink-extension 3,
  eapol 1, ipv6 3. The ip subtree produced **0 candidates** (its
  leaves either fail the candidate filter or their defining
  modules are absent from the scoped library — the B1-class
  limitation, disclosed, not arbitrable on the current map).
- NO-GO (11): channel-protocol, duplex (direct leaves),
  ipv6/nd/ns-interval, ipv6/nd/reachable-time,
  ipv6/nd/router-preference, port-settings/speed/auto-list,
  pppoe/max-sessons, pppoe-client/dial-pool-number-list/number,
  pppoe-session/threshold/loss-threshold,
  pppoe-session/threshold/percent/interval,
  pppoe-session/threshold/percent/percantage.

**Scope of this tranche: the 68 interface-native GO classes**
(47 range / 21 enumeration; **37 SR/TE-eligible** after the
generator rule excluding key-target, choice/case-ancestor and
single-member-enumeration classes — the 28 choice-ancestor
classes (backup/interface, uplink-extension/interface,
carrier-delay, loopback, plim precedence/exp and
switchport-config choice leaves) keep IV depth only, as do the
key-target class (switchport port-security max-addresses) and
the 2 single-member-enumeration classes (eapol/eth-type,
plim cos-range/range-val), the v93/v236 precedent).

**Deferred, not NO-GO: the 3 protocol-subtree GO classes**
(ipv6 3 — the nd/ra trio) — they arbitrate, but they are
protocol-family ground under an interface key and are left for
their own future tranche (the v93/v236 pattern; the generator
excludes them via DEFERRED_SUBTREES). The 11 NO-GO classes are
excluded at plan time in the generator (NO_GO set). Scoped
library UNMODIFIED (B1 stands). Note, disclosed: the many ucse
subtrees whose classes never reached the probe (storm-control,
service, standby, ip and the rest) are absent because their
leaves fail the candidate filter or their defining modules are
not in the scoped yangson library, the same B1-class limitation
as before; they are not arbitrable on the current map.

## 2. Reservations (holdout first)

Interface list key is the interface name, whose schema type is a
**string pattern** (re-verified 2026-12-12: the v242 probe's
instances carry `"name": "1/0/1"` and arbitrated GO, the v93
pattern). Train contexts: ucse names **1/0/1, 1/0/2, 1/0/3**
(VARIANT_CTXS rotation; pid/ip dummy fields carried for non-name
list keys). Holdout context: name **1/0/24** ONLY — never in any
train record (asserted in-generator by the `1/0/24` marker
check), with holdout IP 10.242.0.1 (new for v242; the v236
10.236.0.1 pool is not reused) and the disjoint holdout value
pools of the _values_for derivation. Holdout is generated BEFORE
the train parts; zero prompt overlap with any prior file is
gated in-generator and independently verified.
Reserved holdout pools (20,220 reserved-list interface facts,
2,300 reserved-hash non-interface facts) stay holdout-only and
are NOT used here — reservations are fresh names/values only.
Note: the interface NAME values (1/0/1 etc.) coincide with the
v93–v234 string-named tranches' names, but every prompt carries
the ucse list key and full ucse path, so no prompt can collide
with a v93–v241 record (gated by the dedupe check against every
earlier file, as always).

## 3. Generation (the v236 method, unchanged)

- IV over all 68 in-scope classes (train: per class the
  _iv_cases_train rotation over 2 contexts; holdout: holdout
  pools, 1 bad + 1 valid).
- SR/TE over the 37 eligible classes only: op rotation
  set/add/unset by class index, 4 variants per class; holdout 1
  scenario per class. SR/TE states use the corrected
  unqualified-interface encoding throughout (build_state _qkey).
- Verdicts ONLY from yangson against the scoped library; intended
  labels yangson disagrees with are DROPPED, never relabeled.
  SR/TE additionally apply-checked (v4 transparent applier).
- Splits: per-part dev quota 26 (the v236 pattern). Prompt
  dedupe against every earlier split/part/holdout, gated
  in-generator; every batch independently verified by fresh
  checker code (verify_v242_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v242.py` (adapted from gen_corpus_v236.py;
disclosed adaptations: scope VirtualPortGroup → ucse, NO_GO set
replaced with the 11 v242-probe ucse NO-GO classes, class-count
assertions 57/30 → 68/37, part names iv_vpg/srte_vpg →
iv_ucse/srte_ucse, reservations integer names 1/2/3/24 → string
names 1/0/1 / 1/0/2 / 1/0/3 / 1/0/24 (the v93 pattern; holdout
marker `"name": 24` → `1/0/24`), holdout IP 10.236.0.1 →
10.242.0.1, finalize base-file set extended through v241 (ranges
93–234 and 236–241, skipping the probe-stopped v92/v235),
probe references v236 → v242, RS deferral v237 → v243, tranche
233 → 239, key-type texts updated to ucse's string-pattern name).
The adapted generator is diffed against gen_corpus_v236.py
(normalizing the renamed tokens) before any generation: only
intended differences.
Verifiers: `verify_v242_common.py`, `verify_v242_holdout.py`,
`verify_v242_iv.py`, `verify_v242_srte.py` (adapted from the
v236 verifiers, same token changes; the holdout/IV/SR-TE
verifiers' reservation markers updated to the string-name forms
of the v93 verifiers).

Corpus v1–v241 files are FROZEN. All v242 work lands as new
files: `gen_corpus_v242.py`, `corpus/parts_v242/`,
`corpus/instances_v242/`, `corpus/train_v242_additions.jsonl`,
`corpus/dev_v242_additions.jsonl`, `corpus/holdout_v242.jsonl`,
`corpus/BUILD_V242_LOG.md`, `corpus/manifest_v242_addendum.json`,
`verify_v242_*.py`.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for the modules/classes
  documented in v61/v65/v72/v76/v78/v80/v84/v86/v88/v90/v92/v93/
  v104/v174/v176/v178/v186/v196/v206/v216/v226/v236 and the 11
  NO-GO ucse classes of §1. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST** (v235): Port-channel-subinterface ground
  stays blocked under the chain-only method, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v242

With v242 the ucse interface-native subtrees have IV/SR/TE depth
over the v242 probe map (68 GO classes) — ucse is the eighteenth
interface type opened. RS profiles over these classes follow in
v243. What remains after that: the deferred ucse protocol
subtree (ipv6 — 3 GO classes), the other remaining non-reserved
single-level interface list types (Serial, vmi, LISP, Multilink,
Vif, overlay and the smaller types, same method; the
subinterface types carry the v235 PCS_PARENT_MUST risk),
cross-family compositions, a planned companion-state methodology
extension for the Port-channel-subinterface ground, or the held
B1 library extension. Training stays held until Avinash says run
it in chat; v242 records land in later snapshots.
