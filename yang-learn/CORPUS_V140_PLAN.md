# Corpus v140 plan — DEPTH tranche 137 (IV + SR/TE, /native/interface/TwoHundredGigE/ip only)

Status: written 2026-12-07 BEFORE any v140 generation, by the hourly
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
TwoHundredGigE (42 classes) and v139 its RS profiles. This tranche
takes the THIRD of the protocol subtrees v134 deferred: **ip under
TwoHundredGigE only**, mirroring v130's ip-under-
FiftyGigabitEthernet tranche with the list type changed, exactly
as v138 mirrored v128 and v136 mirrored v126. RS over these
classes is deferred to v141 (the v138→v139 / v136→v137 pattern).

Baseline (counted on disk 2026-12-07, manifest accounting): train
140,611 / dev 7,345 / holdouts 21,499; coverage strict 75,134 raw /
39,775 normalized (97.5% of the 77,026 goal).

## 1. Probe basis (reused from CORPUS_V134_PLAN.md §1, 2026-12-07, plus a v140 derivation confirmation)

The TwoHundredGigE slice of the /native/interface tree held 364
transp-distinct candidates. Probe (v124 chain builder with the
unqualified-`interface` encoding): **303 GO / 61 NO-GO /
1 PRE_EXCLUDED**. GO by subtree included **ip 35**; the 192
protocol-subtree GO classes (ospfv3 103, isis 42, ip 35, ipv6 12)
were DEFERRED, not NO-GO (the GO set is identical to
FiftyGigabitEthernet's after list-type normalization, except the
three cts classes, which do not exist under TwoHundredGigE —
neither cts class is in ip).

**Scope of this tranche: the 35 ip-under-TwoHundredGigE GO
classes.** No fresh yangson probe is run: the v134 probe results
are reused as the arbitration basis, exactly as v130 reused the
v124 GO supply for ip-under-FiftyGig and v138 reused it for
isis-under-TwoHundredGigE. The class derivation in
gen_corpus_v140.py (same filter as the probe: range/enumeration,
no must/when, no union, leaf's defining module in the scoped
library, transp-distinct, minus NO_GO, subtree == ip) is run
pre-generation as a confirmation count and must derive
**exactly 35 classes (35 range / 0 enumeration), 0 PRE_EXCLUDED**
— matching the probe and the v110 / v120 / v130 TenGigabitEthernet
/ FortyGigabitEthernet / FiftyGigabitEthernet sets; generation
does not proceed if the count differs. SR/TE eligibility by the
established rule (not key-target, no choice/case ancestor, not a
single-member enumeration): **27 classes** (ineligible: the 6
choice-ancestor igmp helper-address/mroute-proxy interface-name
classes, the router-ospf message-digest-key id key-target class,
and the router-ospf ttl-security hops choice-ancestor class). The
generator asserts 35 / 27. The ip NO-GO classes of the probe (the
ip entries in the 61-class NO_GO set — dhcp client-id int-config
classes, flow monitor-new direction/subtraffic, igmp filter and
igmp max-groups count) stay excluded; the full 61-class NO_GO
set is kept in the generator for provenance (it equals the v134
TwoHundredGigE NO_GO set, taken from the v134/v136/v138
generators). The ospfv3 and isis subtrees are complete
(v136–v139); the ipv6 protocol-subtree GO classes (12) stay
deferred. Scoped library UNMODIFIED (B1 stands).

## 2. Reservations (holdout first)

Interface list key is the interface name. Train contexts:
TwoHundredGigE1/0/1, 1/0/2, 1/0/3 (VARIANT_CTXS rotation, the
v134 pattern; pid/ip dummy fields carried for non-name list keys).
Holdout context: TwoHundredGigE1/0/24 ONLY — never in any train
record (asserted in-generator by the 1/0/24 marker check), with
holdout IP 10.140.0.1 (new for v140) and the disjoint holdout
value pools of the _values_for derivation. Holdout is generated
BEFORE the train parts; zero prompt overlap with any prior file
is gated in-generator and independently verified. Reserved
holdout pools (20,220 reserved-list interface facts, 2,300
reserved-hash non-interface facts) stay holdout-only and are NOT
used here — reservations are fresh names/values only. Note: the
interface NAME values coincide with the GigabitEthernet /
TenGigabitEthernet / FortyGigabitEthernet / FiftyGigabitEthernet
tranches' names, but every prompt carries the TwoHundredGigE list
key and full TwoHundredGigE path, so no prompt can collide with a
v93–v139 record (gated by the dedupe check against every earlier
file, as always).

## 3. Generation (the v134 method, unchanged)

- IV over all 35 classes (train: per class the _iv_cases_train
  rotation over 2 contexts; holdout: holdout pools, 1 bad + 1 valid).
- SR/TE over the 27 eligible classes only: op rotation
  set/add/unset by class index, 4 variants per class; holdout 1
  scenario per class. SR/TE states use the corrected
  unqualified-interface encoding throughout (build_state _qkey).
- Verdicts ONLY from yangson against the scoped library; intended
  labels yangson disagrees with are DROPPED, never relabeled.
  SR/TE additionally apply-checked (v4 transparent applier).
- Splits: per-part dev quota 26 (the v134 pattern). Prompt dedupe
  against every earlier split/part/holdout, gated in-generator;
  every batch independently verified by fresh checker code
  (verify_v140_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v140.py` (adapted from gen_corpus_v130.py;
disclosed adaptations: FiftyGigabitEthernet → TwoHundredGigE
in all paths, v130 → v140, tranche 127 → 137, holdout IP
10.130.0.1 → 10.140.0.1, probe references v124 → v134 with the
TwoHundredGigE probe numbers (364 candidates, 303 GO / 61 NO-GO /
1 PRE_EXCLUDED), frozen range v1–v129 → v1–v139, RS deferral
v131 → v141, finalize base-file set extended with the v130–v139
additions, part names iv_50ip/srte_50ip → iv_200ip/srte_200ip,
class/record id prefixes vc_130/scen130 → vc_140/scen140,
assertions 35 classes / 27 SR-TE-eligible (derivation confirmed
pre-generation 2026-12-07: exactly 35 classes, 35 range /
0 enumeration, 0 PRE_EXCLUDED — identical to the v130
FiftyGigabitEthernet set); the NO_GO set is replaced with the
v134/v138 generator's 61-class TwoHundredGigE set (the renamed
v130 62-class set minus the cts/role-based/sgt-cache entry, which
is not a TwoHundredGigE candidate at all — the whole cts subtree
is absent under TwoHundredGigE); the adapted generator is diffed
against gen_corpus_v130.py (normalizing the renamed tokens)
before any generation: the only differences are the intended
version/list-type/count changes above).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP PM-only; ip/ipv6 top-level trees NO-GO
  (v92). The 61 TwoHundredGigE NO-GO classes and the 1 PRE_EXCLUDED
  class of the v134 probe remain excluded. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for train.

## 5. After v140

RS profiles over the 35 classes' range leaves (v141), then the
last deferred protocol-under-TwoHundredGigE subtree (ipv6 under
TwoHundredGigE, 12 GO classes), the other interface list types
(same method), cross-family compositions tranche 2+, or the held
B1 library extension. Training stays held until Avinash says run
it in chat.
