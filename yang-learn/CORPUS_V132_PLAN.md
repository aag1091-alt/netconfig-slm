# Corpus v132 plan — DEPTH tranche 129 (IV + SR/TE, /native/interface/FiftyGigabitEthernet/ipv6 only)

Status: written 2026-12-07 BEFORE any v132 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v124 took the 113
interface-native FiftyGigabitEthernet GO classes (IV/SR/TE) and v125
their RS profiles; v126 took ospfv3-under-FiftyGig (103 classes) and
v127 its RS profiles; v128 took isis-under-FiftyGig (42 classes) and
v129 its RS profiles; v130 took ip-under-FiftyGig (35 classes) and
v131 its RS profiles. This tranche takes the FOURTH and LAST of the
protocol subtrees v124 deferred: **ipv6 under FiftyGigabitEthernet
only**, mirroring v122's ipv6-under-FortyGigabitEthernet tranche with
the list type changed. RS over these classes is deferred to v133
(the v130→v131 pattern).

Baseline (counted on disk 2026-12-07, manifest accounting): train
135,942 / dev 7,029 / holdouts 20,139; coverage strict 75,134 raw /
39,775 normalized (97.5% of the 77,026 goal).

## 1. Probe basis (reused from CORPUS_V124_PLAN.md §1, 2026-12-07, plus a v132 derivation confirmation)

The FiftyGigabitEthernet slice of the /native/interface tree held 367
transp-distinct candidates. Probe (v114 chain builder with the
unqualified-`interface` encoding): **305 GO / 62 NO-GO /
1 PRE_EXCLUDED**. GO by subtree included **ipv6 12**; the 192
protocol-subtree GO classes (ospfv3 103, isis 42, ip 35, ipv6 12)
were DEFERRED, not NO-GO. The FiftyGig ipv6 GO set differs from the
FortyGig set (11) by exactly one class, documented in the v124 plan
§1: `ipv6/ospf/process/instance` arbitrates GO under
FiftyGigabitEthernet, where the corresponding FortyGigabitEthernet
class (`ipv6/ospf/process/id`) was NO-GO.

**Scope of this tranche: the 12 ipv6-under-FiftyGigabitEthernet GO
classes.** No fresh yangson probe is run: the v124 probe results
are reused as the arbitration basis, exactly as v130 reused them
for ip-under-FiftyGig and v122 reused the v114 GO supply for
ipv6-under-FortyGig. The class derivation in gen_corpus_v132.py
(same filter as the probe: range/enumeration, no must/when, no
union, leaf's defining module in the scoped library, transp-distinct,
minus NO_GO, subtree == ipv6) was run pre-generation as a
confirmation count on 2026-12-07 and derived **exactly 12 classes
(10 range / 2 enumeration), 0 PRE_EXCLUDED** — matching the probe.
The 12 classes:

Range (10):
- `/native/interface/FiftyGigabitEthernet/ipv6/nd/ra/interval/interval_sec` — uint16 4..65535
- `/native/interface/FiftyGigabitEthernet/ipv6/nd/ra/specific-route/lifetime` — uint32 0..4294967295
- `/native/interface/FiftyGigabitEthernet/ipv6/ospf/cost` — uint16 1..65535
- `/native/interface/FiftyGigabitEthernet/ipv6/ospf/dead-interval` — uint16 1..65535
- `/native/interface/FiftyGigabitEthernet/ipv6/ospf/hello-interval` — uint32 1..65535
- `/native/interface/FiftyGigabitEthernet/ipv6/ospf/packet-size` — uint32 576..10000
- `/native/interface/FiftyGigabitEthernet/ipv6/ospf/priority` — uint8 0..255
- `/native/interface/FiftyGigabitEthernet/ipv6/ospf/process/instance` — uint8 0..31
- `/native/interface/FiftyGigabitEthernet/ipv6/ospf/retransmit-interval` — uint32 1..65535
- `/native/interface/FiftyGigabitEthernet/ipv6/ospf/transmit-delay` — uint32 1..65535

Enumeration (2):
- `/native/interface/FiftyGigabitEthernet/ipv6/nd/ra/specific-route/preference` — {High, Medium, Low}
- `/native/interface/FiftyGigabitEthernet/ipv6/ospf/database-filter/all` — {out} (IV-only: choice ancestor + single-member enumeration)

SR/TE eligibility by the established rule (not key-target, no
choice/case ancestor, not a single-member enumeration):
**11 classes** (ineligible: only ospf/database-filter/all, IV
depth only). The generator asserts 12 / 11. The ipv6 NO-GO classes
of the probe (the ipv6 entries in the 62-class NO_GO set — dhcp
relay source-interface classes, flow monitor-new
direction/subtraffic, nd ns-interval / reachable-time /
router-preference, ospf ipsec spi classes) stay excluded; the full
62-class NO_GO set is kept in the generator for provenance (it
equals the v124 FiftyGigabitEthernet NO_GO set, carried from
v130). Scoped library UNMODIFIED (B1 stands).

## 2. Reservations (holdout first)

Interface list key is the interface name. Train contexts:
FiftyGigabitEthernet names 1/0/1, 1/0/2, 1/0/3 (VARIANT_CTXS
rotation, the v124 pattern; pid/ip dummy fields carried for
non-name list keys). Holdout context: name 1/0/24 ONLY — never in
any train record (asserted in-generator by the 1/0/24 marker
check), with holdout IP 10.132.0.1 (new for v132) and the disjoint
holdout value pools of the _values_for derivation. Holdout is
generated BEFORE the train parts; zero prompt overlap with any
prior file is gated in-generator and independently verified.
Reserved holdout pools (20,220 reserved-list interface facts,
2,300 reserved-hash non-interface facts) stay holdout-only and are
NOT used here — reservations are fresh names/values only. Note:
the interface NAME values coincide with the GigabitEthernet /
TenGigabitEthernet / FortyGigabitEthernet tranches' names, but
every prompt carries the FiftyGigabitEthernet list key and full
FiftyGig path, so no prompt can collide with a v93–v131 record
(gated by the dedupe check against every earlier file, as always).

## 3. Generation (the v124 method, unchanged)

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
- Splits: per-part dev quota 26 (the v124 pattern). Prompt dedupe
  against every earlier split/part/holdout, gated in-generator;
  every batch independently verified by fresh checker code
  (verify_v132_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v132.py` (adapted from gen_corpus_v130.py;
disclosed adaptations: SCOPE_SUBTREE ip → ipv6, v130 → v132,
tranche 127 → 129, holdout IP 10.130.0.1 → 10.132.0.1, frozen range
v1–v129 → v1–v131, RS deferral v131 → v133, finalize base-file set
extended with the v130–v131 additions, part names
iv_50ip/srte_50ip → iv_50ipv6/srte_50ipv6, class/record id prefixes
vc_130/scen130 → vc_132/scen132 (and the _iv_rec/_srte_pair
function suffixes), assertions 35 classes / 27 SR-TE-eligible →
12 classes / 11 SR-TE-eligible (derivation confirmed pre-generation
2026-12-07: exactly 12 classes, 10 range / 2 enumeration,
0 PRE_EXCLUDED — the v124 probe's ipv6 set, which is the v122
FortyGigabitEthernet set plus the GO ospf/process/instance class);
the NO_GO set is carried unchanged from gen_corpus_v130.py (the
v124 probe's 62-class FiftyGigabitEthernet set); rule logic, value
derivations and split quotas carried unchanged. The adapted
generator is diffed against gen_corpus_v130.py (normalizing the
renamed tokens) before any generation: the only differences are
the intended version/scope/count changes above).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP PM-only; ip/ipv6 top-level trees NO-GO
  (v92). The 62 FiftyGig NO-GO classes and the 1 PRE_EXCLUDED class
  of the v124 probe remain excluded. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train.

## 5. After v132

RS profiles over the 12 classes' range leaves (v133), then the
other interface list types (same method), cross-family
compositions tranche 2+, or the held B1 library extension. With
v132 (+ v133 RS) the protocol-under-FiftyGigabitEthernet subtrees
deferred in v124 are all built (ospfv3 v126/v127, isis v128/v129,
ip v130/v131, ipv6 v132). Training stays held until Avinash says
run it in chat.
