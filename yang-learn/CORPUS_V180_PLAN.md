# Corpus v180 plan — DEPTH tranche 177 (IV + SR/TE, /native/interface/Dialer/ospfv3 only)

Status: written 2026-12-09 BEFORE any v180 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v178 took the 6
interface-native Dialer GO classes (IV; SR/TE empty by construction)
and v179 their RS profiles. This tranche takes the FIRST of the
protocol subtrees v178 deferred: **ospfv3 under Dialer only**,
mirroring v166's ospfv3-under-AppGigabitEthernet tranche with the
list type changed (integer interface key, §2). RS over these
classes is deferred to v181 (the v178→v179 pattern). This tranche
launches NO training, spends $0, and publishes nothing to Hugging
Face — its records land in later snapshots.

Baseline (counted on disk 2026-12-09, manifest accounting):
train 160,071 / dev 8,889 / holdouts 27,289; coverage strict
75,154 raw / 39,775 normalized (97.5% of the 77,026 goal).

## 1. Probe basis (reused from CORPUS_V178_PLAN.md §1, 2026-12-09, plus a v180 derivation confirmation)

The Dialer slice of the /native/interface tree held 157
transp-distinct candidates. Probe (v178, unqualified-`interface`
encoding): **137 GO / 20 NO-GO / 0 PRE_EXCLUDED**. GO by subtree
included **ospfv3 103**; the 131 protocol-subtree GO classes
(ospfv3 103, ip 17, ipv6 11) were DEFERRED, not NO-GO. v178 built
the 6 interface-native classes; v179 their RS profiles.

**Scope of this tranche: the 103 ospfv3-under-Dialer GO
classes.** No fresh yangson probe is run: the v178 probe results
are reused as the arbitration basis, exactly as v166 reused the
v164 GO supply for ospfv3-under-AppGigabitEthernet and v172
reused the v164 GO supply for ipv6-under-AppGigabitEthernet. The
class derivation in gen_corpus_v180.py (same filter as the probe:
range/enumeration, no must/when, no union, leaf's defining module
in the scoped library, transp-distinct, minus NO_GO, subtree ==
ospfv3) was run pre-generation as a confirmation count on
2026-12-09 (in-memory derivation from the transformed v178
generator, no generator file written before this plan;
derive_v180.py + derive_out.txt in hidden_files/v180probe/) and
derived **exactly 103 classes (99 range / 4 enumeration),
0 PRE_EXCLUDED** — matching the probe and the v156/v166
Ethernet-family ospfv3 sets' counts. SR/TE eligibility by the
established rule (not key-target, no choice/case ancestor, not a
single-member enumeration): **67 classes** (all range; ineligible:
the 32 cost-config choice-ancestor range classes — 8 under each
of ospfv3, ospfv3/process-id, ospfv3/process-id/ipv4 and
ospfv3/process-id/ipv6 — and all 4 enumeration classes, the
database-filter/all {out} leaves). The generator asserts
103 / 67. (The probe JSON's own eligibility flag counted 68;
the generator rule — which also excludes single-member
enumerations — is authoritative, as in v166, and gives 67.)
The four ospfv3 NO-GO classes of the probe
(ospfv3/authentication-int-config/authentication-type/ipsec/spi,
ospfv3/encryption-config/ipsec/spi,
ospfv3/process-id/ipv4/area/instance,
ospfv3/process-id/ipv6/area/instance) stay excluded; the full
20-class Dialer NO_GO set (taken from the v178 generator) is
kept in the generator for provenance. The ip / ipv6
protocol-subtree GO classes (28) stay deferred. Scoped library
UNMODIFIED (B1 stands).

## 2. Reservations (holdout first)

Interface list key is the interface name, whose schema type is
**uint16 range 0..255** (v178 §2). Train contexts: Dialer names
**1, 2, 3** (VARIANT_CTXS rotation, the v178 pattern; pid/ip
dummy fields carried for non-name list keys). Holdout context:
name **24** ONLY — never in any train record (asserted
in-generator by the `"name": 24` marker check), with holdout IP
10.180.0.1 (new for v180; the v178 10.178.0.1 pool is not
reused) and the disjoint holdout value pools of the
_values_for derivation. The `_dummy_for` integer-name rule of
v178 (context integer name for the `name` list key) carries over
unchanged. Holdout is generated BEFORE the train parts; zero
prompt overlap with any prior file is gated in-generator and
independently verified. Reserved holdout pools (20,220
reserved-list interface facts, 2,300 reserved-hash non-interface
facts) stay holdout-only and are NOT used here — reservations
are fresh names/values only. Note: the interface NAME values
(1/2/3) coincide with the v178/v179 tranches' names, but every
prompt carries the Dialer list key and full
Dialer/ospfv3 path, so no prompt can collide with a v93–v179
record (gated by the dedupe check against every earlier file,
as always).

## 3. Generation (the v178 method, unchanged)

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
- Splits: per-part dev quota 26 (the v178 pattern). Prompt
  dedupe against every earlier split/part/holdout, gated
  in-generator; every batch independently verified by fresh
  checker code (verify_v180_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v180.py` (adapted from gen_corpus_v178.py;
disclosed adaptations: scope interface-native subtrees →
ospfv3 subtree only (SCOPE_SUBTREE = "ospfv3", the DEFERRED_SUBTREES
filter replaced by the scope filter, the v166 mechanism),
class-count assertions 6/0 → 103/67 (derivation confirmed
pre-generation 2026-12-09: exactly 103 classes, 99 range /
4 enumeration, 0 PRE_EXCLUDED), part names
iv_dialer/srte_dialer → iv_dialerospf/srte_dialerospf, holdout
IP 10.178.0.1 → 10.180.0.1, finalize base-file set extended
with the v178–v179 additions, probe references v178 (whole-tree
probe, reused as the arbitration basis), RS deferral
v179 → v181, tranche 175 → 177, coverage dir v178cov →
v180cov). The adapted generator is diffed against
gen_corpus_v178.py (normalizing the renamed tokens) before any
generation; the only differences are the intended
version/scope/count changes above.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP PM-only. The 20 Dialer NO-GO classes
  of the v178 probe remain excluded. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train.

## 5. After v180

RS profiles over the 103 classes' range leaves (v181), then the
remaining deferred Dialer protocol subtrees (ip, then ipv6 —
28 GO classes), the other non-reserved interface list types
(same method), cross-family compositions tranche 2+, or the
held B1 library extension. With v180 (+ v181 RS) the
ospfv3-under-Dialer subtree deferred in v178 is built. No new
training is launched by this tranche; v180 records land in
later snapshots.
