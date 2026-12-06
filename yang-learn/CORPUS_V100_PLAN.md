# Corpus v100 plan — DEPTH tranche 97 (IV + SR/TE, /native/interface/GigabitEthernet/ip only)

Status: written 2026-12-06 BEFORE any v100 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v93 took the 113
interface-native GigabitEthernet GO classes (IV/SR/TE) and v94 their
RS profiles; v95/v96 took ospfv3-under-Gi, v97/v99 took
isis-under-Gi (the v98 slot went to COMPOSITION tranche 1). This
tranche takes the THIRD of the protocol subtrees v93 deferred:
**ip under GigabitEthernet only**. RS over these classes is
deferred to v101 (the v95→v96 pattern).

Baseline (counted on disk 2026-12-06, manifest accounting): train
118,667 / dev 5,759 / holdouts 15,075; coverage strict 75,111 raw /
39,775 normalized (97.5% of the 77,026 goal).

## 1. Probe basis (reused from CORPUS_V93_PLAN.md §1, 2026-12-05, plus a v100 derivation confirmation)

The GigabitEthernet slice of the /native/interface tree held 368
transp-distinct candidates. First probe (v90 chain builder,
unchanged): 0 GO / 368 NO-GO — an artefact of the chain builder
qualifying the `interface` member; every known-valid
GigabitEthernet instance encodes it UNQUALIFIED. Re-probe with the
unqualified-`interface` encoding (736 instances, one valid + one bad
per class): **304 GO / 64 NO-GO / 1 PRE_EXCLUDED**. GO by subtree
included **ip 35**; the 191 protocol-subtree GO classes
(ospfv3 103, isis 42, ip 35, ipv6 11) were DEFERRED, not NO-GO.

**Scope of this tranche: the 35 ip-under-GigabitEthernet GO
classes.** No fresh yangson probe is run: the v93 re-probe results
are reused as the arbitration basis, exactly as v95/v97 reused them
for ospfv3/isis. The class derivation in gen_corpus_v100.py (same
filter as the probe: range/enumeration, no must/when, no union,
leaf's defining module in the scoped library, transp-distinct,
minus NO_GO) was run pre-generation as a confirmation count on
2026-12-06 and derived **exactly 35 classes (35 range /
0 enumeration), 0 PRE_EXCLUDED** — matching the probe.
SR/TE eligibility by the established rule (not key-target, no
choice/case ancestor, not a single-member enumeration):
**27 classes** (ineligible: the 6 choice-ancestor igmp
helper-address/mroute-proxy interface-name classes, the
router-ospf message-digest-key id key-target class, and the
router-ospf ttl-security hops choice-ancestor class).
The generator asserts 35 / 27. The ip NO-GO classes of the probe
(the ip entries in the 64-class NO_GO set — dhcp client-id
int-config classes, flow monitor-new direction/subtraffic, igmp
filter and igmp max-groups count) stay excluded; the full
64-class NO_GO set is kept in the generator for provenance. The
ipv6 protocol-subtree GO classes (11) stay deferred.
Scoped library UNMODIFIED (B1 stands).

## 2. Reservations (holdout first)

Interface list key is the interface name. Train contexts:
GigabitEthernet1/0/1, 1/0/2, 1/0/3 (VARIANT_CTXS rotation, the v93
pattern; pid/ip dummy fields carried for non-name list keys).
Holdout context: GigabitEthernet1/0/24 ONLY — never in any train
record (asserted in-generator by the 1/0/24 marker check), with
holdout IP 10.100.0.1 and the disjoint holdout value pools of the
_values_for derivation. Holdout is generated BEFORE the train
parts; zero prompt overlap with any prior file is gated
in-generator and independently verified. Reserved holdout pools
(20,220 reserved-list interface facts, 2,300 reserved-hash
non-interface facts) stay holdout-only and are NOT used here —
reservations are fresh names/values only.

## 3. Generation (the v93/v95/v97 method, unchanged)

- IV over all 35 classes (train: per class the _iv_cases_train
  rotation over 2 contexts; holdout: holdout pools, 1 bad + 1 valid).
- SR/TE over the 27 eligible classes only: op rotation
  set/add/unset by class index, 4 variants per class; holdout 1
  scenario per class. SR/TE states use the corrected
  unqualified-interface encoding throughout (build_state _qkey).
- Verdicts ONLY from yangson against the scoped library; intended
  labels yangson disagrees with are DROPPED, never relabeled.
  SR/TE additionally apply-checked (v4 transparent applier).
- Splits: per-part dev quota 26 (the v93 pattern). Prompt dedupe
  against every earlier split/part/holdout, gated in-generator;
  every batch independently verified by fresh checker code
  (verify_v100_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP PM-only; ip/ipv6 top-level trees NO-GO
  (v92). The 64 Gi NO-GO classes and the 1 PRE_EXCLUDED class of
  the v93 probe remain excluded. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for train.

## 5. After v100

RS profiles over the 35 classes' range leaves (v101), then the
last deferred protocol-under-Gi subtree (ipv6 under-Gi, 11 GO
classes), the other interface list types (same subtrees under
TenGigabitEthernet etc. — new transp classes, same method),
further cross-family compositions, or the held B1 library
extension. Training stays held until Avinash says run it in chat
(the candidate-v98 Tinker run launched at his word is separate
work, observed and left untouched by this job).
