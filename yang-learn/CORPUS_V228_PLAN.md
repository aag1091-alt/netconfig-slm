# Corpus v228 plan — DEPTH tranche 225 (IV + SR/TE, /native/interface/Loopback/ospfv3 only)

Status: written 2026-12-11 BEFORE any v228 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v226 took the 15
interface-native Loopback GO classes (IV/SR/TE) and v227 their RS
profiles. This tranche takes the FIRST of the protocol subtrees
v226 deferred: **ospfv3 under Loopback only**, mirroring v218's
ospfv3-under-Vlan tranche (itself mirroring v208/v198/v188/v180/v166)
with the list type changed. RS over these classes is deferred to
v229 (the v226→v227 pattern). This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records land
in later snapshots.

Baseline (counted on disk 2026-12-11, manifest accounting):
train 182,491 / dev 10,811 / holdouts 34,017; coverage strict
75,182 raw / 39,775 normalized (97.6% of the 77,026 goal).

## 1. Probe basis (reused from CORPUS_V226_PLAN.md §1, 2026-12-11, plus a v228 derivation confirmation)

The Loopback slice of the /native/interface tree held 201
transp-distinct candidates. Probe (v226, unqualified-`interface`
encoding): **168 GO / 33 NO-GO / 0 PRE_EXCLUDED**. GO by subtree
included **ospfv3 103**; the 153 protocol-subtree GO classes
(ospfv3 103, isis 4, ip 35, ipv6 11) were DEFERRED, not NO-GO.
v226 built the 15 interface-native classes; v227 their RS
profiles.

**Scope of this tranche: the 103 ospfv3-under-Loopback GO classes.**
No fresh yangson probe is run: the v226 probe results are reused
as the arbitration basis, exactly as v218 reused the v216 GO
supply for ospfv3-under-Vlan and v208 reused the v206 supply for
ospfv3-under-Virtual-Template. The class derivation in
gen_corpus_v228.py (same filter as the probe: range/enumeration,
no must/when, no union, leaf's defining module in the scoped
library, transp-distinct, minus NO_GO, subtree == ospfv3) was run
pre-generation as a confirmation count on 2026-12-11
(derive_v228.py + derive_out.txt in hidden_files/v228probe/: an
in-memory transformation of the v226 generator — NO_GO replaced
by the four Loopback ospfv3 entries, the deferred-subtree filter
replaced by the ospfv3 scope filter) and derived **exactly 103
classes (99 range / 4 enumeration), 0 PRE_EXCLUDED** — matching
the probe and the v218/v208/v198 ospfv3 sets' counts. SR/TE
eligibility by the established rule (not key-target, no
choice/case ancestor, not a single-member enumeration): **67
classes** (all range; ineligible: the 32 cost-config
choice-ancestor range classes — 8 under each of ospfv3,
ospfv3/process-id, ospfv3/process-id/ipv4 and
ospfv3/process-id/ipv6 — and all 4 enumeration classes, the
database-filter/all {out} leaves). The generator asserts
103 / 67. The four ospfv3 NO-GO classes of the probe
(ospfv3/authentication-int-config/authentication-type/ipsec/spi,
ospfv3/encryption-config/ipsec/spi,
ospfv3/process-id/ipv4/area/instance,
ospfv3/process-id/ipv6/area/instance) stay excluded; the
generator's NO_GO set is exactly those four Loopback ospfv3 entries
of gen_corpus_v226.py (the scope filter keeps ospfv3 only, so no
other NO_GO entry can bind). The isis / ip / ipv6
protocol-subtree GO classes (50) stay deferred. Scoped library
UNMODIFIED (B1 stands).

## 2. Reservations (holdout first)

Interface list key is the interface name, whose schema type is
**uint32 range 0..2147483647** (v226 §2). Train contexts: Loopback
names **1, 2, 3** (VARIANT_CTXS rotation, the v226 pattern; pid/ip
dummy fields carried for non-name list keys). Holdout context:
name **24** ONLY — never in any train record (asserted
in-generator by the `"name": 24` marker check), with holdout IP
10.228.0.1 (new for v228; the v226 10.226.0.1 pool is not reused)
and the disjoint holdout value pools of the _values_for
derivation. The `_dummy_for` integer-name rule of v226 (context
integer name for the `name` list key) carries over unchanged.
Holdout is generated BEFORE the train parts; zero prompt overlap
with any prior file is gated in-generator and independently
verified. Reserved holdout pools (20,220 reserved-list interface
facts, 2,300 reserved-hash non-interface facts) stay holdout-only
and are NOT used here — reservations are fresh names/values only.
Note: the interface NAME values (1/2/3) coincide with the
v178–v227 tranches' names, but every prompt carries the Loopback
list key and full Loopback/ospfv3 path, so no prompt can collide
with a v93–v227 record (gated by the dedupe check against every
earlier file, as always).

## 3. Generation (the v218 method, unchanged)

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
- Splits: per-part dev quota 26 (the v218 pattern). Prompt
  dedupe against every earlier split/part/holdout, gated
  in-generator; every batch independently verified by fresh
  checker code (verify_v228_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v228.py` (adapted from gen_corpus_v226.py;
disclosed adaptations: scope Loopback interface-native subtrees →
Loopback ospfv3 subtree only (DEFERRED filter replaced by the
SCOPE_SUBTREE filter, the v198 mechanism), NO_GO set replaced
with the four Loopback ospfv3 entries of gen_corpus_v226.py,
class-count assertions 15/8 → 103/67, part names
iv_loopback/srte_loopback → iv_loopbackospf/srte_loopbackospf,
holdout IP 10.226.0.1 → 10.228.0.1, finalize base-file set extended
through v227, probe references stay v226 (whole-tree Loopback
probe, reused as the arbitration basis), RS deferral v227 → v229,
tranche 223 → 225, coverage dir v226cov → v228cov; residual
provenance texts — the docstring's interface-native scope
description, the class-table and finalize blocker texts'
deferred-subtree counts (and the v226 finalize text's stale
"341 candidates" probe count, corrected to the v226 probe's
actual 201) — corrected in the adaptation, no labels changed).
The adapted generator is diffed against gen_corpus_v226.py
(normalizing the renamed tokens) before any generation; the only
differences are the intended version/scope/count changes above.
Verifiers: `verify_v228_common.py`, `verify_v228_holdout.py`,
`verify_v228_iv.py`, `verify_v228_srte.py` (adapted from the
v226 verifiers, same token changes; part names updated).

Corpus v1–v227 files are FROZEN. All v228 work lands as new
files: `gen_corpus_v228.py`, `corpus/parts_v228/`,
`corpus/instances_v228/`, `corpus/train_v228_additions.jsonl`,
`corpus/dev_v228_additions.jsonl`, `corpus/holdout_v228.jsonl`,
`corpus/BUILD_V228_LOG.md`, `corpus/manifest_v228_addendum.json`,
`verify_v228_*.py`.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP PM-only. The 33 Loopback NO-GO classes
  of the v226 probe remain excluded (the four ospfv3 ones via
  NO_GO here; the rest are outside this tranche's scope). Library
  unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train.

## 5. After v228

With v228 the ospfv3-under-Loopback classes have IV/SR/TE depth
over the v226 probe map (103 GO classes). RS profiles over these
classes follow in v229. What remains after that: the deferred
Loopback protocol subtrees (isis, then ip/ipv6 — 50 GO classes),
the other non-reserved interface list types
(Port-channel-subinterface deferred in v216/v226 for its nested
two-level list shape, same method where it fits), cross-family
compositions tranche 2+, or the held B1 library extension.
Training stays held until Avinash says run it in chat; v228
records land in later snapshots.
