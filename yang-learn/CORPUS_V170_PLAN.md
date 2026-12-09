# Corpus v170 plan — DEPTH tranche 167 (IV + SR/TE, /native/interface/AppGigabitEthernet/ip only)

Status: written 2026-12-08 BEFORE any v170 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v164 took the 113
interface-native AppGigabitEthernet GO classes (IV/SR/TE) and v165
their RS profiles; v166 took ospfv3-under-AppGigabitEthernet (103
classes) and v167 its RS profiles; v168 took
isis-under-AppGigabitEthernet (42 classes) and v169 its RS
profiles. This tranche takes the THIRD of the protocol subtrees
v164 deferred: **ip under AppGigabitEthernet only**, mirroring
v160's ip-under-FastEthernet tranche with the list type changed,
exactly as v168 mirrored v158. RS over these classes is deferred
to v171 (the v168→v169 pattern). This tranche launches NO
training, spends $0, and publishes nothing to Hugging Face — its
records land in later snapshots.

Baseline (counted on disk 2026-12-08, manifest accounting): train
157,104 / dev 8,525 / holdouts 26,323; coverage strict 75,147 raw /
39,775 normalized (97.5% of the 77,026 goal).

## 1. Probe basis (reused from CORPUS_V164_PLAN.md §1, 2026-12-08)

The AppGigabitEthernet slice of the /native/interface tree held
367 transp-distinct candidates. Probe (v164 chain builder with the
unqualified-`interface` encoding): **304 GO / 63 NO-GO /
1 PRE_EXCLUDED**. GO by subtree included **ip 35**; the 191
protocol-subtree GO classes (ospfv3 103, isis 42, ip 35, ipv6 11)
were DEFERRED, not NO-GO. After list-type normalization the
AppGigabitEthernet GO and NO-GO sets are identical to the
v154 FastEthernet sets (verified by direct set comparison in the
v164 plan §1: GO diff ∅, NO-GO diff ∅), including the cts classes
present under both and the ipv6/ospf/process/id NO-GO (both
outside this tranche's scope; v164 plan §1).

**Scope of this tranche: the 35 ip-under-AppGigabitEthernet
GO classes.** No fresh yangson probe is run: the v164 probe results
are reused as the arbitration basis, exactly as v168 reused the
v164 GO supply for isis-under-AppGigabitEthernet and v160 reused
the v154 GO supply for ip-under-FastEthernet. The class
derivation in gen_corpus_v170.py (same filter as the probe:
range/enumeration, no must/when, no union, leaf's defining module
in the scoped library, transp-distinct, minus NO_GO, subtree == ip)
was run pre-generation as a confirmation count on
2026-12-08 (in-memory derivation from the transformed v160
generator, no generator file written before this plan) and derived
**exactly 35 classes (35 range / 0 enumeration), 0 PRE_EXCLUDED**
— matching the probe and the v110 / v120 / v130 / v140 / v150 /
v160 GigabitEthernet-family ip sets. SR/TE eligibility by the
established rule (not key-target, no choice/case ancestor, not a
single-member enumeration): **27 classes** (ineligible: the 6
choice-ancestor igmp helper-address/mroute-proxy interface-name
classes, the router-ospf message-digest-key id key-target class,
and the router-ospf ttl-security hops choice-ancestor class).
The generator asserts 35 / 27.
The ip NO-GO classes of the probe (the ip entries in the
63-class NO_GO set — dhcp client-id int-config classes, flow
monitor-new direction/subtraffic, igmp filter and igmp
max-groups count) stay excluded; the full 63-class NO_GO
set (taken from the v164/v168 generator, verified identical to
the transformed v160 set by direct set comparison this run) is
kept in the generator for provenance. The ospfv3 and isis
subtrees are complete (v166–v169); the ipv6 protocol-subtree
GO classes (11) stay deferred. Scoped library UNMODIFIED (B1
stands).

## 2. Reservations (holdout first)

Interface list key is the interface name. Train contexts:
AppGigabitEthernet names 1/0/1, 1/0/2, 1/0/3 (VARIANT_CTXS rotation,
the v164 pattern; pid/ip dummy fields carried for non-name list
keys). Holdout context: name 1/0/24 ONLY — never in any train
record (asserted in-generator by the 1/0/24 marker check), with
holdout IP 10.170.0.1 (new for v170; the v168 10.168.0.1 pool is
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
with a v93–v169 record (gated by the dedupe check against every
earlier file, as always).

## 3. Generation (the v164 method, unchanged)

- IV over all 35 classes (train: per class the _iv_cases_train
  rotation over 2 contexts; holdout: holdout pools, 1 bad + 1
  valid).
- SR/TE over the 27 eligible classes only: op rotation
  set/add/unset by class index, 4 variants per class; holdout 1
  scenario per class. SR/TE states use the corrected
  unqualified-interface encoding throughout (build_state _qkey).
- Verdicts ONLY from yangson against the scoped library; intended
  labels yangson disagrees with are DROPPED, never relabeled.
  SR/TE additionally apply-checked (v4 transparent applier).
- Splits: per-part dev quota 26 (the v164 pattern). Prompt dedupe
  against every earlier split/part/holdout, gated in-generator;
  every batch independently verified by fresh checker code
  (verify_v170_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v170.py` (adapted from gen_corpus_v160.py;
disclosed adaptations: FastEthernet → AppGigabitEthernet in all
paths, scope subtree ip unchanged, assertions 35 classes /
27 SR/TE-eligible (derivation confirmed pre-generation
2026-12-08: exactly 35 classes, 35 range / 0 enumeration,
0 PRE_EXCLUDED — identical to the v160 FastEthernet set),
holdout IP 10.160.0.1 → 10.170.0.1, part names
iv_feip/srte_feip → iv_ageip/srte_ageip, NO_GO set replaced
with the AppGigabitEthernet version (the global list-type rename
achieves this; verified identical to the v164/v168 generator's
63-class set by direct set comparison this run, and its NO_GO
comment block updated to the v164 wording), finalize base-file
set extended with the v160–v169 additions, v170 ids/groups/origins,
probe references v154 → v164 with the AppGigabitEthernet probe
numbers (367 candidates, 304 GO / 63 NO-GO / 1 PRE_EXCLUDED),
probe/deferral references updated to the ip scope (ospfv3 and
isis complete in v166–v169; ipv6 (11) stays deferred), RS deferral
corrected to v171, tranche 157 → 167, coverage dir
v160cov → v170cov; the adapted generator is diffed against
gen_corpus_v160.py (normalizing the renamed tokens) before any
generation, as in the v168 precedent.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP PM-only; ip/ipv6 top-level trees NO-GO
  (v92). The 63 AppGigabitEthernet NO-GO classes and the
  1 PRE_EXCLUDED class of the v164 probe remain excluded. Library
  unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train.

## 5. After v170

RS profiles over the 35 classes' range leaves (v171), then the
remaining deferred protocol-under-AppGigabitEthernet subtree
(ipv6), the remaining interface list types (same method),
cross-family compositions tranche 2+, or the held B1 library
extension. No new training is launched by this tranche; v170
records land in later snapshots.
