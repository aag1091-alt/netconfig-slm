# Corpus v120 plan — DEPTH tranche 117 (IV + SR/TE, /native/interface/FortyGigabitEthernet/ip only)

Status: written 2026-12-06 BEFORE any v120 generation, by the hourly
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
v119 its RS profiles. This tranche takes the THIRD of the protocol
subtrees v114 deferred: **ip under FortyGigabitEthernet only**,
mirroring v110's ip-under-TenGigabitEthernet tranche with the list
type changed, exactly as v118 mirrored v108 and v116 mirrored v106.
RS over these classes is deferred to v121 (the v118→v119 /
v116→v117 pattern).

Baseline (counted on disk 2026-12-06, manifest accounting): train
129,637 / dev 6,554 / holdouts 18,287; coverage strict 75,125 raw /
39,775 normalized (97.5% of the 77,026 goal).

## 1. Probe basis (reused from CORPUS_V114_PLAN.md §1, 2026-12-06, plus a v120 derivation confirmation)

The FortyGigabitEthernet slice of the /native/interface tree held 366
transp-distinct candidates. First probe (v90 chain builder,
unchanged): 0 GO / 366 NO-GO — an artefact of the chain builder
qualifying the `interface` member; every known-valid
FortyGigabitEthernet instance encodes it UNQUALIFIED. Re-probe with
the unqualified-`interface` encoding: **303 GO / 63 NO-GO /
1 PRE_EXCLUDED**. GO by subtree included **ip 35**; the 191
protocol-subtree GO classes (ospfv3 103, isis 42, ip 35, ipv6 11)
were DEFERRED, not NO-GO (the GO set is identical to
TenGigabitEthernet's after list-type normalization, except the
cts/role-based/sgt-map/sgt class, which is not a
FortyGigabitEthernet candidate at all and is not in ip).

**Scope of this tranche: the 35 ip-under-FortyGigabitEthernet GO
classes.** No fresh yangson probe is run: the v114 re-probe results
are reused as the arbitration basis, exactly as v116/v118 reused
them for ospfv3/isis. The class derivation in gen_corpus_v120.py
(same filter as the probe: range/enumeration, no must/when, no
union, leaf's defining module in the scoped library, transp-distinct,
minus NO_GO, subtree == ip) was run pre-generation as a confirmation
count on 2026-12-06 and derived **exactly 35 classes (35 range /
0 enumeration), 0 PRE_EXCLUDED** — matching the probe and the v110
TenGigabitEthernet set. SR/TE eligibility by the established rule (not
key-target, no choice/case ancestor, not a single-member
enumeration): **27 classes** (ineligible: the 6 choice-ancestor igmp
helper-address/mroute-proxy interface-name classes, the router-ospf
message-digest-key id key-target class, and the router-ospf
ttl-security hops choice-ancestor class). The generator asserts
35 / 27. The ip NO-GO classes of the probe (the ip entries in the
63-class NO_GO set — dhcp client-id int-config classes, flow
monitor-new direction/subtraffic, igmp filter and igmp max-groups
count) stay excluded; the full 63-class NO_GO set is kept in the
generator for provenance (it equals the v118 FortyGigabitEthernet
NO_GO set exactly, verified 2026-12-06 — the v114 plan verified the
FortyGig set identical to TenGig's after list-type normalization,
63/63). The ipv6 protocol-subtree GO classes (11) stay deferred.
Scoped library UNMODIFIED (B1 stands).

## 2. Reservations (holdout first)

Interface list key is the interface name. Train contexts:
FortyGigabitEthernet1/0/1, 1/0/2, 1/0/3 (VARIANT_CTXS rotation, the
v114 pattern; pid/ip dummy fields carried for non-name list keys).
Holdout context: FortyGigabitEthernet1/0/24 ONLY — never in any train
record (asserted in-generator by the 1/0/24 marker check), with
holdout IP 10.120.0.1 (new for v120) and the disjoint holdout value
pools of the _values_for derivation. Holdout is generated BEFORE
the train parts; zero prompt overlap with any prior file is gated
in-generator and independently verified. Reserved holdout pools
(20,220 reserved-list interface facts, 2,300 reserved-hash
non-interface facts) stay holdout-only and are NOT used here —
reservations are fresh names/values only. Note: the interface NAME
values coincide with the GigabitEthernet / TenGigabitEthernet
tranches' names, but every prompt carries the FortyGigabitEthernet
list key and full FortyGig path, so no prompt can collide with a
v93–v119 record (gated by the dedupe check against every earlier
file, as always).

## 3. Generation (the v104 method, unchanged)

- IV over all 35 classes (train: per class the _iv_cases_train
  rotation over 2 contexts; holdout: holdout pools, 1 bad + 1 valid).
- SR/TE over the 27 eligible classes only: op rotation
  set/add/unset by class index, 4 variants per class; holdout 1
  scenario per class. SR/TE states use the corrected
  unqualified-interface encoding throughout (build_state _qkey).
- Verdicts ONLY from yangson against the scoped library; intended
  labels yangson disagrees with are DROPPED, never relabeled.
  SR/TE additionally apply-checked (v4 transparent applier).
- Splits: per-part dev quota 26 (the v104 pattern). Prompt dedupe
  against every earlier split/part/holdout, gated in-generator;
  every batch independently verified by fresh checker code
  (verify_v120_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v120.py` (adapted from gen_corpus_v110.py;
disclosed adaptations: TenGigabitEthernet → FortyGigabitEthernet
in all paths, v110 → v120, tranche 107 → 117, holdout IP
10.110.0.1 → 10.120.0.1, probe references v104 → v114 with the
FortyGig probe numbers (366 candidates, 303 GO / 63 NO-GO /
1 PRE_EXCLUDED), frozen range v1–v109 → v1–v119, RS deferral
v111 → v121, finalize base-file set extended with the v110–v119
additions, part names iv_tip/srte_tip → iv_fip/srte_fip,
class/record id prefixes vc_110/scen110 → vc_120/scen120,
assertions 35 classes / 27 SR-TE-eligible (derivation confirmed
pre-generation 2026-12-06: exactly 35 classes, 35 range /
0 enumeration, 0 PRE_EXCLUDED — identical to the v110
TenGigabitEthernet set); the NO_GO set after the list-type rename
equals the v118 FortyGigabitEthernet NO_GO set exactly, verified
2026-12-06).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP PM-only; ip/ipv6 top-level trees NO-GO
  (v92). The 63 FortyGig NO-GO classes and the 1 PRE_EXCLUDED class
  of the v114 probe remain excluded. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for train.

## 5. After v120

RS profiles over the 35 classes' range leaves (v121), then the
last deferred protocol-under-FortyGig subtree (ipv6 under-FortyGig,
11 GO classes), the other interface list types (same method),
cross-family compositions tranche 2+, or the held B1 library
extension. Training stays held until Avinash says run it in chat.
