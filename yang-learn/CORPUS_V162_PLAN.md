# Corpus v162 plan — DEPTH tranche 159 (IV + SR/TE, /native/interface/FastEthernet/ipv6 only)

Status: written 2026-12-08 BEFORE any v162 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v154 took the 113
interface-native FastEthernet GO classes (IV/SR/TE) and v155 their
RS profiles; v156 took ospfv3-under-FastEthernet (103 classes) and
v157 its RS profiles; v158 took isis-under-FastEthernet (42 classes)
and v159 its RS profiles; v160 took ip-under-FastEthernet (35
classes) and v161 its RS profiles. This tranche takes the FOURTH
and LAST of the protocol subtrees v154 deferred: **ipv6 under
FastEthernet only**, mirroring v152's ipv6-under-FourHundredGigE
tranche with the list type changed, exactly as v160 mirrored v150.
RS over these classes is deferred to v163 (the v160→v161 pattern).
This tranche launches NO training, spends $0, and publishes
nothing to Hugging Face — its records land in later snapshots.

Baseline (counted on disk 2026-12-08, manifest accounting):
train 152,414 / dev 8,213 / holdouts 24,959; coverage strict
75,136 raw / 39,775 normalized (97.5% of the 77,026 goal).

## 1. Probe basis (reused from CORPUS_V154_PLAN.md §1, 2026-12-08, plus a v162 derivation confirmation)

The FastEthernet slice of the /native/interface tree held 367
transp-distinct candidates. Probe (v154 chain builder with the
unqualified-`interface` encoding): **304 GO / 63 NO-GO /
1 PRE_EXCLUDED**. GO by subtree included **ipv6 11**; the 191
protocol-subtree GO classes (ospfv3 103, isis 42, ip 35, ipv6 11)
were DEFERRED, not NO-GO.

**Scope of this tranche: the 11 ipv6-under-FastEthernet
GO classes.** No fresh yangson probe is run: the v154 probe results
are reused as the arbitration basis, exactly as v152 reused the
v144 GO supply for ipv6-under-FourHundredGigE and v160 reused the
v154 GO supply for ip-under-FastEthernet. The class
derivation in gen_corpus_v162.py (same filter as the probe:
range/enumeration, no must/when, no union, leaf's defining module
in the scoped library, transp-distinct, minus NO_GO, subtree == ipv6)
was run pre-generation as a confirmation count on 2026-12-08
(in-memory derivation from the v160 generator's helpers, no
generator file written before this plan) and derived
**exactly 11 classes (9 range / 2 enumeration), 0 PRE_EXCLUDED**
— matching the probe. The 11 classes:

Range (9):
- `/native/interface/FastEthernet/ipv6/nd/ra/interval/interval_sec` — uint16 4..65535
- `/native/interface/FastEthernet/ipv6/nd/ra/specific-route/lifetime` — uint32 0..4294967295
- `/native/interface/FastEthernet/ipv6/ospf/cost` — uint16 1..65535
- `/native/interface/FastEthernet/ipv6/ospf/dead-interval` — uint16 1..65535
- `/native/interface/FastEthernet/ipv6/ospf/hello-interval` — uint32 1..65535
- `/native/interface/FastEthernet/ipv6/ospf/packet-size` — uint32 576..10000
- `/native/interface/FastEthernet/ipv6/ospf/priority` — uint8 0..255
- `/native/interface/FastEthernet/ipv6/ospf/retransmit-interval` — uint32 1..65535
- `/native/interface/FastEthernet/ipv6/ospf/transmit-delay` — uint32 1..65535

Enumeration (2):
- `/native/interface/FastEthernet/ipv6/nd/ra/specific-route/preference` — {High, Medium, Low}
- `/native/interface/FastEthernet/ipv6/ospf/database-filter/all` — {out} (IV-only: choice ancestor + single-member enumeration)

Difference vs the other Ethernet list types' ipv6 sets (12
classes in v102/v112/v122/v132/v142/v152): FastEthernet has NO
`ipv6/ospf/process/instance` GO class — under FastEthernet that
leaf is `ipv6/ospf/process/id`, which the v154 probe arbitrated
NO-GO (it is in the 63-class NO-GO set). Hence 11 classes here,
not 12; the v154 plan §1 recorded this difference at probe time.

SR/TE eligibility by the established rule (not key-target, no
choice/case ancestor, not a single-member enumeration):
**10 classes** (ineligible: only ospf/database-filter/all, IV
depth only). The generator asserts 11 / 10. The ipv6 NO-GO classes
of the probe (the ipv6 entries in the 63-class NO_GO set — dhcp
relay source-interface classes, flow monitor-new
direction/subtraffic, nd ns-interval / reachable-time /
router-preference, ospf ipsec spi classes, ospf process/id) stay
excluded; the full 63-class NO_GO set (taken from the v154/v160
generator) is kept in the generator for provenance.
Scoped library UNMODIFIED (B1 stands).

## 2. Reservations (holdout first)

Interface list key is the interface name. Train contexts:
FastEthernet names 1/0/1, 1/0/2, 1/0/3 (VARIANT_CTXS rotation,
the v154 pattern; pid/ip dummy fields carried for non-name list
keys). Holdout context: name 1/0/24 ONLY — never in any train
record (asserted in-generator by the 1/0/24 marker check), with
holdout IP 10.162.0.1 (new for v162; the v160 10.160.0.1 pool is
not reused) and the disjoint holdout value pools of the
_values_for derivation. Holdout is generated BEFORE the train
parts; zero prompt overlap with any prior file is gated
in-generator and independently verified. Reserved holdout pools
(20,220 reserved-list interface facts, 2,300 reserved-hash
non-interface facts) stay holdout-only and are NOT used here —
reservations are fresh names/values only. Note: the interface
NAME values (1/0/1 etc.) coincide with the other interface
tranches' names, but every prompt carries the FastEthernet list
key and full FastEthernet path, so no prompt can collide with a
v93–v161 record (gated by the dedupe check against every earlier
file, as always).

## 3. Generation (the v154 method, unchanged)

- IV over all 11 classes (train: per class the _iv_cases_train
  rotation over 2 contexts; holdout: holdout pools, 1 bad + 1
  valid).
- SR/TE over the 10 eligible classes only: op rotation
  set/add/unset by class index, 4 variants per class; holdout 1
  scenario per class. SR/TE states use the corrected
  unqualified-interface encoding throughout (build_state _qkey).
- Verdicts ONLY from yangson against the scoped library; intended
  labels yangson disagrees with are DROPPED, never relabeled.
  SR/TE additionally apply-checked (v4 transparent applier).
- Splits: per-part dev quota 26 (the v154 pattern). Prompt dedupe
  against every earlier split/part/holdout, gated in-generator;
  every batch independently verified by fresh checker code
  (verify_v162_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v162.py` (adapted from gen_corpus_v160.py;
disclosed adaptations: scope subtree ip → ipv6 in all paths,
assertions 35 classes / 27 SR/TE-eligible → 11 classes /
10 SR/TE-eligible (derivation confirmed pre-generation
2026-12-08: exactly 11 classes, 9 range / 2 enumeration,
0 PRE_EXCLUDED — the v154 probe's ipv6 set), holdout
IP 10.160.0.1 → 10.162.0.1, part names
iv_feip/srte_feip → iv_feipv6/srte_feipv6, NO_GO set carried
unchanged (the v154 generator's 63-class FastEthernet set),
finalize base-file set extended with the v160–v161 additions,
v162 ids/groups/origins, probe/deferral references updated to the
ipv6 scope (ospfv3, isis and ip complete in v156–v161; ipv6 is
the last deferred subtree), RS deferral corrected to v163; the
adapted generator is diffed against gen_corpus_v160.py
(normalizing the renamed tokens) before any generation, as in
the v160 precedent.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP PM-only; ip/ipv6 top-level trees NO-GO
  (v92). The 63 FastEthernet NO-GO classes and the 1 PRE_EXCLUDED
  class of the v154 probe remain excluded. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train.

## 5. After v162

RS profiles over the 11 classes' range leaves (v163), then the
remaining interface list types (same method), cross-family
compositions tranche 2+, or the held B1 library extension. With
v162 (+ v163 RS) the protocol-under-FastEthernet subtrees
deferred in v154 are all built (ospfv3 v156/v157, isis v158/v159,
ip v160/v161, ipv6 v162) and the FastEthernet interface-type
map is at full depth. No new training is launched by this tranche;
v162 records land in later snapshots.
