# Corpus v150 plan — DEPTH tranche 147 (IV + SR/TE, /native/interface/FourHundredGigE/ip only)

Status: written 2026-12-08 BEFORE any v150 generation, by the hourly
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
FourHundredGigE (42 classes) and v149 its RS profiles. This tranche
takes the THIRD of the protocol subtrees v144 deferred: **ip under
FourHundredGigE only**, mirroring v140's ip-under-
TwoHundredGigE tranche with the list type changed, exactly
as v148 mirrored v138 and v146 mirrored v136. RS over these
classes is deferred to v151 (the v148→v149 pattern).
The full-corpus training run on the corrected v143 snapshot was
launched at Avinash's word on 2026-12-07 and proceeds separately;
this tranche launches NO training, spends $0, and publishes
nothing to Hugging Face — its records land in later snapshots.

Baseline (counted on disk 2026-12-08, manifest accounting): train
146,087 / dev 7,743 / holdouts 23,103; coverage strict 75,134 raw /
39,775 normalized (97.5% of the 77,026 goal).

## 1. Probe basis (reused from CORPUS_V144_PLAN.md §1, 2026-12-07, plus a v150 derivation confirmation)

The FourHundredGigE slice of the /native/interface tree held 364
transp-distinct candidates. Probe (v144 chain builder with the
unqualified-`interface` encoding): **303 GO / 61 NO-GO /
1 PRE_EXCLUDED**. GO by subtree included **ip 35**; the 192
protocol-subtree GO classes (ospfv3 103, isis 42, ip 35, ipv6 12)
were DEFERRED, not NO-GO. The v144 GO, NO-GO and PRE_EXCLUDED sets
are identical to the v134 TwoHundredGigE sets after list-type
normalization (verified by direct set comparison in the v144 plan).

**Scope of this tranche: the 35 ip-under-FourHundredGigE GO
classes.** No fresh yangson probe is run: the v144 probe results
are reused as the arbitration basis, exactly as v140 reused the
v134 GO supply for ip-under-TwoHundredGigE and v148 reused the
v144 GO supply for isis-under-FourHundredGigE. The class
derivation in gen_corpus_v150.py (same filter as the probe:
range/enumeration, no must/when, no union, leaf's defining module
in the scoped library, transp-distinct, minus NO_GO, subtree == ip)
was run pre-generation as a confirmation count on
2026-12-08 (in-memory derivation, no generator file written before
this plan) and derived **exactly 35 classes (35 range /
0 enumeration), 0 PRE_EXCLUDED** — matching the probe and the v110 /
v120 / v130 / v140 TenGigabitEthernet / FortyGigabitEthernet /
FiftyGigabitEthernet / TwoHundredGigE sets. SR/TE eligibility by the
established rule (not key-target, no choice/case ancestor, not a
single-member enumeration): **27 classes** (ineligible: the 6
choice-ancestor igmp helper-address/mroute-proxy interface-name
classes, the router-ospf message-digest-key id key-target class,
and the router-ospf ttl-security hops choice-ancestor class). The
generator asserts 35 / 27. The ip NO-GO classes of the probe (the
ip entries in the 61-class NO_GO set — dhcp client-id int-config
classes, flow monitor-new direction/subtraffic, igmp filter and
igmp max-groups count) stay excluded; the full 61-class NO_GO
set is kept in the generator for provenance (it equals the v144
FourHundredGigE NO_GO set, taken from the v144/v146/v148
generators). The ospfv3 and isis subtrees are complete
(v146–v149); the ipv6 protocol-subtree GO classes (12) stay
deferred. Scoped library UNMODIFIED (B1 stands).

## 2. Reservations (holdout first)

Interface list key is the interface name. Train contexts:
FourHundredGigE names 1/0/1, 1/0/2, 1/0/3 (VARIANT_CTXS rotation,
the v144 pattern; pid/ip dummy fields carried for non-name list
keys). Holdout context: name 1/0/24 ONLY — never in any train
record (asserted in-generator by the 1/0/24 marker check), with
holdout IP 10.150.0.1 (new for v150; the v148 10.148.0.1 pool is
not reused) and the disjoint holdout value pools of the
_values_for derivation. Holdout is generated BEFORE the train
parts; zero prompt overlap with any prior file is gated
in-generator and independently verified. Reserved holdout pools
(20,220 reserved-list interface facts, 2,300 reserved-hash
non-interface facts) stay holdout-only and are NOT used here —
reservations are fresh names/values only. Note: the interface
NAME values coincide with the GigabitEthernet /
TenGigabitEthernet / FortyGigabitEthernet / FiftyGigabitEthernet /
TwoHundredGigE tranches' names, but every prompt carries the
FourHundredGigE list key and full FourHundredGigE path, so no
prompt can collide with a v93–v149 record (gated by the dedupe
check against every earlier file, as always).

## 3. Generation (the v144 method, unchanged)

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
- Splits: per-part dev quota 26 (the v144 pattern). Prompt dedupe
  against every earlier split/part/holdout, gated in-generator;
  every batch independently verified by fresh checker code
  (verify_v150_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v150.py` (adapted from gen_corpus_v140.py;
disclosed adaptations: TwoHundredGigE → FourHundredGigE
in all paths, scope ip subtree unchanged, assertions 35
classes / 27 SR/TE-eligible (derivation confirmed pre-generation
2026-12-08: exactly 35 classes, 35 range /
0 enumeration, 0 PRE_EXCLUDED — identical to the v140 TwoHundredGigE set),
holdout IP 10.140.0.1 → 10.150.0.1, part names
iv_200ip/srte_200ip → iv_400ip/srte_400ip, class/record
id prefixes vc_140/scen140 → vc_150/scen150, NO_GO set carried
with the FourHundredGigE rename (the v144 generator's 61-class
set, identical after list-type normalization), finalize base-file
set extended with the v140–v149 additions, v150
ids/groups/origins, probe references v134 → v144 with the
FourHundredGig probe numbers (364 candidates, 303 GO / 61 NO-GO /
1 PRE_EXCLUDED), RS deferral v141 → v151, tranche 137 → 147;
the adapted generator is diffed against gen_corpus_v140.py
(normalizing the renamed tokens) before any
generation: the only differences are the intended
version/list-type/count changes above).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP PM-only; ip/ipv6 top-level trees NO-GO
  (v92). The 61 FourHundredGigE NO-GO classes and the 1 PRE_EXCLUDED
  class of the v144 probe remain excluded. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train.

## 5. After v150

RS profiles over the 35 classes' range leaves (v151), then the
last deferred protocol-under-FourHundredGigE subtree (ipv6 under
FourHundredGigE, 12 GO classes), the remaining interface list
types (same method), cross-family compositions tranche 2+, or the
held B1 library extension. Training stays held until Avinash says
run it in chat (the separately launched v143 full-corpus run
proceeds on its own; v150 records land in later snapshots).
