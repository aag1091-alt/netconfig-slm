# Corpus v104 plan — DEPTH tranche 101 (IV + SR/TE, /native/interface/TenGigabitEthernet, interface-native subtrees)

Status: written 2026-12-06 BEFORE any v104 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v93 took the 113
interface-native GigabitEthernet GO classes (IV/SR/TE) and v94 their
RS profiles; v95–v103 then completed every protocol subtree v93
deferred under GigabitEthernet (ospfv3 v95/v96, isis v97/v99 —
the v98 slot went to COMPOSITION tranche 1 — ip v100/v101, ipv6
v102/v103). This tranche opens the frontier the v93/v102/v103 logs
named next: **the other interface list types**, starting with
TenGigabitEthernet, scoped exactly as v93 scoped GigabitEthernet —
the INTERFACE-NATIVE subtrees only. RS over these classes is
deferred to v105 (the v93→v94 pattern).

Baseline (counted on disk 2026-12-06, manifest accounting): train
119,924 / dev 5,920 / holdouts 15,481; coverage strict 75,118 raw /
39,775 normalized (97.5% of the 77,026 goal).

## 1. Yangson arbitration probe (run pre-generation, 2026-12-06)

Probe: `probe_v104.py` in the goal's hidden_files/v104probe/ — the
v93 re-probe (probe_v93b.py, unqualified-`interface` encoding)
adapted only by the list-type name (GigabitEthernet →
TenGigabitEthernet) and the output directory; one valid + one bad
instance per class, yangson verdicts only, scoped library
UNMODIFIED. Results (probe_out.txt + probe_v104_result.json in
hidden_files/v104probe/):

- TenGigabitEthernet slice: **367 candidates** (transp-distinct,
  range/enumeration, no must/when, no union, defining module in the
  scoped library), **1 PRE_EXCLUDED**
  (/native/interface/TenGigabitEthernet/evpn/ethernet-segment/
  identifier/type/identifier-type — the same multi-range type as
  the Gi PRE_EXCLUDED class, the v90/v93 precedent).
- Arbitration: **304 GO / 63 NO-GO** (734 instances).
- The GO set is IDENTICAL to the GigabitEthernet GO set after
  list-type normalization (304/304 paths match the v93 re-probe).
  The one difference vs the Gi slice: `mrp/ring` — a Gi candidate
  arbitrated NO-GO — is not a TenGigabitEthernet candidate at all
  (the path does not exist under TenGigabitEthernet), which is why
  TenGig has 367 candidates / 63 NO-GO vs Gi's 368 / 64.
- GO by subtree is identical to Gi's: ospfv3 103, isis 42, ip 35,
  plim 33, switchport-config 16, l2protocol-tunnel 14, ipv6 11,
  carrier-delay 6, evpn 4, mpls 4, srr-queue 4, backup 3, lisp 3,
  loopback 3, port-settings 3, uplink-extension 3, crypto 2,
  cts 2, energywise 2, lacp 2, pagp 2, xconnect 2,
  access-session 1, channel-group 1, eapol 1, mac 1, pnp 1.

**Scope of this tranche: the 113 interface-native GO classes**
(86 range / 27 enumeration by the Gi-identical set; 79
probe-eligible, of which 77 SR/TE-eligible after the v93 IV-only
rule for single-member enumerations — eapol/eth-type and plim
cos-range/range-val keep IV depth only, exactly as in v93).
**Deferred, not NO-GO: the 191 protocol-subtree GO classes**
(ospfv3 103, isis 42, ip 35, ipv6 11) — they arbitrate, but they
are protocol-family ground under an interface key and are left
for their own future tranches (the v93 §1 pattern). The 63 NO-GO
classes are excluded at plan time in the generator (NO_GO set,
§3). Scoped library UNMODIFIED (B1 stands).

## 2. Reservations (holdout first)

Interface list key is the interface name. Train contexts:
TenGigabitEthernet names 1/0/1, 1/0/2, 1/0/3 (VARIANT_CTXS
rotation, the v93 pattern; pid/ip dummy fields carried for
non-name list keys). Holdout context: name 1/0/24 ONLY — never in
any train record (asserted in-generator by the 1/0/24 marker
check), with holdout IP 10.104.0.1 (new for v104; the v93
10.93.0.1 and v102 10.100.0.1 pools are not reused) and the
disjoint holdout value pools of the _values_for derivation.
Holdout is generated BEFORE the train parts; zero prompt overlap
with any prior file is gated in-generator and independently
verified. Reserved holdout pools (20,220 reserved-list interface
facts, 2,300 reserved-hash non-interface facts) stay holdout-only
and are NOT used here — reservations are fresh names/values only.
Note: the interface NAME values (1/0/1 etc.) coincide with the
GigabitEthernet tranches' names, but every prompt carries the
TenGigabitEthernet list key and full TenGig path, so no prompt
can collide with a v93–v103 record (gated by the dedupe check
against every earlier file, as always).

## 3. Generation (the v93 method, unchanged)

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
- Splits: per-part dev quota 26 (the v93 pattern). Prompt dedupe
  against every earlier split/part/holdout, gated in-generator;
  every batch independently verified by fresh checker code
  (verify_v104_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing. The
  candidate-v98 Tinker run (launched at Avinash's word, separate
  work) is observed and left untouched by this job.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP PM-only; ip/ipv6 top-level trees NO-GO
  (v92). The 63 TenGig NO-GO classes and the 1 PRE_EXCLUDED class
  join the documented NO-GO tail. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train.

## 5. After v104

RS profiles over the 113 classes' range leaves (v105), then the
deferred protocol-under-TenGig subtrees (ospfv3 first, the
v95 order), the remaining interface list types (same method),
further cross-family compositions, or the held B1 library
extension. Training stays held until Avinash says run it in chat
(the candidate-v98 Tinker run launched at his word is separate
work, observed and left untouched by this job).
