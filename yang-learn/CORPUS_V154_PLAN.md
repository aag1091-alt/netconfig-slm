# Corpus v154 plan — DEPTH tranche 151 (IV + SR/TE, /native/interface/FastEthernet, interface-native subtrees)

Status: written 2026-12-08 BEFORE any v154 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v153 completed every protocol
subtree deferred in v144 (ospfv3 v146/v147, isis v148/v149, ip
v150/v151, ipv6 v152/v153 under FourHundredGigE), and with it the
FourHundredGigE interface-type map reached full depth — the sixth
interface type finished (GigabitEthernet, TenGigabitEthernet,
FortyGigabitEthernet, FiftyGigabitEthernet, TwoHundredGigE,
FourHundredGigE). This tranche opens the frontier the v153 log
named next: **the other interface list types**, continuing with
FastEthernet — the one remaining standard Ethernet speed class
(100 Mb/s, below GigabitEthernet in speed order) that is NOT one
of the twenty-nine reserved holdout lists (v21 plan §2;
TwoGigabitEthernet, FiveGigabitEthernet, TwentyFiveGigE and
HundredGigE are reserved and stay holdout-only) and has not yet
had depth tranches, scoped exactly as v144 scoped
FourHundredGigE — the INTERFACE-NATIVE subtrees only. RS over
these classes is deferred to v155 (the v144→v145 pattern).
FastEthernet is NOT one of the twenty-nine reserved holdout
lists, so no reserved pool is touched; reservations below are
fresh names/values only, as in v93/v104/v114/v124/v134/v144.

Baseline (counted on disk 2026-12-08, manifest accounting):
train 147,366 / dev 7,899 / holdouts 23,513; coverage strict
75,134 raw / 39,775 normalized (97.5% of the 77,026 goal).

## 1. Yangson arbitration probe (run pre-generation, 2026-12-08)

Probe: `probe_v154.py` in the goal's hidden_files/v154probe/ — the
v144 probe (unqualified-`interface` encoding) adapted only by the
list-type name (FourHundredGigE → FastEthernet) and the output
directory; one valid + one bad instance per class, yangson
verdicts only, scoped library UNMODIFIED. Results
(probe_out.txt + probe_v154_result.json in hidden_files/v154probe/):

- FastEthernet slice: **367 candidates** (transp-distinct,
  range/enumeration, no must/when, no union, defining module in
  the scoped library), **1 PRE_EXCLUDED**
  (/native/interface/FastEthernet/evpn/ethernet-segment/
  identifier/type/identifier-type — the same multi-range type as
  the Gi/TenGig/FortyGig/FiftyGig/TwoHundredGigE/FourHundredGigE
  PRE_EXCLUDED class).
- Arbitration: **304 GO / 63 NO-GO** (734 instances).
- Differences vs the FourHundredGigE probe (364 candidates,
  303 GO / 61 NO-GO): the `cts` subtree, absent under
  FourHundredGigE, exists under FastEthernet (2 GO —
  cts/manual/policy/static/sgt and cts/role-based/sgt-map/sgt —
  and 1 NO-GO, cts/role-based/sgt-cache), and
  ipv6/ospf/process/id arbitrates NO-GO where FourHundredGigE's
  ipv6/ospf/process/instance was GO (both are in the deferred
  ipv6 subtree, so neither affects this tranche's scope). After
  list-type normalization the remaining GO and NO-GO sets are
  otherwise identical to v144's.
- GO by subtree: ospfv3 103, isis 42, ip 35, plim 33,
  switchport-config 16, l2protocol-tunnel 14, ipv6 11,
  carrier-delay 6, evpn 4, mpls 4, srr-queue 4, backup 3, lisp 3,
  loopback 3, port-settings 3, uplink-extension 3, crypto 2,
  cts 2, energywise 2, lacp 2, pagp 2, xconnect 2,
  access-session 1, channel-group 1, eapol 1, mac 1, pnp 1.

**Scope of this tranche: the 113 interface-native GO classes**
(86 range / 27 enumeration; 79 probe-eligible, of which 77
SR/TE-eligible after the v93/v104 IV-only rule for single-member
enumerations — eapol/eth-type and plim cos-range/range-val keep
IV depth only). These counts match the GigabitEthernet v93
native scope exactly (113 / 77). **Deferred, not NO-GO: the 191
protocol-subtree GO classes** (ospfv3 103, isis 42, ip 35,
ipv6 11) — they arbitrate, but they are protocol-family ground
under an interface key and are left for their own future
tranches (the v104/v114/v124/v134/v144 §1 pattern). The 63 NO-GO
classes are excluded at plan time in the generator (NO_GO set,
§3). Scoped library UNMODIFIED (B1 stands).

## 2. Reservations (holdout first)

Interface list key is the interface name. Train contexts:
FastEthernet names 1/0/1, 1/0/2, 1/0/3 (VARIANT_CTXS rotation,
the v144 pattern; pid/ip dummy fields carried for non-name list
keys). Holdout context: name 1/0/24 ONLY — never in any train
record (asserted in-generator by the 1/0/24 marker check), with
holdout IP 10.154.0.1 (new for v154; the v144 10.144.0.1 pool is
not reused) and the disjoint holdout value pools of the
_values_for derivation. Holdout is generated BEFORE the train
parts; zero prompt overlap with any prior file is gated
in-generator and independently verified. Reserved holdout pools
(20,220 reserved-list interface facts, 2,300 reserved-hash
non-interface facts) stay holdout-only and are NOT used here —
reservations are fresh names/values only. Note: the interface
NAME values (1/0/1 etc.) coincide with the GigabitEthernet /
TenGigabitEthernet / FortyGigabitEthernet / FiftyGigabitEthernet /
TwoHundredGigE / FourHundredGigE tranches' names, but every
prompt carries the FastEthernet list key and full FastEthernet
path, so no prompt can collide with a v93–v153 record (gated by
the dedupe check against every earlier file, as always).

## 3. Generation (the v144 method, unchanged)

- IV over all 113 classes (train: per class the _iv_cases_train
  rotation over 2 contexts; holdout: holdout pools, 1 bad + 1
  valid).
- SR/TE over the 77 eligible classes only (not key-target, no
  choice/case ancestor, not a single-member enumeration): op
  rotation set/add/unset by class index, 4 variants per class;
  holdout 1 scenario per class. SR/TE states use the corrected
  unqualified-interface encoding throughout (build_state _qkey).
- Verdicts ONLY from yangson against the scoped library; intended
  labels yangson disagrees with are DROPPED, never relabeled.
  SR/TE additionally apply-checked (v4 transparent applier).
- Splits: per-part dev quota 26 (the v144 pattern). Prompt dedupe
  against every earlier split/part/holdout, gated in-generator;
  every batch independently verified by fresh checker code
  (verify_v154_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v154.py` (adapted from gen_corpus_v144.py;
disclosed adaptations: FourHundredGigE → FastEthernet in all
paths, profile/part naming 400g → fe, version ids v144 → v154,
holdout IP 10.144.0.1 → 10.154.0.1, tranche 141 → 151, class-count
assertions UPDATED to the v154 probe's native counts (113 classes
/ 77 SR/TE-eligible — the FourHundredGigE assertions were 111 /
75, the difference being the 2 cts GO classes present under
FastEthernet), the NO_GO set replaced with the v154 probe's 63
NO-GO classes (the v144 61, list-type renamed, plus
cts/role-based/sgt-cache and ipv6/ospf/process/id), finalize
base-file set extended with the v144–v153 additions, NO-GO comment
and blocker text updated with the v154 probe numbers; rule logic,
value derivations and split quotas carried unchanged). The
adapted generator is diffed against gen_corpus_v144.py
(normalizing the renamed tokens) before any generation, as in
the v144/v153 precedents.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP PM-only; ip/ipv6 top-level trees NO-GO
  (v92). The 63 FastEthernet NO-GO classes and the 1 PRE_EXCLUDED
  class join the documented NO-GO tail. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train.

## 5. After v154

RS profiles over the 113 classes' range leaves (v155), then the
deferred protocol-under-FastEthernet subtrees (ospfv3 first, the
v95/v106 order), the remaining interface list types (same
method), further cross-family compositions, or the held B1
library extension. No new training is launched by this tranche:
the full-corpus training run on the corrected v143 snapshot was
launched at Avinash's word on 2026-12-07 and completed on
2026-12-08 (bench reported separately); v154 records land in
later snapshots.
