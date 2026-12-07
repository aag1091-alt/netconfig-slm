# Corpus v138 plan — DEPTH tranche 135 (IV + SR/TE, /native/interface/TwoHundredGigE/isis only)

Status: written 2026-12-07 BEFORE any v138 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v134 took the 111
interface-native TwoHundredGigE GO classes (IV/SR/TE) and v135
their RS profiles; v136 took the first deferred protocol subtree
(ospfv3, 103 classes) and v137 its RS profiles. This tranche takes
the SECOND of the protocol subtrees v134 deferred: **isis under
TwoHundredGigE only**. RS over these classes is deferred to
v139 (the v136→v137 pattern).

Baseline (counted on disk 2026-12-07, manifest accounting): train
139,860 / dev 7,263 / holdouts 21,249; coverage strict 75,134 raw /
39,775 normalized (97.5% of the 77,026 goal).

## 1. Probe basis (reused from CORPUS_V134_PLAN.md §1, 2026-12-07)

The TwoHundredGigE slice of the /native/interface tree held
364 transp-distinct candidates. Probe (v124 chain builder with the
unqualified-`interface` encoding): **303 GO / 61 NO-GO /
1 PRE_EXCLUDED**. GO by subtree included **isis 42**; the 192
protocol-subtree GO classes (ospfv3 103, isis 42, ip 35, ipv6 12)
were DEFERRED, not NO-GO.

**Scope of this tranche: the 42 isis-under-TwoHundredGigE
GO classes.** No fresh yangson probe is run: the v134 probe results
are reused as the arbitration basis, exactly as v136 reused the
v134 GO supply for ospfv3-under-TwoHundredGigE and v128 reused the
v124 supply for isis-under-FiftyGigabitEthernet. The class
derivation in gen_corpus_v138.py (same filter as the probe:
range/enumeration, no must/when, no union, leaf's defining module
in the scoped library, transp-distinct, minus NO_GO, subtree ==
isis) was run pre-generation as a confirmation count on
2026-12-07 and derived **exactly 42 classes (24 range /
18 enumeration), 0 PRE_EXCLUDED** — matching the probe and the
v97/v108/v118/v128 GigabitEthernet/TenGigabitEthernet/
FortyGigabitEthernet/FiftyGigabitEthernet sets. SR/TE eligibility
by the established rule (not key-target, no choice/case ancestor,
not a single-member enumeration): **24 classes** (all range). The
generator asserts 42 / 24. The isis NO-GO classes of the probe (the
isis entries in the 61-class NO_GO set — authentication/password
mode/levels/send-only/encrypt classes, lsp-interval, metric/
te-metric levels classes, tag, and the isis-serial classes) stay
excluded; the full 61-class NO_GO set is kept in the generator for
provenance (it equals the v134/v136 TwoHundredGigE NO_GO set,
taken from the v136 generator). The ospfv3 subtree is complete
(v136/v137); the ip / ipv6 protocol-subtree GO classes (47) stay
deferred. Scoped library UNMODIFIED (B1 stands).

## 2. Reservations (holdout first)

Interface list key is the interface name. Train contexts:
TwoHundredGigE names 1/0/1, 1/0/2, 1/0/3 (VARIANT_CTXS rotation,
the v134 pattern; pid/ip dummy fields carried for non-name list
keys). Holdout context: name 1/0/24 ONLY — never in any train
record (asserted in-generator by the 1/0/24 marker check), with
holdout IP 10.138.0.1 (new for v138; the v136 10.136.0.1 pool is
not reused) and the disjoint holdout value pools of the
_values_for derivation. Holdout is generated BEFORE the train
parts; zero prompt overlap with any prior file is gated
in-generator and independently verified. Reserved holdout pools
(20,220 reserved-list interface facts, 2,300 reserved-hash
non-interface facts) stay holdout-only and are NOT used here —
reservations are fresh names/values only. Note: the interface
NAME values coincide with the GigabitEthernet /
TenGigabitEthernet / FortyGigabitEthernet / FiftyGigabitEthernet
tranches' names, but every prompt carries the TwoHundredGigE
list key and full TwoHundredGigE path, so no prompt can collide
with a v93–v137 record (gated by the dedupe check against every
earlier file, as always).

## 3. Generation (the v134 method, unchanged)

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
- Splits: per-part dev quota 26 (the v134 pattern). Prompt dedupe
  against every earlier split/part/holdout, gated in-generator;
  every batch independently verified by fresh checker code
  (verify_v138_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v138.py` (adapted from gen_corpus_v128.py;
disclosed adaptations: FiftyGigabitEthernet → TwoHundredGigE
in all paths, scope isis subtree unchanged, assertions 42 classes
/ 24 SR-TE-eligible (derivation confirmed pre-generation
2026-12-07: exactly 42 classes, 24 range / 18 enumeration,
0 PRE_EXCLUDED — identical to the v128 FiftyGigabitEthernet set),
holdout IP 10.128.0.1 → 10.138.0.1, part names
iv_50isis/srte_50isis → iv_200isis/srte_200isis, class/record
id prefixes vc_128/scen128 → vc_138/scen138, NO_GO set replaced
with the v134/v136 generator's 61-class TwoHundredGigE set,
finalize base-file set extended with the v128–v137 additions,
v138 ids/groups/origins, probe references v124 → v134 with the
TwoHundredGig probe numbers (364 candidates, 303 GO / 61 NO-GO /
1 PRE_EXCLUDED), RS deferral v129 → v139; the adapted generator
was diffed against gen_corpus_v128.py (normalizing the renamed
tokens) before any generation: the only differences are the
intended version/list-type/count changes above).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP PM-only; ip/ipv6 top-level trees NO-GO
  (v92). The 61 TwoHundredGigE NO-GO classes and the 1 PRE_EXCLUDED
  class of the v134 probe remain excluded. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train.

## 5. After v138

RS profiles over the 42 classes' range leaves (v139), then the
remaining deferred protocol-under-TwoHundredGigE subtrees (ip,
then ipv6 under TwoHundredGigE), the remaining interface list
types (same method), cross-family compositions tranche 2+, or the
held B1 library extension. Training stays held until Avinash says
run it in chat.
