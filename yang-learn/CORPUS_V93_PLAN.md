# Corpus v93 plan — DEPTH tranche 91 (IV + SR/TE, /native/interface/GigabitEthernet, interface-native subtrees)

Status: written 2026-12-05 BEFORE any v93 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v92 closed /native/ip +
/native/ipv6 as B1 NO-GO; the one large tree never depth-probed was
/native/interface. This tranche scopes ONE list type —
GigabitEthernet (368 transp-distinct candidate classes of the
tree's 8,410; every Ethernet-like type repeats the same subtrees) —
and within it the INTERFACE-NATIVE subtrees only. RS is deferred
to v94 (the v90→v91 pattern).

## 1. Yangson arbitration probes (run pre-generation, 2026-12-05)

Inventory (wide pyang facts via gen_corpus_v4.wide_facts, the v90
filter: range or enumeration type, no must/when, no union, leaf's
defining module in the scoped library, transp-distinct): the full
/native/interface tree holds 8,410 classes (65,603 facts; 21,269
further candidate facts module-filtered). GigabitEthernet slice:
**368 candidates** (253+ range / enumeration across 38 subtrees),
**1 PRE_EXCLUDED** (/native/interface/GigabitEthernet/evpn/
ethernet-segment/identifier/type/identifier-type — multi-range
type the _values_for derivation cannot build, the v90 precedent).

First probe (v90 chain builder, unchanged): **0 GO / 368 NO-GO** —
every valid instance rejected, every bad instance rejected at
/Cisco-IOS-XE-native:nat. Per the v92 control-check discipline this
was NOT taken at face value: every known-valid GigabitEthernet
instance on record (v3 corpus, Phase 2 access-port probe) encodes
the `interface` member UNQUALIFIED, while the chain builder
qualified it (Cisco-IOS-XE-interfaces:interface) because its
defining module differs from its parent's. Control (5 diverse
classes, both encodings): with `interface` unqualified,
carrier-delay/msec and access-session/limit/max-limit arbitrated
correctly (valid accepted; bad rejected at the target leaf);
duplex failed under both encodings. The v32 AAA precedent: the
encoding yangson accepts is found by probe and used, disclosed —
no state content was enriched and no label changed.

Re-probe (identical except the `interface` member unqualified;
736 instances, one valid + one bad per class): **304 GO / 64
NO-GO**. GO classes by subtree: ospfv3 103, isis 42, ip 35,
plim 33, switchport-config 16, l2protocol-tunnel 14, ipv6 11,
carrier-delay 6, evpn 4, mpls 4, srr-queue 4, backup 3, lisp 3,
loopback 3, port-settings 3, uplink-extension 3, crypto 2,
cts 2, energywise 2, lacp 2, pagp 2, xconnect 2, access-session 1,
channel-group 1, eapol 1, mac 1, pnp 1.

**Scope of this tranche: the 113 interface-native GO classes**
(86 range / 27 enumeration; 79 probe-eligible, of which 77
SR/TE-eligible after the v90 IV-only rule for single-member
enumerations — eapol/eth-type and plim cos-range/range-val keep
IV depth only). **Deferred, not
NO-GO: the 191 protocol-subtree GO classes** (ospfv3 103, isis 42,
ip 35, ipv6 11) — they arbitrate, but they are protocol-family
ground under an interface key and are left for their own future
tranches. The 64 NO-GO classes are excluded at plan time in the
generator (NO_GO set, §3). Scoped library UNMODIFIED (B1 stands).

## 2. Reservations (holdout first)

Interface list key is the interface name. Train contexts:
GigabitEthernet1/0/1, 1/0/2, 1/0/3 (VARIANT_CTXS rotation, the v90
pattern; pid/ip dummy fields carried for non-name list keys).
Holdout context: GigabitEthernet1/0/24 ONLY — never in any train
record (asserted in-generator by the 1/0/24 marker check), with
the disjoint holdout value pools of the _values_for derivation.
Holdout is generated BEFORE the train parts; zero prompt overlap
with any prior file is gated in-generator and independently
verified. Reserved holdout pools (20,220 reserved-list interface
facts, 2,300 reserved-hash non-interface facts) stay holdout-only
and are NOT used here — reservations are fresh names/values only.

## 3. Generation (the v90 method, unchanged)

- IV over all 113 classes (train: per class the _iv_cases_train
  rotation over 2 contexts; holdout: holdout pools, 1 bad + 1 valid).
- SR/TE over the 77 eligible classes only (not key-target, no
  choice/case ancestor, not a single-member enumeration): op
  rotation set/add/unset by class index, 4 variants per class;
  holdout 1 scenario per class. SR/TE states use the corrected
  unqualified-interface encoding throughout (build_state _qkey).
- Verdicts ONLY from yangson against the scoped library; intended
  labels yangson disagrees with are DROPPED, never relabeled.
  SR/TE additionally apply-checked (v4 transparent applier).
- Splits: per-part dev quota 26 (the v90 pattern). Prompt dedupe
  against every earlier split/part/holdout, gated in-generator;
  every batch independently verified by fresh checker code
  (verify_v93_*.py) before finalize.
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP PM-only; ip/ipv6 top-level trees NO-GO
  (v92). The 64 Gi NO-GO classes and the 1 PRE_EXCLUDED class join
  the documented NO-GO tail. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for train.

## 5. After v93

RS profiles over the 113 classes' range leaves (v94), then the
deferred protocol-under-Gi subtrees (ospfv3 first), the other
interface list types (same subtrees under TenGigabitEthernet etc. —
new transp classes, same method), cross-family compositions, or
the held B1 library extension.
