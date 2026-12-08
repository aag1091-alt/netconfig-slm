# Corpus v142 plan — DEPTH tranche 139 (IV + SR/TE, /native/interface/TwoHundredGigE/ipv6 only)

Status: written 2026-12-07 BEFORE any v142 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v134 took the 111
interface-native TwoHundredGigE GO classes (IV/SR/TE) and v135
their RS profiles; v136 took ospfv3-under-TwoHundredGigE (103
classes) and v137 its RS profiles; v138 took isis-under-
TwoHundredGigE (42 classes) and v139 its RS profiles; v140 took
ip-under-TwoHundredGigE (35 classes) and v141 its RS profiles.
This tranche takes the FOURTH and LAST of the protocol subtrees
v134 deferred: **ipv6 under TwoHundredGigE only**, mirroring
v132's ipv6-under-FiftyGigabitEthernet tranche with the list type
changed, exactly as v140 mirrored v130 and v138 mirrored v128.
RS over these classes is deferred to v143 (the v140→v141 pattern).

Baseline (counted on disk 2026-12-07, manifest accounting): train
141,422 / dev 7,423 / holdouts 21,743; coverage strict 75,134 raw /
39,775 normalized (97.5% of the 77,026 goal).

## 1. Probe basis (reused from CORPUS_V134_PLAN.md §1, 2026-12-07, plus a v142 derivation confirmation)

The TwoHundredGigE slice of the /native/interface tree held 364
transp-distinct candidates. Probe (v134 chain builder with the
unqualified-`interface` encoding): **303 GO / 61 NO-GO /
1 PRE_EXCLUDED**. GO by subtree included **ipv6 12**; the 192
protocol-subtree GO classes (ospfv3 103, isis 42, ip 35, ipv6 12)
were DEFERRED, not NO-GO (the GO set is identical to
FiftyGigabitEthernet's after list-type normalization, except the
three cts classes, which do not exist under TwoHundredGigE —
neither cts class is in ipv6).

**Scope of this tranche: the 12 ipv6-under-TwoHundredGigE GO
classes.** No fresh yangson probe is run: the v134 probe results
are reused as the arbitration basis, exactly as v132 reused the
v124 GO supply for ipv6-under-FiftyGig and v140 reused it for
ip-under-TwoHundredGigE. The class derivation in
gen_corpus_v142.py (same filter as the probe: range/enumeration,
no must/when, no union, leaf's defining module in the scoped
library, transp-distinct, minus NO_GO, subtree == ipv6) was run
pre-generation as a confirmation count on 2026-12-07 and derived
**exactly 12 classes (10 range / 2 enumeration), 0 PRE_EXCLUDED**
— matching the probe and the v132 FiftyGigabitEthernet set after
list-type normalization. The 12 classes:

Range (10):
- `/native/interface/TwoHundredGigE/ipv6/nd/ra/interval/interval_sec` — uint16 4..65535
- `/native/interface/TwoHundredGigE/ipv6/nd/ra/specific-route/lifetime` — uint32 0..4294967295
- `/native/interface/TwoHundredGigE/ipv6/ospf/cost` — uint16 1..65535
- `/native/interface/TwoHundredGigE/ipv6/ospf/dead-interval` — uint16 1..65535
- `/native/interface/TwoHundredGigE/ipv6/ospf/hello-interval` — uint32 1..65535
- `/native/interface/TwoHundredGigE/ipv6/ospf/packet-size` — uint32 576..10000
- `/native/interface/TwoHundredGigE/ipv6/ospf/priority` — uint8 0..255
- `/native/interface/TwoHundredGigE/ipv6/ospf/process/instance` — uint8 0..31
- `/native/interface/TwoHundredGigE/ipv6/ospf/retransmit-interval` — uint32 1..65535
- `/native/interface/TwoHundredGigE/ipv6/ospf/transmit-delay` — uint32 1..65535

Enumeration (2):
- `/native/interface/TwoHundredGigE/ipv6/nd/ra/specific-route/preference` — {High, Medium, Low}
- `/native/interface/TwoHundredGigE/ipv6/ospf/database-filter/all` — {out} (IV-only: choice ancestor + single-member enumeration)

SR/TE eligibility by the established rule (not key-target, no
choice/case ancestor, not a single-member enumeration):
**11 classes** (ineligible: only ospf/database-filter/all, IV
depth only). The generator asserts 12 / 11. The ipv6 NO-GO classes
of the probe (the ipv6 entries in the 61-class NO_GO set — dhcp
relay source-interface classes, flow monitor-new
direction/subtraffic, nd ns-interval / reachable-time /
router-preference, ospf ipsec spi classes) stay excluded; the full
61-class NO_GO set is kept in the generator for provenance (it
equals the v134 TwoHundredGigE NO_GO set, carried from v140).
Scoped library UNMODIFIED (B1 stands).

## 2. Reservations (holdout first)

Interface list key is the interface name. Train contexts:
TwoHundredGigE names 1/0/1, 1/0/2, 1/0/3 (VARIANT_CTXS
rotation, the v134 pattern; pid/ip dummy fields carried for
non-name list keys). Holdout context: name 1/0/24 ONLY — never in
any train record (asserted in-generator by the 1/0/24 marker
check), with holdout IP 10.142.0.1 (new for v142) and the disjoint
holdout value pools of the _values_for derivation. Holdout is
generated BEFORE the train parts; zero prompt overlap with any
prior file is gated in-generator and independently verified.
Reserved holdout pools (20,220 reserved-list interface facts,
2,300 reserved-hash non-interface facts) stay holdout-only and are
NOT used here — reservations are fresh names/values only. Note:
the interface NAME values coincide with the GigabitEthernet /
TenGigabitEthernet / FortyGigabitEthernet / FiftyGigabitEthernet
tranches' names, but every prompt carries the TwoHundredGigE list
key and full TwoHundredGigE path, so no prompt can collide with a
v93–v141 record (gated by the dedupe check against every earlier
file, as always).

## 3. Generation (the v134 method, unchanged)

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
- Splits: per-part dev quota 26 (the v134 pattern). Prompt dedupe
  against every earlier split/part/holdout, gated in-generator;
  every batch independently verified by fresh checker code
  (verify_v142_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v142.py` (adapted from gen_corpus_v140.py;
disclosed adaptations: SCOPE_SUBTREE ip → ipv6, v140 → v142,
tranche 137 → 139, holdout IP 10.140.0.1 → 10.142.0.1, frozen range
v1–v139 → v1–v141, RS deferral v141 → v143, finalize base-file set
extended with the v140–v141 additions, part names
iv_200ip/srte_200ip → iv_200ipv6/srte_200ipv6, class/record id prefixes
vc_140/scen140 → vc_142/scen142 (and the _iv_rec/_srte_pair
function suffixes), assertions 35 classes / 27 SR-TE-eligible →
12 classes / 11 SR-TE-eligible (derivation confirmed pre-generation
2026-12-07: exactly 12 classes, 10 range / 2 enumeration,
0 PRE_EXCLUDED — the v134 probe's ipv6 set, which is the v132
FiftyGigabitEthernet set after list-type normalization);
the NO_GO set is carried unchanged from gen_corpus_v140.py (the
v134 probe's 61-class TwoHundredGigE set); rule logic, value
derivations and split quotas carried unchanged. The adapted
generator is diffed against gen_corpus_v140.py (normalizing the
renamed tokens) before any generation: the only differences are
the intended version/scope/count changes above).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP PM-only; ip/ipv6 top-level trees NO-GO
  (v92). The 61 TwoHundredGigE NO-GO classes and the 1 PRE_EXCLUDED
  class of the v134 probe remain excluded. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train.

## 5. After v142

RS profiles over the 12 classes' range leaves (v143), then the
other interface list types (same method), cross-family
compositions tranche 2+, or the held B1 library extension. With
v142 (+ v143 RS) the protocol-under-TwoHundredGigE subtrees
deferred in v134 are all built (ospfv3 v136/v137, isis v138/v139,
ip v140/v141, ipv6 v142) and the TwoHundredGigE interface-type map
is at full depth. Training stays held until Avinash says run it
in chat.
