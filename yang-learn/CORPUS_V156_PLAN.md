# Corpus v156 plan — DEPTH tranche 153 (IV + SR/TE, /native/interface/FastEthernet/ospfv3 only)

Status: written 2026-12-08 BEFORE any v156 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v154 took the 113
interface-native FastEthernet GO classes (IV/SR/TE) and v155 their
RS profiles. This tranche takes the FIRST of the protocol
subtrees v154 deferred: **ospfv3 under FastEthernet only**.
RS over these classes is deferred to v157 (the v154→v155 pattern).
This tranche launches NO training, spends $0, and publishes
nothing to Hugging Face — its records land in later snapshots.

Baseline (counted on disk 2026-12-08, manifest accounting): train
149,158 / dev 7,980 / holdouts 24,013; coverage strict 75,136 raw /
39,775 normalized (97.5% of the 77,026 goal).

## 1. Probe basis (reused from CORPUS_V154_PLAN.md §1, 2026-12-08)

The FastEthernet slice of the /native/interface tree held
367 transp-distinct candidates. Probe (v154 chain builder with the
unqualified-`interface` encoding): **304 GO / 63 NO-GO /
1 PRE_EXCLUDED**. GO by subtree included **ospfv3 103**; the 191
protocol-subtree GO classes (ospfv3 103, isis 42, ip 35, ipv6 11)
were DEFERRED, not NO-GO. After list-type normalization the
FastEthernet GO and NO-GO sets are otherwise identical to the
v144 FourHundredGigE sets, apart from the cts classes present
under FastEthernet and the ipv6/ospf/process/id NO-GO difference
(both outside this tranche's scope; v154 plan §1).

**Scope of this tranche: the 103 ospfv3-under-FastEthernet
GO classes.** No fresh yangson probe is run: the v154 probe results
are reused as the arbitration basis, exactly as v146 reused the
v144 GO supply for ospfv3-under-FourHundredGigE. The class
derivation in gen_corpus_v156.py (same filter as the probe:
range/enumeration, no must/when, no union, leaf's defining module
in the scoped library, transp-distinct, minus NO_GO, subtree ==
ospfv3) was run pre-generation as a confirmation count on
2026-12-08 (in-memory derivation from the v154 generator's
helpers, no generator file written before this plan) and derived
**exactly 103 classes (99 range / 4 enumeration), 0 PRE_EXCLUDED**
— matching the probe and the v146 FourHundredGigE set. SR/TE
eligibility by the established rule (not key-target, no
choice/case ancestor, not a single-member enumeration):
**67 classes** (all range; all 4 enumeration classes ineligible).
The generator asserts 103 / 67.
The four ospfv3 NO-GO classes of the probe
(ospfv3/authentication-int-config/authentication-type/ipsec/spi,
ospfv3/encryption-config/ipsec/spi,
ospfv3/process-id/ipv4/area/instance,
ospfv3/process-id/ipv6/area/instance) stay excluded; the full
63-class NO_GO set (taken from the v154 generator, §3) is kept in
the generator for provenance. The isis / ip / ipv6
protocol-subtree GO classes (88) stay deferred. Scoped library
UNMODIFIED (B1 stands).

## 2. Reservations (holdout first)

Interface list key is the interface name. Train contexts:
FastEthernet names 1/0/1, 1/0/2, 1/0/3 (VARIANT_CTXS rotation,
the v154 pattern; pid/ip dummy fields carried for non-name list
keys). Holdout context: name 1/0/24 ONLY — never in any train
record (asserted in-generator by the 1/0/24 marker check), with
holdout IP 10.156.0.1 (new for v156; the v154 10.154.0.1 pool is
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
v93–v155 record (gated by the dedupe check against every earlier
file, as always).

## 3. Generation (the v154 method, unchanged)

- IV over all 103 classes (train: per class the _iv_cases_train
  rotation over 2 contexts; holdout: holdout pools, 1 bad + 1
  valid).
- SR/TE over the 67 eligible classes only: op rotation
  set/add/unset by class index, 4 variants per class; holdout 1
  scenario per class. SR/TE states use the corrected
  unqualified-interface encoding throughout (build_state _qkey).
- Verdicts ONLY from yangson against the scoped library; intended
  labels yangson disagrees with are DROPPED, never relabeled.
  SR/TE additionally apply-checked (v4 transparent applier).
- Splits: per-part dev quota 26 (the v154 pattern). Prompt dedupe
  against every earlier split/part/holdout, gated in-generator;
  every batch independently verified by fresh checker code
  (verify_v156_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v156.py` (adapted from gen_corpus_v146.py;
disclosed adaptations: FourHundredGigE → FastEthernet
in all paths, scope ospfv3 subtree unchanged, assertions 103
classes / 67 SR/TE-eligible (derivation confirmed pre-generation
2026-12-08: exactly 103 classes, 99 range / 4 enumeration,
0 PRE_EXCLUDED — identical to the v146 FourHundredGigE set),
holdout IP 10.146.0.1 → 10.156.0.1, part names
iv_400ospf/srte_400ospf → iv_feospf/srte_feospf, NO_GO set replaced
with the v154 generator's 63-class FastEthernet set (the v144
61, list-type renamed, plus cts/role-based/sgt-cache and
ipv6/ospf/process/id; its NO_GO comment block updated to the
v154 wording), finalize base-file set extended with the
v146–v155 additions, v156 ids/groups/origins,
probe references v144 → v154 with the FastEthernet probe numbers
(367 candidates, 304 GO / 63 NO-GO / 1 PRE_EXCLUDED), RS deferral
corrected to v157; the adapted generator is diffed against
gen_corpus_v146.py (normalizing the renamed tokens) before any
generation, as in the v146/v154 precedents.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP PM-only; ip/ipv6 top-level trees NO-GO
  (v92). The 63 FastEthernet NO-GO classes and the 1 PRE_EXCLUDED
  class of the v154 probe remain excluded. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train.

## 5. After v156

RS profiles over the 103 classes' range leaves (v157), then the
remaining deferred protocol-under-FastEthernet subtrees (isis,
then ip/ipv6 under FastEthernet), the remaining interface list
types (same method), cross-family compositions tranche 2+, or the
held B1 library extension. No new training is launched by this
tranche; v156 records land in later snapshots.
