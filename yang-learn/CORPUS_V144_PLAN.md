# Corpus v144 plan — DEPTH tranche 141 (IV + SR/TE, /native/interface/FourHundredGigE, interface-native subtrees)

Status: written 2026-12-07 BEFORE any v144 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v143 completed every protocol
subtree deferred in v134 (ospfv3 v136/v137, isis v138/v139, ip
v140/v141, ipv6 v142/v143 under TwoHundredGigE), and with it the
TwoHundredGigE interface-type map reached full depth; Avinash
judged coverage sufficient on 2026-12-07 and launched the
full-corpus training run on the corrected v143 snapshot at his own
word (that run proceeds separately on the free tier; this tranche
is dataset generation for later snapshots only — it launches NO
training, spends $0, and publishes nothing to Hugging Face). This
tranche opens the frontier the v143 log named next: **the other
interface list types**, continuing with FourHundredGigE — the next
Ethernet-like list type after TwoHundredGigE in speed order
that is NOT one of the twenty-nine reserved holdout lists (v21 plan
§2; TwentyFiveGigE and HundredGigE are reserved and stay
holdout-only), scoped exactly as v134 scoped
TwoHundredGigE — the INTERFACE-NATIVE subtrees only. RS over
these classes is deferred to v145 (the v134→v135 pattern).
FourHundredGigE is NOT one of the twenty-nine reserved
holdout lists, so no reserved pool is touched; reservations below
are fresh names/values only, as in v93/v104/v114/v124/v134.

Baseline (counted on disk 2026-12-07, manifest accounting): train
141,891 / dev 7,500 / holdouts 21,909; coverage strict 75,134 raw /
39,775 normalized (97.5% of the 77,026 goal).

## 1. Yangson arbitration probe (run pre-generation, 2026-12-07)

Probe: `probe_v144.py` in the goal's hidden_files/v144probe/ — the
v134 probe (unqualified-`interface` encoding) adapted only by the
list-type name (TwoHundredGigE → FourHundredGigE) and
the output directory; one valid + one bad instance per class,
yangson verdicts only, scoped library UNMODIFIED. Results
(probe_out.txt + probe_v144_result.json in hidden_files/v144probe/):

- FourHundredGigE slice: **364 candidates** (transp-distinct,
  range/enumeration, no must/when, no union, defining module in the
  scoped library), **1 PRE_EXCLUDED**
  (/native/interface/FourHundredGigE/evpn/ethernet-segment/
  identifier/type/identifier-type — the same multi-range type as
  the Gi/TenGig/FortyGig/FiftyGig/TwoHundredGigE PRE_EXCLUDED class).
- Arbitration: **303 GO / 61 NO-GO** (728 instances).
- Differences vs the TwoHundredGigE probe (364 candidates,
  303 GO / 61 NO-GO): NONE — the counts are identical and the GO,
  NO-GO and PRE_EXCLUDED sets are identical after list-type
  normalization (303/303 GO and 61/61 NO-GO classes of this probe
  are in the renamed v134 sets; verified by direct set comparison
  of probe_v144_result.json against probe_v134_result.json). As
  under TwoHundredGigE, the three `cts` classes do not exist at
  all under FourHundredGigE.
- GO by subtree: ospfv3 103, isis 42, ip 35, plim 33,
  switchport-config 16, l2protocol-tunnel 14, ipv6 12,
  carrier-delay 6, evpn 4, mpls 4, srr-queue 4, backup 3, lisp 3,
  loopback 3, port-settings 3, uplink-extension 3, crypto 2,
  energywise 2, lacp 2, pagp 2, xconnect 2,
  access-session 1, channel-group 1, eapol 1, mac 1, pnp 1.

**Scope of this tranche: the 111 interface-native GO classes**
(84 range / 27 enumeration; 77 probe-eligible, of which 75
SR/TE-eligible after the v93/v104 IV-only rule for single-member
enumerations — eapol/eth-type and plim cos-range/range-val keep
IV depth only). **Deferred, not NO-GO: the 192 protocol-subtree
GO classes** (ospfv3 103, isis 42, ip 35, ipv6 12) — they
arbitrate, but they are protocol-family ground under an interface
key and are left for their own future tranches (the v104/v114/v124/v134 §1
pattern). The 61 NO-GO classes are excluded at plan time in the
generator (NO_GO set, §3). Scoped library UNMODIFIED (B1 stands).

## 2. Reservations (holdout first)

Interface list key is the interface name. Train contexts:
FourHundredGigE names 1/0/1, 1/0/2, 1/0/3 (VARIANT_CTXS
rotation, the v134 pattern; pid/ip dummy fields carried for
non-name list keys). Holdout context: name 1/0/24 ONLY — never in
any train record (asserted in-generator by the 1/0/24 marker
check), with holdout IP 10.144.0.1 (new for v144; the v134
10.134.0.1 pool is not reused) and the disjoint holdout value
pools of the _values_for derivation. Holdout is generated BEFORE
the train parts; zero prompt overlap with any prior file is gated
in-generator and independently verified. Reserved holdout pools
(20,220 reserved-list interface facts, 2,300 reserved-hash
non-interface facts) stay holdout-only and are NOT used here —
reservations are fresh names/values only. Note: the interface
NAME values (1/0/1 etc.) coincide with the GigabitEthernet /
TenGigabitEthernet / FortyGigabitEthernet / FiftyGigabitEthernet /
TwoHundredGigE tranches' names, but
every prompt carries the FourHundredGigE list key and full
FourHundredGigE path, so no prompt can collide with a v93–v143 record
(gated by the dedupe check against every earlier file, as always).

## 3. Generation (the v134 method, unchanged)

- IV over all 111 classes (train: per class the _iv_cases_train
  rotation over 2 contexts; holdout: holdout pools, 1 bad + 1
  valid).
- SR/TE over the 75 eligible classes only (not key-target, no
  choice/case ancestor, not a single-member enumeration): op
  rotation set/add/unset by class index, 4 variants per class;
  holdout 1 scenario per class. SR/TE states use the corrected
  unqualified-interface encoding throughout (build_state _qkey).
- Verdicts ONLY from yangson against the scoped library; intended
  labels yangson disagrees with are DROPPED, never relabeled.
  SR/TE additionally apply-checked (v4 transparent applier).
- Splits: per-part dev quota 26 (the v134 pattern). Prompt dedupe
  against every earlier split/part/holdout, gated in-generator;
  every batch independently verified by fresh checker code
  (verify_v144_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v144.py` (adapted from gen_corpus_v134.py;
disclosed adaptations: TwoHundredGigE →
FourHundredGigE in all paths, profile/part naming 200g →
400g, version ids v134 → v144, holdout IP 10.134.0.1 →
10.144.0.1, tranche 131 → 141, class-count assertions UNCHANGED
at 111/75 (the v144 probe sets are identical to v134's after
list-type normalization, verified above), the NO_GO set renamed
only (the same 61 classes after normalization), finalize base-file
set extended with the v134–v143 additions, NO-GO comment and
blocker text updated with the v144 probe numbers (identical
counts to v134); rule logic, value derivations and
split quotas carried unchanged).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP PM-only; ip/ipv6 top-level trees NO-GO
  (v92). The 61 FourHundredGigE NO-GO classes and the 1 PRE_EXCLUDED
  class join the documented NO-GO tail. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train.

## 5. After v144

RS profiles over the 111 classes' range leaves (v145), then the
deferred protocol-under-FourHundredGigE subtrees (ospfv3 first, the
v95/v106 order), the remaining interface list types (same method),
further cross-family compositions, or the held B1 library
extension. No new training is launched by this tranche: the
full-corpus run on the corrected v143 snapshot was launched at
Avinash's word on 2026-12-07 and proceeds separately; v144 records
land in later snapshots.
