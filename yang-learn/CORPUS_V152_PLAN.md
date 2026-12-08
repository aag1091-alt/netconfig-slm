# Corpus v152 plan — DEPTH tranche 149 (IV + SR/TE, /native/interface/FourHundredGigE/ipv6 only)

Status: written 2026-12-08 BEFORE any v152 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v144 took the 111
interface-native FourHundredGigE GO classes (IV/SR/TE) and v145
their RS profiles; v146 took ospfv3-under-FourHundredGigE (103
classes) and v147 its RS profiles; v148 took isis-under-
FourHundredGigE (42 classes) and v149 its RS profiles; v150 took
ip-under-FourHundredGigE (35 classes) and v151 its RS profiles.
This tranche takes the FOURTH and LAST of the protocol subtrees
v144 deferred: **ipv6 under FourHundredGigE only**, mirroring
v142's ipv6-under-TwoHundredGigE tranche with the list type
changed, exactly as v150 mirrored v140 and v148 mirrored v138.
RS over these classes is deferred to v153 (the v150→v151 pattern).
The full-corpus training run on the corrected v143 snapshot was
launched at Avinash's word on 2026-12-07 and proceeds separately;
this tranche launches NO training, spends $0, and publishes
nothing to Hugging Face — its records land in later snapshots.

Baseline (counted on disk 2026-12-08, manifest accounting): train
146,898 / dev 7,821 / holdouts 23,347; coverage strict 75,134 raw /
39,775 normalized (97.5% of the 77,026 goal).

## 1. Probe basis (reused from CORPUS_V144_PLAN.md §1, 2026-12-07, plus a v152 derivation confirmation)

The FourHundredGigE slice of the /native/interface tree held 364
transp-distinct candidates. Probe (v144 chain builder with the
unqualified-`interface` encoding): **303 GO / 61 NO-GO /
1 PRE_EXCLUDED**. GO by subtree included **ipv6 12**; the 192
protocol-subtree GO classes (ospfv3 103, isis 42, ip 35, ipv6 12)
were DEFERRED, not NO-GO. The v144 GO, NO-GO and PRE_EXCLUDED sets
are identical to the v134 TwoHundredGigE sets after list-type
normalization (verified by direct set comparison in the v144 plan).

**Scope of this tranche: the 12 ipv6-under-FourHundredGigE GO
classes.** No fresh yangson probe is run: the v144 probe results
are reused as the arbitration basis, exactly as v142 reused the
v134 GO supply for ipv6-under-TwoHundredGigE and v150 reused the
v144 GO supply for ip-under-FourHundredGigE. The class
derivation in gen_corpus_v152.py (same filter as the probe:
range/enumeration, no must/when, no union, leaf's defining module
in the scoped library, transp-distinct, minus NO_GO, subtree == ipv6)
was run pre-generation as a confirmation count on 2026-12-08
(in-memory derivation from the v150 generator's helpers, no
generator file written before this plan) and derived
**exactly 12 classes (10 range / 2 enumeration), 0 PRE_EXCLUDED**
— matching the probe and the v142 TwoHundredGigE set after
list-type normalization. The 12 classes:

Range (10):
- `/native/interface/FourHundredGigE/ipv6/nd/ra/interval/interval_sec` — uint16 4..65535
- `/native/interface/FourHundredGigE/ipv6/nd/ra/specific-route/lifetime` — uint32 0..4294967295
- `/native/interface/FourHundredGigE/ipv6/ospf/cost` — uint16 1..65535
- `/native/interface/FourHundredGigE/ipv6/ospf/dead-interval` — uint16 1..65535
- `/native/interface/FourHundredGigE/ipv6/ospf/hello-interval` — uint32 1..65535
- `/native/interface/FourHundredGigE/ipv6/ospf/packet-size` — uint32 576..10000
- `/native/interface/FourHundredGigE/ipv6/ospf/priority` — uint8 0..255
- `/native/interface/FourHundredGigE/ipv6/ospf/process/instance` — uint8 0..31
- `/native/interface/FourHundredGigE/ipv6/ospf/retransmit-interval` — uint32 1..65535
- `/native/interface/FourHundredGigE/ipv6/ospf/transmit-delay` — uint32 1..65535

Enumeration (2):
- `/native/interface/FourHundredGigE/ipv6/nd/ra/specific-route/preference` — {High, Medium, Low}
- `/native/interface/FourHundredGigE/ipv6/ospf/database-filter/all` — {out} (IV-only: choice ancestor + single-member enumeration)

SR/TE eligibility by the established rule (not key-target, no
choice/case ancestor, not a single-member enumeration):
**11 classes** (ineligible: only ospf/database-filter/all, IV
depth only). The generator asserts 12 / 11. The ipv6 NO-GO classes
of the probe (the ipv6 entries in the 61-class NO_GO set — dhcp
relay source-interface classes, flow monitor-new
direction/subtraffic, nd ns-interval / reachable-time /
router-preference, ospf ipsec spi classes) stay excluded; the full
61-class NO_GO set is kept in the generator for provenance (it
equals the v144 FourHundredGigE NO_GO set, carried from v142 with
the list-type rename). Scoped library UNMODIFIED (B1 stands).

## 2. Reservations (holdout first)

Interface list key is the interface name. Train contexts:
FourHundredGigE names 1/0/1, 1/0/2, 1/0/3 (VARIANT_CTXS
rotation, the v144 pattern; pid/ip dummy fields carried for
non-name list keys). Holdout context: name 1/0/24 ONLY — never in
any train record (asserted in-generator by the 1/0/24 marker
check), with holdout IP 10.152.0.1 (new for v152) and the disjoint
holdout value pools of the _values_for derivation. Holdout is
generated BEFORE the train parts; zero prompt overlap with any
prior file is gated in-generator and independently verified.
Reserved holdout pools (20,220 reserved-list interface facts,
2,300 reserved-hash non-interface facts) stay holdout-only and are
NOT used here — reservations are fresh names/values only. Note:
the interface NAME values coincide with the GigabitEthernet /
TenGigabitEthernet / FortyGigabitEthernet / FiftyGigabitEthernet /
TwoHundredGigE tranches' names, but every prompt carries the
FourHundredGigE list key and full FourHundredGigE path, so no
prompt can collide with a v93–v151 record (gated by the dedupe
check against every earlier file, as always).

## 3. Generation (the v144 method, unchanged)

- IV over all 12 classes (train: per class the _iv_cases_train
  rotation over 2 contexts; holdout: holdout pools, 1 bad + 1
  valid).
- SR/TE over the 11 eligible classes only: op rotation
  set/add/unset by class index, 4 variants per class; holdout 1
  scenario per class. SR/TE states use the corrected
  unqualified-interface encoding throughout (build_state _qkey).
- Verdicts ONLY from yangson against the scoped library; intended
  labels yangson disagrees with are DROPPED, never relabeled.
  SR/TE additionally apply-checked (v4 transparent applier).
- Splits: per-part dev quota 26 (the v144 pattern). Prompt dedupe
  against every earlier split/part/holdout, gated in-generator;
  every batch independently verified by fresh checker code
  (verify_v152_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v152.py` (adapted from gen_corpus_v142.py;
disclosed adaptations: TwoHundredGigE → FourHundredGigE in all
paths, v142 → v152, tranche 139 → 149, holdout IP 10.142.0.1 →
10.152.0.1, frozen range v1–v141 → v1–v151, RS deferral v143 →
v153, finalize base-file set extended with the v142–v151
additions, part names iv_200ipv6/srte_200ipv6 → iv_400ipv6/
srte_400ipv6, class/record id prefixes vc_142/scen142 →
vc_152/scen152 (and the _iv_rec/_srte_pair function suffixes),
assertions UNCHANGED at 12 classes / 11 SR-TE-eligible
(derivation confirmed pre-generation 2026-12-08: exactly 12
classes, 10 range / 2 enumeration, 0 PRE_EXCLUDED — the v144
probe's ipv6 set, which is the v142 TwoHundredGigE set after
list-type normalization); the NO_GO set is carried with the
FourHundredGigE rename (the v144 probe's 61-class set, identical
to v142's after normalization); probe references v134 → v144
with the FourHundredGig probe numbers; rule logic, value
derivations and split quotas carried unchanged. The adapted
generator is diffed against gen_corpus_v142.py (normalizing the
renamed tokens) before any generation: the only differences are
the intended version/list-type changes above).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP PM-only; ip/ipv6 top-level trees NO-GO
  (v92). The 61 FourHundredGigE NO-GO classes and the 1 PRE_EXCLUDED
  class of the v144 probe remain excluded. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train.

## 5. After v152

RS profiles over the 12 classes' range leaves (v153), then the
other interface list types (same method), cross-family
compositions tranche 2+, or the held B1 library extension. With
v152 (+ v153 RS) the protocol-under-FourHundredGigE subtrees
deferred in v144 are all built (ospfv3 v146/v147, isis v148/v149,
ip v150/v151, ipv6 v152) and the FourHundredGigE interface-type
map is at full depth. Training stays held until Avinash says run
it in chat (the separately launched v143 full-corpus run proceeds
on its own; v152 records land in later snapshots).
