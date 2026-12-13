# Corpus v250 plan — DEPTH tranche 247 (IV + SR/TE, /native/interface/vmi/ospfv3 only)

Status: written 2026-12-12 BEFORE any v250 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v248 took the 6
interface-native vmi GO classes (IV; SR/TE empty by construction)
and v249 their RS profiles. This tranche takes the protocol subtree
v248 deferred: **ospfv3 under vmi only**, mirroring v180's
ospfv3-under-Dialer tranche with the list type changed (integer
interface key, §2). RS over these classes is deferred to v251
(the v248→v249 pattern). This tranche launches NO training, spends
$0, and publishes nothing to Hugging Face — its records land in
later snapshots.

Baseline (counted on disk 2026-12-12, manifest accounting):
train 189,755 / dev 11,606 / holdouts 36,305; coverage strict
75,189 raw / 39,775 normalized (97.6% of the 77,026 goal).

## 1. Probe basis (reused from CORPUS_V248_PLAN.md §1, 2026-12-12, plus a v250 derivation confirmation)

The vmi slice of the /native/interface tree held 113
transp-distinct candidates. Probe (v248, unqualified-`interface`
encoding): **109 GO / 4 NO-GO / 0 PRE_EXCLUDED**. GO by subtree
included **ospfv3 103**; those 103 protocol-subtree GO classes
were DEFERRED, not NO-GO. v248 built the 6 interface-native
classes; v249 their RS profiles.

**Scope of this tranche: the 103 ospfv3-under-vmi GO classes.**
No fresh yangson probe is run: the v248 probe results are reused
as the arbitration basis, exactly as v180 reused the v178 GO
supply for ospfv3-under-Dialer and v166 reused the v164 GO supply
for ospfv3-under-AppGigabitEthernet. The class derivation in
gen_corpus_v250.py (same filter as the probe: range/enumeration,
no must/when, no union, leaf's defining module in the scoped
library, transp-distinct, minus NO_GO, subtree == ospfv3) was run
pre-generation as a confirmation count on 2026-12-12 (in-memory
derivation from the transformed v248 generator, no generator file
written before this plan; derive_v250.py + derive_out.txt in
hidden_files/v250probe/) and derived **exactly 103 classes
(99 range / 4 enumeration), 0 PRE_EXCLUDED** — matching the probe
and the v180 Dialer ospfv3 set's counts. SR/TE eligibility by the
established rule (not key-target, no choice/case ancestor, not a
single-member enumeration): **67 classes** (all range; ineligible:
the 32 cost-config choice-ancestor range classes — 8 under each
of ospfv3, ospfv3/process-id, ospfv3/process-id/ipv4 and
ospfv3/process-id/ipv6 — and all 4 enumeration classes, the
database-filter/all {out} leaves). The generator asserts 103 / 67.
(The probe JSON's own eligibility flag counted 68; the generator
rule — which also excludes single-member enumerations — is
authoritative, as in v180, and gives 67.) The four ospfv3 NO-GO
classes of the probe
(ospfv3/authentication-int-config/authentication-type/ipsec/spi,
ospfv3/encryption-config/ipsec/spi,
ospfv3/process-id/ipv4/area/instance,
ospfv3/process-id/ipv6/area/instance) stay excluded; the full
4-class vmi NO_GO set (taken from the v248 generator) is kept in
the generator for provenance. Scoped library UNMODIFIED
(B1 stands).

## 2. Reservations (holdout first)

Interface list key is the interface name, whose schema type is
**uint32 range 1..2147483647** (v248 §2). Train contexts: vmi
names **1, 2, 3** (VARIANT_CTXS rotation, the v248 pattern;
pid/ip dummy fields carried for non-name list keys). Holdout
context: name **24** ONLY — never in any train record (asserted
in-generator by the `"name": 24` marker check), with holdout IP
10.250.0.1 (new for v250; the v248 10.248.0.1 pool is not reused)
and the disjoint holdout value pools of the _values_for
derivation. The `_dummy_for` integer-name rule of v248 (context
integer name for the `name` list key) carries over unchanged.
Holdout is generated BEFORE the train parts; zero prompt overlap
with any prior file is gated in-generator and independently
verified. Reserved holdout pools (20,220 reserved-list interface
facts, 2,300 reserved-hash non-interface facts) stay holdout-only
and are NOT used here — reservations are fresh names/values only.
Note: the interface NAME values (1/2/3) coincide with the
v248/v249 tranches' names, but every prompt carries the vmi list
key and full vmi/ospfv3 path, so no prompt can collide with a
v93–v249 record (gated by the dedupe check against every earlier
file, as always).

## 3. Generation (the v248 method, unchanged)

- IV over all 103 classes (train: per class the _iv_cases_train
  rotation over 2 contexts; holdout: holdout pools, 1 bad +
  1 valid).
- SR/TE over the 67 eligible classes only: op rotation
  set/add/unset by class index, 4 variants per class; holdout 1
  scenario per class. SR/TE states use the corrected
  unqualified-interface encoding throughout (build_state _qkey).
- Verdicts ONLY from yangson against the scoped library; intended
  labels yangson disagrees with are DROPPED, never relabeled.
  SR/TE additionally apply-checked (v4 transparent applier).
- Splits: per-part dev quota 26 (the v248 pattern). Prompt
  dedupe against every earlier split/part/holdout, gated
  in-generator; every batch independently verified by fresh
  checker code (verify_v250_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v250.py` (adapted from gen_corpus_v248.py;
disclosed adaptations: scope interface-native subtrees →
ospfv3 subtree only (SCOPE_SUBTREE = "ospfv3", the DEFERRED_SUBTREES
filter replaced by the scope filter, the v180 mechanism),
class-count assertions 6/0 → 103/67 (derivation confirmed
pre-generation 2026-12-12: exactly 103 classes, 99 range /
4 enumeration, 0 PRE_EXCLUDED), part names
iv_vmi/srte_vmi → iv_vmiospf/srte_vmiospf, holdout
IP 10.248.0.1 → 10.250.0.1, finalize base-file set extended
with the v248–v249 additions, probe references stay v248 (the
whole-tree probe, reused as the arbitration basis), RS deferral
v249 → v251, tranche 245 → 247, coverage dir v248cov →
v250cov). The adapted generator is diffed against
gen_corpus_v248.py (normalizing the renamed tokens) before any
generation; the only differences are the intended
version/scope/count changes above.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP PM-only. The 4 vmi NO-GO classes
  of the v248 probe remain excluded. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST** (v235): Port-channel-subinterface ground
  stays blocked under the chain-only method, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train.

## 5. After v250

RS profiles over the 103 classes' range leaves (v251), then the
other remaining non-reserved single-level interface list types
(LISP, Multilink, Vif, overlay and smaller types, same method),
cross-family compositions, or a planned companion-state
methodology extension for the Port-channel-subinterface ground.
With v250 (+ v251 RS) the ospfv3-under-vmi subtree deferred in
v248 is built and the vmi tree is complete on the current probe
map. No new training is launched by this tranche; v250 records
land in later snapshots.
