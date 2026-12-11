# Corpus v216 plan — DEPTH tranche 213 (IV + SR/TE, /native/interface/Vlan, interface-native subtrees)

Status: written 2026-12-11 BEFORE any v216 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v215 completed the
ipv6-under-Virtual-Template RS profiles — with it all four deferred
Virtual-Template protocol subtrees (ospfv3, isis, ip, ipv6) are mined
out and the Virtual-Template map (the 14th interface type) is
complete, and the v215 log named the next frontier: **the remaining
non-reserved interface list types**. This tranche continues that
frontier with Vlan — tied-largest remaining non-reserved list type
(1,654 wide facts, tied with Port-channel-subinterface, measured
2026-12-11 from the wide load) and NOT one of the twenty-nine
reserved holdout lists (v21 plan §2, NO_TRAIN_LISTS21 in
gen_corpus_v21.py — re-verified 2026-12-11: Vlan is not in the set).
Tie-break, disclosed: Port-channel-subinterface is a nested
two-level list (/Port-channel-subinterface/Port-channel/...) whose
chain handling is not in the established generator, while Vlan is a
single-level list whose key and subtree shape match the established
v93/v186/v196/v206 generator exactly; Port-channel-subinterface is
therefore deferred, not excluded. This tranche follows the
v93/v186/v196/v206 pattern — **the interface-native subtrees only**,
with the protocol subtrees (ospfv3 / isis / ip / ipv6) deferred to
their own later tranches. RS over the in-scope classes is deferred
to v217 (the v206→v207 pattern).
Vlan is NOT one of the twenty-nine reserved holdout lists, so no
reserved pool is touched; reservations below are fresh names/values
only, as in v93/v104/v114/v124/v134/v144/v154/v164/v174/v176/v178/
v186/v196/v206.

Baseline (counted on disk 2026-12-11, manifest accounting):
train 176,870 / dev 10,322 / holdouts 32,325; coverage strict
75,175 raw / 39,775 normalized (97.6% of the 77,026 goal).

## 1. Yangson arbitration probe (run pre-generation, 2026-12-11)

Probe: `probe_v216.py` in the goal's hidden_files/v216probe/ — the
v206-style probe (unqualified-`interface` encoding) adapted only by
the list-type name (Vlan), the version references and
the output directory; one valid + one bad instance per class,
yangson verdicts only, scoped library UNMODIFIED. Results
(probe_out.txt + probe_v216_result.json in
hidden_files/v216probe/):

- Vlan slice: **341 candidates** (transp-distinct,
  range/enumeration, no must/when, no union, defining module in
  the scoped library), **0 PRE_EXCLUDED**.
- Arbitration: **285 GO / 56 NO-GO** (682 instances).
- GO by subtree: ospfv3 103, isis 42, ip 35, ipv6 11, plim 33,
  l2protocol-tunnel 14, glbp 8, carrier-delay 6, mpls 4,
  srr-queue 4, backup 3, lisp 3, loopback 3, port-settings 3,
  uplink-extension 3, crypto 2, energywise 2, xconnect 2, cts 1,
  eapol 1, mac 1, service-routing 1.
- NO-GO by subtree: isis 21, ipv6 11, ip 7, ospfv3 4,
  pppoe-session 3, datalink 2, mpls 2, channel-protocol 1, clns 1,
  duplex 1, port-settings 1, pppoe 1, pppoe-client 1.

**Scope of this tranche: the 94 interface-native GO classes**
(71 range / 23 enumeration; **59 SR/TE-eligible** after the
generator rule excluding key-target, choice/case-ancestor and
single-member-enumeration classes — the two single-member
enumerations (eapol/eth-type, plim qos cos-range range-val) and
the choice-ancestor and key-target classes (backup/interface,
carrier-delay, loopback, plim qos precedence/exp,
port-settings/speed, uplink-extension/interface interface-name
leaves, plus the glbp/energywise/mac/service-routing key-target
leaves) keep IV depth only, the v93/v186/v196/v206 precedent).

**Deferred, not NO-GO: the 191 protocol-subtree GO classes**
(ospfv3 103, isis 42, ip 35, ipv6 11) — they arbitrate, but they
are protocol-family ground under an interface key and are left
for their own future tranches (the v93/v186/v196/v206 pattern; the
generator excludes them via DEFERRED_SUBTREES). The 56 NO-GO
classes are excluded at plan time in the generator (NO_GO set).
Scoped library UNMODIFIED (B1 stands). Note, disclosed: the many
Vlan subtrees whose classes never reached the probe
are absent because their leaves' defining modules are not in the
scoped yangson library, the same B1-class limitation as before;
they are not arbitrable on the current map.

## 2. Reservations (holdout first)

Interface list key is the interface name, whose schema type is
**uint16 range 1..4094** (re-verified from pyang wide facts
2026-12-11: /native/interface/Vlan/name, uint16
1..4094) — integer names fit Vlan's key type (the
v178/v186/v196/v206 pattern). Train contexts: Vlan names
**1, 2, 3** (VARIANT_CTXS rotation; pid/ip dummy fields carried
for non-name list keys). Holdout context: name **24** ONLY —
never in any train record (asserted in-generator by the
`"name": 24` marker check), with holdout IP 10.216.0.1 (new for
v216; the v206 10.206.0.1 pool is not reused) and the disjoint
holdout value pools of the _values_for derivation. The
`_dummy_for` integer-name rule of v178/v186/v196/v206 (context integer
name for the `name` list key) carries over unchanged. Holdout is
generated BEFORE the train parts; zero prompt overlap with any
prior file is gated in-generator and independently verified.
Reserved holdout pools (20,220 reserved-list interface facts,
2,300 reserved-hash non-interface facts) stay holdout-only and
are NOT used here — reservations are fresh names/values only.
Note: the interface NAME values (1/2/3) coincide with the
v178–v215 tranches' names, but every prompt carries the
Vlan list key and full Vlan path, so no
prompt can collide with a v93–v215 record (gated by the dedupe
check against every earlier file, as always).

## 3. Generation (the v206 method, unchanged)

- IV over all 94 in-scope classes (train: per class the
  _iv_cases_train rotation over 2 contexts; holdout: holdout
  pools, 1 bad + 1 valid).
- SR/TE over the 59 eligible classes only: op rotation
  set/add/unset by class index, 4 variants per class; holdout 1
  scenario per class. SR/TE states use the corrected
  unqualified-interface encoding throughout (build_state _qkey).
- Verdicts ONLY from yangson against the scoped library; intended
  labels yangson disagrees with are DROPPED, never relabeled.
  SR/TE additionally apply-checked (v4 transparent applier).
- Splits: per-part dev quota 26 (the v206 pattern). Prompt
  dedupe against every earlier split/part/holdout, gated
  in-generator; every batch independently verified by fresh
  checker code (verify_v216_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v216.py` (adapted from gen_corpus_v206.py;
disclosed adaptations: scope Virtual-Template → Vlan
interface-native subtrees, NO_GO set replaced with the 56
v216-probe Vlan NO-GO classes, class-count assertions
60/32 → 94/59, part names iv_virtualtemplate/srte_virtualtemplate →
iv_vlan/srte_vlan, holdout IP 10.206.0.1 →
10.216.0.1, finalize base-file set extended through v215, probe
references v206 → v216, RS deferral v207 → v217, tranche
203 → 213, key-type texts updated to Vlan's uint16
1..4094). The adapted generator is diffed against
gen_corpus_v206.py (normalizing the renamed tokens) before any
generation; the only differences are the intended
version/scope/count changes above. Verifiers:
`verify_v216_common.py`, `verify_v216_holdout.py`,
`verify_v216_iv.py`, `verify_v216_srte.py` (adapted from the
v206 verifiers, same token changes; the holdout verifier's
key-type text updated to Vlan's uint16 1..4094).

Corpus v1–v215 files are FROZEN. All v216 work lands as new
files: `gen_corpus_v216.py`, `corpus/parts_v216/`,
`corpus/instances_v216/`, `corpus/train_v216_additions.jsonl`,
`corpus/dev_v216_additions.jsonl`, `corpus/holdout_v216.jsonl`,
`corpus/BUILD_V216_LOG.md`, `corpus/manifest_v216_addendum.json`,
`verify_v216_*.py`.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for the modules/classes
  documented in v61/v65/v72/v76/v78/v80/v84/v86/v88/v90/v92/v93/
  v104/v174/v176/v178/v186/v196/v206 and the 56 NO-GO
  Vlan classes of §1. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v216

With v216 the Vlan interface-native subtrees have
IV/SR/TE depth over the v216 probe map (94 GO classes). RS
profiles over these classes follow in v217. What remains after
that: the deferred Vlan protocol subtrees (ospfv3
first, then isis/ip/ipv6 — 191 GO classes), the other
non-reserved interface list types (same method), cross-family
compositions tranche 2+, or the held B1 library extension.
Training stays held until Avinash says run it in chat; v216
records land in later snapshots.
