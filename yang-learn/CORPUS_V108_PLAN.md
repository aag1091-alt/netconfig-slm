# Corpus v108 plan — DEPTH tranche 105 (IV + SR/TE, /native/interface/TenGigabitEthernet/isis only)

Status: written 2026-12-06 BEFORE any v108 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v104 took the 113
interface-native TenGigabitEthernet GO classes (IV/SR/TE) and v105
their RS profiles; v106 took the first deferred protocol subtree
(ospfv3, 103 classes) and v107 its RS profiles. This tranche takes
the SECOND of the protocol subtrees v104 deferred: **isis under
TenGigabitEthernet only**. RS over these classes is deferred to
v109 (the v106→v107 pattern).

Baseline (counted on disk 2026-12-06, manifest accounting): train
123,403 / dev 6,081 / holdouts 16,433; coverage strict 75,118 raw /
39,775 normalized (97.5% of the 77,026 goal).

## 1. Probe basis (reused from CORPUS_V104_PLAN.md §1, 2026-12-06, plus a v108 derivation confirmation)

The TenGigabitEthernet slice of the /native/interface tree held 367
transp-distinct candidates. First probe (v90 chain builder,
unchanged): 0 GO / 367 NO-GO — an artefact of the chain builder
qualifying the `interface` member; every known-valid
TenGigabitEthernet instance encodes it UNQUALIFIED. Re-probe with
the unqualified-`interface` encoding: **304 GO / 63 NO-GO /
1 PRE_EXCLUDED**. GO by subtree included **isis 42**; the 191
protocol-subtree GO classes (ospfv3 103, isis 42, ip 35, ipv6 11)
were DEFERRED, not NO-GO (the GO set is identical to
GigabitEthernet's after list-type normalization).

**Scope of this tranche: the 42 isis-under-TenGigabitEthernet GO
classes.** No fresh yangson probe is run: the v104 re-probe results
are reused as the arbitration basis, exactly as v97 reused the v93
GO supply for isis-under-Gi. The class derivation in
gen_corpus_v108.py (same filter as the probe: range/enumeration, no
must/when, no union, leaf's defining module in the scoped library,
transp-distinct, minus NO_GO) was run pre-generation as a
confirmation count on 2026-12-06 and derived **exactly 42 classes
(24 range / 18 enumeration), 0 PRE_EXCLUDED** — matching the probe
and the v97 GigabitEthernet set. SR/TE eligibility by the
established rule (not key-target, no choice/case ancestor, not a
single-member enumeration): **24 classes**. The generator asserts
42 / 24. The isis NO-GO classes of the probe (the isis entries in
the 63-class NO_GO set — authentication/password mode/levels/
send-only/encrypt classes, lsp-interval, metric/te-metric levels
classes, tag, and the isis-serial classes) stay excluded; the full
63-class NO_GO set is kept in the generator for provenance (it
equals the v93 GigabitEthernet NO_GO set, list-type normalized,
minus mrp/ring, which is not a TenGigabitEthernet candidate at
all). The ip / ipv6 protocol-subtree GO classes (46) stay deferred.
Scoped library UNMODIFIED (B1 stands).

## 2. Reservations (holdout first)

Interface list key is the interface name. Train contexts:
TenGigabitEthernet1/0/1, 1/0/2, 1/0/3 (VARIANT_CTXS rotation, the
v104 pattern; pid/ip dummy fields carried for non-name list keys).
Holdout context: TenGigabitEthernet1/0/24 ONLY — never in any train
record (asserted in-generator by the 1/0/24 marker check), with
holdout IP 10.108.0.1 (new for v108) and the disjoint holdout value
pools of the _values_for derivation. Holdout is generated BEFORE
the train parts; zero prompt overlap with any prior file is gated
in-generator and independently verified. Reserved holdout pools
(20,220 reserved-list interface facts, 2,300 reserved-hash
non-interface facts) stay holdout-only and are NOT used here —
reservations are fresh names/values only. Note: the interface NAME
values coincide with the GigabitEthernet tranches' names, but every
prompt carries the TenGigabitEthernet list key and full TenGig
path, so no prompt can collide with a v93–v103 record (gated by
the dedupe check against every earlier file, as always).

## 3. Generation (the v104 method, unchanged)

- IV over all 42 classes (train: per class the _iv_cases_train
  rotation over 2 contexts; holdout: holdout pools, 1 bad + 1 valid).
- SR/TE over the 24 eligible classes only: op rotation
  set/add/unset by class index, 4 variants per class; holdout 1
  scenario per class. SR/TE states use the corrected
  unqualified-interface encoding throughout (build_state _qkey).
- Verdicts ONLY from yangson against the scoped library; intended
  labels yangson disagrees with are DROPPED, never relabeled.
  SR/TE additionally apply-checked (v4 transparent applier).
- Splits: per-part dev quota 26 (the v104 pattern). Prompt dedupe
  against every earlier split/part/holdout, gated in-generator;
  every batch independently verified by fresh checker code
  (verify_v108_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing. The
  candidate-v98 Tinker run (launched at Avinash's word, separate
  work) is observed and left untouched by this job.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP PM-only; ip/ipv6 top-level trees NO-GO
  (v92). The 63 TenGig NO-GO classes and the 1 PRE_EXCLUDED class
  of the v104 probe remain excluded. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for train.

## 5. After v108

RS profiles over the 42 classes' range leaves (v109), then the
remaining deferred protocol-under-TenGig subtrees (ip, then ipv6
under-TenGig), the other interface list types (same method),
cross-family compositions tranche 2+, or the held B1 library
extension. Training stays held until Avinash says run it in chat
(the candidate-v98 Tinker run launched at his word is separate
work, observed and left untouched by this job).
