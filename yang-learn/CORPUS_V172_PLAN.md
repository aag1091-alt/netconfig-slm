# Corpus v172 plan — DEPTH tranche 169 (IV + SR/TE, /native/interface/AppGigabitEthernet/ipv6 only)

Status: written 2026-12-09 BEFORE any v172 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v164 took the 113
interface-native AppGigabitEthernet GO classes (IV/SR/TE) and v165
their RS profiles; v166 took ospfv3-under-AppGigabitEthernet (103
classes) and v167 its RS profiles; v168 took isis-under-
AppGigabitEthernet (42 classes) and v169 its RS profiles; v170 took
ip-under-AppGigabitEthernet (35 classes) and v171 its RS profiles.
This tranche takes the FOURTH and LAST of the protocol subtrees
v164 deferred: **ipv6 under AppGigabitEthernet only**, mirroring
v162's ipv6-under-FastEthernet tranche with the list type changed,
exactly as v170 mirrored v160. RS over these classes is deferred
to v173 (the v170→v171 pattern). This tranche launches NO
training, spends $0, and publishes nothing to Hugging Face — its
records land in later snapshots.

Baseline (counted on disk 2026-12-09, manifest accounting):
train 157,915 / dev 8,603 / holdouts 26,567; coverage strict
75,147 raw / 39,775 normalized (97.5% of the 77,026 goal).

## 1. Probe basis (reused from CORPUS_V164_PLAN.md §1, 2026-12-08, plus a v172 derivation confirmation)

The AppGigabitEthernet slice of the /native/interface tree held
367 transp-distinct candidates. Probe (v164 chain builder with
the unqualified-`interface` encoding): **304 GO / 63 NO-GO /
1 PRE_EXCLUDED**. GO by subtree included **ipv6 11**; the 191
protocol-subtree GO classes (ospfv3 103, isis 42, ip 35, ipv6 11)
were DEFERRED, not NO-GO. After list-type normalization the
AppGigabitEthernet GO and NO-GO sets are identical to the
v154 FastEthernet sets (verified by direct set comparison in the
v164 plan §1: GO diff ∅, NO-GO diff ∅).

**Scope of this tranche: the 11 ipv6-under-AppGigabitEthernet
GO classes.** No fresh yangson probe is run: the v164 probe results
are reused as the arbitration basis, exactly as v162 reused the
v154 GO supply for ipv6-under-FastEthernet and v170 reused the
v164 GO supply for ip-under-AppGigabitEthernet. The class
derivation in gen_corpus_v172.py (same filter as the probe:
range/enumeration, no must/when, no union, leaf's defining module
in the scoped library, transp-distinct, minus NO_GO, subtree == ipv6)
was run pre-generation as a confirmation count on 2026-12-09
(in-memory derivation from the transformed v162 generator, no
generator file written before this plan) and derived
**exactly 11 classes (9 range / 2 enumeration), 0 PRE_EXCLUDED**
— matching the probe. The transformed derivation's NO_GO set was
also compared directly against gen_corpus_v170.py's this run:
identical (63 classes). The 11 classes:

Range (9):
- `/native/interface/AppGigabitEthernet/ipv6/nd/ra/interval/interval_sec` — uint16 4..65535
- `/native/interface/AppGigabitEthernet/ipv6/nd/ra/specific-route/lifetime` — uint32 0..4294967295
- `/native/interface/AppGigabitEthernet/ipv6/ospf/cost` — uint16 1..65535
- `/native/interface/AppGigabitEthernet/ipv6/ospf/dead-interval` — uint16 1..65535
- `/native/interface/AppGigabitEthernet/ipv6/ospf/hello-interval` — uint32 1..65535
- `/native/interface/AppGigabitEthernet/ipv6/ospf/packet-size` — uint32 576..10000
- `/native/interface/AppGigabitEthernet/ipv6/ospf/priority` — uint8 0..255
- `/native/interface/AppGigabitEthernet/ipv6/ospf/retransmit-interval` — uint32 1..65535
- `/native/interface/AppGigabitEthernet/ipv6/ospf/transmit-delay` — uint32 1..65535

Enumeration (2):
- `/native/interface/AppGigabitEthernet/ipv6/nd/ra/specific-route/preference` — {High, Medium, Low}
- `/native/interface/AppGigabitEthernet/ipv6/ospf/database-filter/all` — {out} (IV-only: choice ancestor + single-member enumeration)

Difference vs the other Ethernet list types' ipv6 sets (12
classes in v102/v112/v122/v132/v142/v152): AppGigabitEthernet,
like FastEthernet, has NO `ipv6/ospf/process/instance` GO class —
under AppGigabitEthernet that leaf is `ipv6/ospf/process/id`,
which the v164 probe arbitrated NO-GO (it is in the 63-class
NO-GO set). Hence 11 classes here, not 12; the v164 plan §1
recorded this difference at probe time (the GO/NO-GO sets are
identical to FastEthernet's after normalization).

SR/TE eligibility by the established rule (not key-target, no
choice/case ancestor, not a single-member enumeration):
**10 classes** (ineligible: only ospf/database-filter/all, IV
depth only). The generator asserts 11 / 10. The ipv6 NO-GO classes
of the probe (the ipv6 entries in the 63-class NO_GO set — dhcp
relay source-interface classes, flow monitor-new
direction/subtraffic, nd ns-interval / reachable-time /
router-preference, ospf ipsec spi classes, ospf process/id) stay
excluded; the full 63-class NO_GO set (taken from the v164/v170
generator) is kept in the generator for provenance.
Scoped library UNMODIFIED (B1 stands).

## 2. Reservations (holdout first)

Interface list key is the interface name. Train contexts:
AppGigabitEthernet names 1/0/1, 1/0/2, 1/0/3 (VARIANT_CTXS rotation,
the v164 pattern; pid/ip dummy fields carried for non-name list
keys). Holdout context: name 1/0/24 ONLY — never in any train
record (asserted in-generator by the 1/0/24 marker check), with
holdout IP 10.172.0.1 (new for v172; the v170 10.170.0.1 pool is
not reused) and the disjoint holdout value pools of the
_values_for derivation. Holdout is generated BEFORE the train
parts; zero prompt overlap with any prior file is gated
in-generator and independently verified. Reserved holdout pools
(20,220 reserved-list interface facts, 2,300 reserved-hash
non-interface facts) stay holdout-only and are NOT used here —
reservations are fresh names/values only. Note: the interface
NAME values (1/0/1 etc.) coincide with the other interface
tranches' names, but every prompt carries the AppGigabitEthernet
list key and full AppGigabitEthernet path, so no prompt can collide
with a v93–v171 record (gated by the dedupe check against every
earlier file, as always).

## 3. Generation (the v164 method, unchanged)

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
- Splits: per-part dev quota 26 (the v164 pattern). Prompt dedupe
  against every earlier split/part/holdout, gated in-generator;
  every batch independently verified by fresh checker code
  (verify_v172_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v172.py` (adapted from gen_corpus_v162.py;
disclosed adaptations: FastEthernet → AppGigabitEthernet in all
paths, assertions carried at 11 classes / 10 SR/TE-eligible
(derivation confirmed pre-generation 2026-12-09: exactly 11
classes, 9 range / 2 enumeration, 0 PRE_EXCLUDED — the v164
probe's ipv6 set, identical to v162's after list-type
normalization), holdout IP 10.162.0.1 → 10.172.0.1, part names
iv_feipv6/srte_feipv6 → iv_ageipv6/srte_ageipv6, NO_GO set carried
as the AppGigabitEthernet version of the v162 set (verified
identical to the v164/v170 generator's 63-class set by direct set
comparison this run), finalize base-file set extended with the
v162–v171 additions, v172 ids/groups/origins, probe references
v154 → v164 with the AppGigabitEthernet probe numbers,
probe/deferral references updated to the ipv6 scope (ospfv3, isis
and ip complete in v166–v171; ipv6 is the last deferred subtree),
RS deferral corrected to v173, tranche 159 → 169, coverage dir
v162cov → v172cov; the adapted generator is diffed against
gen_corpus_v162.py (normalizing the renamed tokens) before any
generation, as in the v170 precedent.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP PM-only; ip/ipv6 top-level trees NO-GO
  (v92). The 63 AppGigabitEthernet NO-GO classes and the 1 PRE_EXCLUDED
  class of the v164 probe remain excluded. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train.

## 5. After v172

RS profiles over the 11 classes' range leaves (v173), then the
remaining interface list types (same method), cross-family
compositions tranche 2+, or the held B1 library extension. With
v172 (+ v173 RS) the protocol-under-AppGigabitEthernet subtrees
deferred in v164 are all built (ospfv3 v166/v167, isis v168/v169,
ip v170/v171, ipv6 v172) and the AppGigabitEthernet interface-type
map is at full depth. No new training is launched by this tranche;
v172 records land in later snapshots.
