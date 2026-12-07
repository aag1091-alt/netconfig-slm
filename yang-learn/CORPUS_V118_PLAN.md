# Corpus v118 plan — DEPTH tranche 115 (IV + SR/TE, /native/interface/FortyGigabitEthernet/isis only)

Status: written 2026-12-06 BEFORE any v118 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v114 took the 112
interface-native FortyGigabitEthernet GO classes (IV/SR/TE) and v115
their RS profiles; v116 took the first deferred protocol subtree
(ospfv3, 103 classes) and v117 its RS profiles. This tranche takes
the SECOND of the protocol subtrees v114 deferred: **isis under
FortyGigabitEthernet only**. RS over these classes is deferred to
v119 (the v116→v117 pattern).

Baseline (counted on disk 2026-12-06, manifest accounting): train
128,881 / dev 6,477 / holdouts 18,037; coverage strict 75,125 raw /
39,775 normalized (97.5% of the 77,026 goal).

## 1. Probe basis (reused from CORPUS_V114_PLAN.md §1, 2026-12-06, plus a v118 derivation confirmation)

The FortyGigabitEthernet slice of the /native/interface tree held
366 transp-distinct candidates. First probe (v90 chain builder,
unchanged): 0 GO / 366 NO-GO — an artefact of the chain builder
qualifying the `interface` member; every known-valid
FortyGigabitEthernet instance encodes it UNQUALIFIED. Re-probe with
the unqualified-`interface` encoding: **303 GO / 63 NO-GO /
1 PRE_EXCLUDED**. GO by subtree included **isis 42**; the 191
protocol-subtree GO classes (ospfv3 103, isis 42, ip 35, ipv6 11)
were DEFERRED, not NO-GO (the GO set is identical to
TenGigabitEthernet's after list-type normalization, except the
cts/role-based/sgt-map/sgt class, which is not a
FortyGigabitEthernet candidate at all and is not in isis).

**Scope of this tranche: the 42 isis-under-FortyGigabitEthernet GO
classes.** No fresh yangson probe is run: the v114 re-probe results
are reused as the arbitration basis, exactly as v108 reused the
v104 GO supply for isis-under-TenGig and v116 reused it for
ospfv3-under-FortyGig. The class derivation in
gen_corpus_v118.py (same filter as the probe: range/enumeration, no
must/when, no union, leaf's defining module in the scoped library,
transp-distinct, minus NO_GO, subtree == isis) was run
pre-generation as a confirmation count on 2026-12-06 and derived
**exactly 42 classes (24 range / 18 enumeration), 0 PRE_EXCLUDED** —
matching the probe and the v97/v108 GigabitEthernet/
TenGigabitEthernet sets. SR/TE eligibility by the established rule
(not key-target, no choice/case ancestor, not a single-member
enumeration): **24 classes** (all range). The generator asserts
42 / 24. The isis NO-GO classes of the probe (the isis entries in
the 63-class NO_GO set — authentication/password mode/levels/
send-only/encrypt classes, lsp-interval, metric/te-metric levels
classes, tag, and the isis-serial classes) stay excluded; the full
63-class NO_GO set is kept in the generator for provenance (it
equals the v104 TenGigabitEthernet NO_GO set, list-type normalized —
the v114 plan verified the FortyGig set identical, 63/63). The
ip / ipv6 protocol-subtree GO classes (46) stay deferred.
Scoped library UNMODIFIED (B1 stands).

## 2. Reservations (holdout first)

Interface list key is the interface name. Train contexts:
FortyGigabitEthernet1/0/1, 1/0/2, 1/0/3 (VARIANT_CTXS rotation, the
v114 pattern; pid/ip dummy fields carried for non-name list keys).
Holdout context: FortyGigabitEthernet1/0/24 ONLY — never in any
train record (asserted in-generator by the 1/0/24 marker check),
with holdout IP 10.118.0.1 (new for v118) and the disjoint holdout
value pools of the _values_for derivation. Holdout is generated
BEFORE the train parts; zero prompt overlap with any prior file is
gated in-generator and independently verified. Reserved holdout
pools (20,220 reserved-list interface facts, 2,300 reserved-hash
non-interface facts) stay holdout-only and are NOT used here —
reservations are fresh names/values only. Note: the interface NAME
values coincide with the GigabitEthernet / TenGigabitEthernet
tranches' names, but every prompt carries the FortyGigabitEthernet
list key and full FortyGig path, so no prompt can collide with a
v93–v117 record (gated by the dedupe check against every earlier
file, as always).

## 3. Generation (the v114 method, unchanged)

- IV over all 42 classes (train: per class the _iv_cases_train
  rotation over 2 contexts; holdout: holdout pools, 1 bad + 1
  valid).
- SR/TE over the 24 eligible classes only: op rotation
  set/add/unset by class index, 4 variants per class; holdout 1
  scenario per class. SR/TE states use the corrected
  unqualified-interface encoding throughout (build_state _qkey).
- Verdicts ONLY from yangson against the scoped library; intended
  labels yangson disagrees with are DROPPED, never relabeled.
  SR/TE additionally apply-checked (v4 transparent applier).
- Splits: per-part dev quota 26 (the v114 pattern). Prompt dedupe
  against every earlier split/part/holdout, gated in-generator;
  every batch independently verified by fresh checker code
  (verify_v118_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v118.py` (adapted from gen_corpus_v108.py;
disclosed adaptations: TenGigabitEthernet → FortyGigabitEthernet
in all paths, scope isis subtree unchanged, assertions 42 classes
/ 24 SR-TE-eligible (derivation confirmed pre-generation
2026-12-06: exactly 42 classes, 24 range / 18 enumeration,
0 PRE_EXCLUDED — identical to the v108 TenGigabitEthernet set),
holdout IP 10.108.0.1 → 10.118.0.1, part names
iv_tisis/srte_tisis → iv_fisis/srte_fisis, class/record id prefixes
vc_108/scen108 → vc_118/scen118, finalize base-file set extended
with the v108–v117 additions, v118 ids/groups/origins, probe
references v104 → v114 with the FortyGig probe numbers
(366 candidates, 303 GO / 63 NO-GO / 1 PRE_EXCLUDED), RS deferral
v109 → v119).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP PM-only; ip/ipv6 top-level trees NO-GO
  (v92). The 63 FortyGig NO-GO classes and the 1 PRE_EXCLUDED class
  of the v114 probe remain excluded. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train.

## 5. After v118

RS profiles over the 42 classes' range leaves (v119), then the
remaining deferred protocol-under-FortyGig subtrees (ip, then ipv6
under-FortyGig), the remaining interface list types (same method),
cross-family compositions tranche 2+, or the held B1 library
extension. Training stays held until Avinash says run it in chat.
