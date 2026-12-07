# Corpus v124 plan — DEPTH tranche 121 (IV + SR/TE, /native/interface/FiftyGigabitEthernet, interface-native subtrees)

Status: written 2026-12-07 BEFORE any v124 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v123 completed every protocol
subtree deferred in v114 (ospfv3 v116/v117, isis v118/v119, ip
v120/v121, ipv6 v122/v123 under FortyGigabitEthernet). This tranche
opens the frontier those logs named next: **the other interface
list types**, continuing with FiftyGigabitEthernet — the next
Ethernet-like list type after FortyGigabitEthernet in speed order
that is NOT one of the twenty-nine reserved holdout lists (v21 plan
§2; TwentyFiveGigE and HundredGigE are reserved and stay
holdout-only), scoped exactly as v114 scoped
FortyGigabitEthernet — the INTERFACE-NATIVE subtrees only. RS over
these classes is deferred to v125 (the v114→v115 pattern).
FiftyGigabitEthernet is NOT one of the twenty-nine reserved
holdout lists, so no reserved pool is touched; reservations below
are fresh names/values only, as in v93/v104/v114.

Baseline (counted on disk 2026-12-07, manifest accounting): train
130,899 / dev 6,710 / holdouts 18,693; coverage strict 75,132 raw /
39,775 normalized (97.5% of the 77,026 goal).

## 1. Yangson arbitration probe (run pre-generation, 2026-12-07)

Probe: `probe_v124.py` in the goal's hidden_files/v124probe/ — the
v114 probe (unqualified-`interface` encoding) adapted only by the
list-type name (FortyGigabitEthernet → FiftyGigabitEthernet) and
the output directory; one valid + one bad instance per class,
yangson verdicts only, scoped library UNMODIFIED. Results
(probe_out.txt + probe_v124_result.json in hidden_files/v124probe/):

- FiftyGigabitEthernet slice: **367 candidates** (transp-distinct,
  range/enumeration, no must/when, no union, defining module in the
  scoped library), **1 PRE_EXCLUDED**
  (/native/interface/FiftyGigabitEthernet/evpn/ethernet-segment/
  identifier/type/identifier-type — the same multi-range type as
  the Gi/TenGig/FortyGig PRE_EXCLUDED class).
- Arbitration: **305 GO / 62 NO-GO** (734 instances).
- Differences vs the FortyGigabitEthernet probe (366 candidates,
  303 GO / 63 NO-GO), fully accounted: (a) `cts/role-based/
  sgt-map/sgt` IS a FiftyGigabitEthernet candidate and arbitrates
  GO (+1 candidate, +1 GO — under FortyGigabitEthernet the path
  does not exist at all); (b) `ipv6/ospf/process/instance`
  arbitrates GO under FiftyGigabitEthernet, where the
  corresponding FortyGigabitEthernet class (`ipv6/ospf/process/id`)
  was NO-GO (+1 GO, −1 NO-GO, in a deferred protocol subtree).
  The NO-GO set is otherwise identical to the
  FortyGigabitEthernet NO-GO set after list-type normalization
  (62/62 of the probe's NO-GO classes are in the renamed v114
  set; the one surplus renamed entry is the deferred-subtree
  ipv6/ospf/process/id path, removed in the generator, §3).
- GO by subtree: ospfv3 103, isis 42, ip 35, plim 33,
  switchport-config 16, l2protocol-tunnel 14, ipv6 12,
  carrier-delay 6, evpn 4, mpls 4, srr-queue 4, backup 3, lisp 3,
  loopback 3, port-settings 3, uplink-extension 3, crypto 2,
  cts 2, energywise 2, lacp 2, pagp 2, xconnect 2,
  access-session 1, channel-group 1, eapol 1, mac 1, pnp 1.

**Scope of this tranche: the 113 interface-native GO classes**
(86 range / 27 enumeration; 79 probe-eligible, of which 77
SR/TE-eligible after the v93/v104 IV-only rule for single-member
enumerations — eapol/eth-type and plim cos-range/range-val keep
IV depth only). **Deferred, not NO-GO: the 192 protocol-subtree
GO classes** (ospfv3 103, isis 42, ip 35, ipv6 12) — they
arbitrate, but they are protocol-family ground under an interface
key and are left for their own future tranches (the v104/v114 §1
pattern). The 62 NO-GO classes are excluded at plan time in the
generator (NO_GO set, §3). Scoped library UNMODIFIED (B1 stands).

## 2. Reservations (holdout first)

Interface list key is the interface name. Train contexts:
FiftyGigabitEthernet names 1/0/1, 1/0/2, 1/0/3 (VARIANT_CTXS
rotation, the v114 pattern; pid/ip dummy fields carried for
non-name list keys). Holdout context: name 1/0/24 ONLY — never in
any train record (asserted in-generator by the 1/0/24 marker
check), with holdout IP 10.124.0.1 (new for v124; the v114
10.114.0.1 pool is not reused) and the disjoint holdout value
pools of the _values_for derivation. Holdout is generated BEFORE
the train parts; zero prompt overlap with any prior file is gated
in-generator and independently verified. Reserved holdout pools
(20,220 reserved-list interface facts, 2,300 reserved-hash
non-interface facts) stay holdout-only and are NOT used here —
reservations are fresh names/values only. Note: the interface
NAME values (1/0/1 etc.) coincide with the GigabitEthernet /
TenGigabitEthernet / FortyGigabitEthernet tranches' names, but
every prompt carries the FiftyGigabitEthernet list key and full
FiftyGig path, so no prompt can collide with a v93–v123 record
(gated by the dedupe check against every earlier file, as always).

## 3. Generation (the v114 method, unchanged)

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
- Splits: per-part dev quota 26 (the v114 pattern). Prompt dedupe
  against every earlier split/part/holdout, gated in-generator;
  every batch independently verified by fresh checker code
  (verify_v124_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v124.py` (adapted from gen_corpus_v114.py;
disclosed adaptations: FortyGigabitEthernet →
FiftyGigabitEthernet in all paths, profile/part naming fgi →
50gi, version ids v114 → v124, holdout IP 10.114.0.1 →
10.124.0.1, tranche 111 → 121, class-count assertions 112/76 →
113/77, the one surplus NO_GO entry ipv6/ospf/process/id removed
(the v124 probe arbitrated its FiftyGigabitEthernet counterpart
GO; it sits in a deferred subtree and has no effect on this
tranche either way), finalize base-file set extended with the
v114–v123 additions, NO-GO comment and blocker text updated with
the v124 probe numbers above; rule logic, value derivations and
split quotas carried unchanged).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP PM-only; ip/ipv6 top-level trees NO-GO
  (v92). The 62 FiftyGig NO-GO classes and the 1 PRE_EXCLUDED
  class join the documented NO-GO tail. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train.

## 5. After v124

RS profiles over the 113 classes' range leaves (v125), then the
deferred protocol-under-FiftyGig subtrees (ospfv3 first, the
v95/v106 order), the remaining interface list types (same method),
further cross-family compositions, or the held B1 library
extension. Training stays held until Avinash says run it in chat.
