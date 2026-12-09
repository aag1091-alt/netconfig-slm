# Corpus v186 plan — DEPTH tranche 183 (IV + SR/TE, /native/interface/Port-channel, interface-native subtrees)

Status: written 2026-12-09 BEFORE any v186 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v185 completed the Dialer
interface-type map at full depth — the eleventh interface type
finished (GigabitEthernet, TenGigabitEthernet,
FortyGigabitEthernet, FiftyGigabitEthernet, TwoHundredGigE,
FourHundredGigE, FastEthernet, AppGigabitEthernet, Cellular, ATM,
Dialer). This tranche continues the frontier the v185 log named
next: **the remaining non-reserved interface list types**,
continuing with Port-channel — the largest remaining non-reserved
list type (1,799 wide facts) and NOT one of the twenty-nine
reserved holdout lists (v21 plan §2). This tranche follows the
v93 GigabitEthernet pattern — **the interface-native subtrees
only**, with the protocol subtrees (ospfv3 / isis / ip / ipv6)
deferred to their own later tranches. RS over the in-scope classes
is deferred to v187 (the v178→v179 pattern). Port-channel is NOT
one of the twenty-nine reserved holdout lists, so no reserved pool
is touched; reservations below are fresh names/values only, as in
v93/v104/v114/v124/v134/v144/v154/v164/v174/v176/v178.

Baseline (counted on disk 2026-12-09, manifest accounting):
train 162,761 / dev 9,128 / holdouts 28,087; coverage strict
75,161 raw / 39,775 normalized (97.6% of the 77,026 goal).

## 1. Yangson arbitration probe (run pre-generation, 2026-12-09)

Probe: `probe_v186.py` in the goal's hidden_files/v186probe/ — the
v178-style probe (unqualified-`interface` encoding) adapted only by
the list-type name (Port-channel), the version references and the
output directory; one valid + one bad instance per class, yangson
verdicts only, scoped library UNMODIFIED. Results (probe_out.txt +
probe_v186_result.json in hidden_files/v186probe/):

- Port-channel slice: **364 candidates** (transp-distinct, range/
  enumeration, no must/when, no union, defining module in the
  scoped library), **1 PRE_EXCLUDED**
  (/native/interface/Port-channel/evpn/ethernet-segment-num/
  ethernet-segment/identifier/type/identifier-type — multi-range
  type the _values_for derivation cannot build, the v93
  precedent).
- Arbitration: **297 GO / 67 NO-GO** (728 instances; 118 dropped
  probe instances: 30 RawMemberError-class, 62 verdict,
  26 node-mismatch).
- GO by subtree: ospfv3 103, isis 42, ip 35, ipv6 11, plim 33,
  switchport-config 16, l2protocol-tunnel 14, carrier-delay 6,
  mpls 4, srr-queue 4, backup 3, lacp 3, lisp 3, loopback 3,
  port-settings 3, uplink-extension 3, crypto 2, cts 2,
  energywise 2, xconnect 2, eapol 1, mac 1, mlacp 1.

**Scope of this tranche: the 106 interface-native GO classes**
(79 range / 27 enumeration; 73 probe-eligible, of which **71
SR/TE-eligible** after the generator rule excluding single-member
enumerations — eapol/eth-type and plim cos-range/range-val keep
IV depth only, the v93 precedent).

**Deferred, not NO-GO: the 191 protocol-subtree GO classes**
(ospfv3 103, isis 42, ip 35, ipv6 11) — they arbitrate, but they
are protocol-family ground under an interface key and are left
for their own future tranches (the v93 pattern; the generator
excludes them via DEFERRED_SUBTREES). The 67 NO-GO classes (24
interface-native + 43 protocol-subtree) are excluded at plan time
in the generator (NO_GO set). Scoped library UNMODIFIED (B1
stands).

## 2. Reservations (holdout first)

Interface list key is the interface name, whose schema type is
**uint32 range 1..512** — unlike the string-pattern names of the
v93–v177 interface types, integer names fit Port-channel's key
type (the v178 Dialer pattern). Train contexts: Port-channel
names **1, 2, 3** (VARIANT_CTXS rotation; pid/ip dummy fields
carried for non-name list keys). Holdout context: name **24**
ONLY — never in any train record (asserted in-generator by the
`"name": 24` marker check), with holdout IP 10.186.0.1 (new for
v186; the v178 10.178.0.1 / v180 10.180.0.1 / v182 10.182.0.1 /
v184 10.184.0.1 pools are not reused) and the disjoint holdout
value pools of the _values_for derivation. The `_dummy_for`
integer-name rule of v178 (context integer name for the `name`
list key) carries over unchanged. Holdout is generated BEFORE
the train parts; zero prompt overlap with any prior file is
gated in-generator and independently verified. Reserved holdout
pools (20,220 reserved-list interface facts, 2,300 reserved-hash
non-interface facts) stay holdout-only and are NOT used here —
reservations are fresh names/values only. Note: the interface
NAME values (1/2/3) coincide with the v178–v185 tranches' names,
but every prompt carries the Port-channel list key and full
Port-channel path, so no prompt can collide with a v93–v185
record (gated by the dedupe check against every earlier file, as
always).

## 3. Generation (the v178 method, unchanged)

- IV over all 106 in-scope classes (train: per class the
  _iv_cases_train rotation over 2 contexts; holdout: holdout
  pools, 1 bad + 1 valid).
- SR/TE over the 71 eligible classes only: op rotation
  set/add/unset by class index, 4 variants per class; holdout 1
  scenario per class. SR/TE states use the corrected
  unqualified-interface encoding throughout (build_state _qkey).
- Verdicts ONLY from yangson against the scoped library; intended
  labels yangson disagrees with are DROPPED, never relabeled.
  SR/TE additionally apply-checked (v4 transparent applier).
- Splits: per-part dev quota 26 (the v178 pattern). Prompt
  dedupe against every earlier split/part/holdout, gated
  in-generator; every batch independently verified by fresh
  checker code (verify_v186_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v186.py` (adapted from gen_corpus_v178.py;
disclosed adaptations: scope Dialer → Port-channel
interface-native subtrees, NO_GO set replaced with the 67
v186-probe Port-channel NO-GO classes, class-count assertions
6/0 → 106/71, part names iv_dialer/srte_dialer →
iv_portchannel/srte_portchannel, holdout IP 10.178.0.1 →
10.186.0.1, finalize base-file set extended through v185,
probe references v178 → v186, RS deferral v179 → v187,
tranche 175 → 183). The adapted generator is diffed against
gen_corpus_v178.py (normalizing the renamed tokens) before any
generation; the only differences are the intended
version/scope/count changes above.
Verifiers: `verify_v186_common.py`, `verify_v186_holdout.py`,
`verify_v186_iv.py`, `verify_v186_srte.py` (adapted from the
v178 verifiers, same token changes).

Corpus v1–v185 files are FROZEN. All v186 work lands as new
files: `gen_corpus_v186.py`, `corpus/parts_v186/`,
`corpus/instances_v186/`, `corpus/train_v186_additions.jsonl`,
`corpus/dev_v186_additions.jsonl`, `corpus/holdout_v186.jsonl`,
`corpus/BUILD_V186_LOG.md`, `corpus/manifest_v186_addendum.json`,
`verify_v186_*.py`.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for the modules/classes
  documented in v61/v65/v72/v76/v78/v80/v84/v86/v88/v90/v92/v93/
  v104/v174/v176/v178 and the 67 NO-GO Port-channel classes of
  §1. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v186

With v186 the Port-channel interface-native subtrees have
IV/SR/TE depth over the v186 probe map (106 GO classes). RS
profiles over these classes follow in v187. What remains after
that: the deferred Port-channel protocol subtrees (ospfv3 first,
then isis/ip/ipv6 — 191 GO classes), the other non-reserved
interface list types (same method), cross-family compositions
tranche 2+, or the held B1 library extension. Training stays
held until Avinash says run it in chat; v186 records land in
later snapshots.
