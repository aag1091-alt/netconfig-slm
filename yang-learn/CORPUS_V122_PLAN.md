# Corpus v122 plan — DEPTH tranche 119 (IV + SR/TE, /native/interface/FortyGigabitEthernet/ipv6 only)

Status: written 2026-12-06 BEFORE any v122 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v114 took the 112
interface-native FortyGigabitEthernet GO classes (IV/SR/TE) and v115
their RS profiles; v116 took ospfv3-under-FortyGig (103 classes) and
v117 its RS profiles; v118 took isis-under-FortyGig (42 classes) and
v119 its RS profiles; v120 took ip-under-FortyGig (35 classes) and
v121 its RS profiles. This tranche takes the FOURTH and LAST of the
protocol subtrees v114 deferred: **ipv6 under FortyGigabitEthernet
only**, mirroring v112's ipv6-under-TenGigabitEthernet tranche with the
list type changed. RS over these classes is deferred to v123 (the
v120→v121 pattern).

Baseline (counted on disk 2026-12-06, manifest accounting): train
130,448 / dev 6,632 / holdouts 18,531; coverage strict 75,125 raw /
39,775 normalized (97.5% of the 77,026 goal).

## 1. Probe basis (reused from CORPUS_V114_PLAN.md §1, 2026-12-06, plus a v122 derivation confirmation)

The FortyGigabitEthernet slice of the /native/interface tree held 366
transp-distinct candidates. First probe (v90 chain builder,
unchanged): 0 GO / 366 NO-GO — an artefact of the chain builder
qualifying the `interface` member; every known-valid
FortyGigabitEthernet instance encodes it UNQUALIFIED. Re-probe with
the unqualified-`interface` encoding: **303 GO / 63 NO-GO /
1 PRE_EXCLUDED**. GO by subtree included **ipv6 11**; the 191
protocol-subtree GO classes (ospfv3 103, isis 42, ip 35, ipv6 11)
were DEFERRED, not NO-GO (the GO set is identical to
TenGigabitEthernet's after list-type normalization except
cts/role-based/sgt-map/sgt, which is not a FortyGigabitEthernet
candidate at all).

**Scope of this tranche: the 11 ipv6-under-FortyGigabitEthernet GO
classes.** No fresh yangson probe is run: the v114 re-probe results
are reused as the arbitration basis, exactly as v116/v118/v120
reused them for ospfv3/isis/ip. The class derivation in
gen_corpus_v122.py (same filter as the probe: range/enumeration, no
must/when, no union, leaf's defining module in the scoped library,
transp-distinct, minus NO_GO, subtree == ipv6) was run
pre-generation as a confirmation count on 2026-12-06 and derived
**exactly 11 classes (9 range / 2 enumeration), 0 PRE_EXCLUDED** —
matching the probe and the v112 TenGigabitEthernet set. The 11 classes:

Range (9):
- `/native/interface/FortyGigabitEthernet/ipv6/nd/ra/interval/interval_sec` — uint16 4..65535
- `/native/interface/FortyGigabitEthernet/ipv6/nd/ra/specific-route/lifetime` — uint32 0..4294967295
- `/native/interface/FortyGigabitEthernet/ipv6/ospf/cost` — uint16 1..65535
- `/native/interface/FortyGigabitEthernet/ipv6/ospf/dead-interval` — uint16 1..65535
- `/native/interface/FortyGigabitEthernet/ipv6/ospf/hello-interval` — uint32 1..65535
- `/native/interface/FortyGigabitEthernet/ipv6/ospf/packet-size` — uint32 576..10000
- `/native/interface/FortyGigabitEthernet/ipv6/ospf/priority` — uint8 0..255
- `/native/interface/FortyGigabitEthernet/ipv6/ospf/retransmit-interval` — uint32 1..65535
- `/native/interface/FortyGigabitEthernet/ipv6/ospf/transmit-delay` — uint32 1..65535

Enumeration (2):
- `/native/interface/FortyGigabitEthernet/ipv6/nd/ra/specific-route/preference` — {High, Medium, Low}
- `/native/interface/FortyGigabitEthernet/ipv6/ospf/database-filter/all` — {out} (IV-only: choice ancestor + single-member enumeration)

SR/TE eligibility by the established rule (not key-target, no
choice/case ancestor, not a single-member enumeration):
**10 classes** (ineligible: only
ospf/database-filter/all, IV depth only).
The generator asserts 11 / 10. The ipv6 NO-GO classes of the probe
(the ipv6 entries in the 63-class NO_GO set — dhcp relay
source-interface classes, flow monitor-new direction/subtraffic,
nd ns-interval / reachable-time / router-preference, ospf ipsec spi
classes and ospf process id) stay excluded; the full 63-class
NO_GO set is kept in the generator for provenance (it equals the
v114 FortyGigabitEthernet NO_GO set, carried from v120).
Scoped library UNMODIFIED (B1 stands).

## 2. Reservations (holdout first)

Interface list key is the interface name. Train contexts:
FortyGigabitEthernet1/0/1, 1/0/2, 1/0/3 (VARIANT_CTXS rotation, the
v114 pattern; pid/ip dummy fields carried for non-name list keys).
Holdout context: FortyGigabitEthernet1/0/24 ONLY — never in any train
record (asserted in-generator by the 1/0/24 marker check), with
holdout IP 10.122.0.1 (new for v122) and the disjoint holdout value
pools of the _values_for derivation. Holdout is generated BEFORE
the train parts; zero prompt overlap with any prior file is gated
in-generator and independently verified. Reserved holdout pools
(20,220 reserved-list interface facts, 2,300 reserved-hash
non-interface facts) stay holdout-only and are NOT used here —
reservations are fresh names/values only. Note: the interface NAME
values coincide with the GigabitEthernet / TenGigabitEthernet
tranches' names, but every prompt carries the FortyGigabitEthernet
list key and full FortyGig path, so no prompt can collide with a
v93–v121 record (gated by the dedupe check against every earlier
file, as always).

## 3. Generation (the v114 method, unchanged)

- IV over all 11 classes (train: per class the _iv_cases_train
  rotation over 2 contexts; holdout: holdout pools, 1 bad + 1 valid).
- SR/TE over the 10 eligible classes only: op rotation
  set/add/unset by class index, 4 variants per class; holdout 1
  scenario per class. SR/TE states use the corrected
  unqualified-interface encoding throughout (build_state _qkey).
- Verdicts ONLY from yangson against the scoped library; intended
  labels yangson disagrees with are DROPPED, never relabeled.
  SR/TE additionally apply-checked (v4 transparent applier).
- Splits: per-part dev quota 26 (the v114 pattern). Prompt dedupe
  against every earlier split/part/holdout, gated in-generator;
  every batch independently verified by fresh checker code
  (verify_v122_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP PM-only; ip/ipv6 top-level trees NO-GO
  (v92). The 63 FortyGig NO-GO classes and the 1 PRE_EXCLUDED class
  of the v114 probe remain excluded. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for train.

## 5. After v122

RS profiles over the 11 classes' range leaves (v123), then the
other interface list types (same method), cross-family
compositions tranche 2+, or the held B1 library extension. With
v122 (+ v123 RS) the protocol-under-FortyGigabitEthernet subtrees
deferred in v114 are all built (ospfv3 v116/v117, isis v118/v119,
ip v120/v121, ipv6 v122). Training stays held until Avinash says
run it in chat.
