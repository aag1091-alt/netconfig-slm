# Corpus v220 plan — DEPTH tranche 217 (IV + SR/TE, /native/interface/Vlan/isis only)

Status: written 2026-12-11 BEFORE any v220 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v218 took the ospfv3-under-Vlan
classes (IV/SR/TE) and v219 their RS profiles. This tranche takes
the SECOND of the protocol subtrees v216 deferred: **isis under
Vlan only**, mirroring v210's isis-under-Virtual-Template tranche
(itself mirroring v200/v190) with the list type changed. RS over
these classes is deferred to v221 (the v218→v219 pattern). This
tranche launches NO training, spends $0, and publishes nothing to
Hugging Face — its records land in later snapshots.

Baseline (counted on disk 2026-12-11, manifest accounting):
train 180,043 / dev 10,481 / holdouts 33,199; coverage strict
75,175 raw / 39,775 normalized (97.6% of the 77,026 goal).

## 1. Probe basis (reused from CORPUS_V216_PLAN.md §1, 2026-12-11, plus a v220 derivation confirmation)

The Vlan slice of the /native/interface tree held 341
transp-distinct candidates. Probe (v216, unqualified-`interface`
encoding): **285 GO / 56 NO-GO / 0 PRE_EXCLUDED**. GO by subtree
included **isis 42**; the 191 protocol-subtree GO classes
(ospfv3 103, isis 42, ip 35, ipv6 11) were DEFERRED, not NO-GO.
v216 built the 94 interface-native classes; v217 their RS
profiles; v218/v219 built ospfv3.

**Scope of this tranche: the 42 isis-under-Vlan GO classes.**
No fresh yangson probe is run: the v216 probe results are reused
as the arbitration basis, exactly as v210 reused the v206 GO
supply for isis-under-Virtual-Template and v218 reused the v216
supply for ospfv3-under-Vlan. The class derivation in
gen_corpus_v220.py (same filter as the probe: range/enumeration,
no must/when, no union, leaf's defining module in the scoped
library, transp-distinct, minus NO_GO, subtree == isis) was run
pre-generation as a confirmation count on 2026-12-11
(derive_v220.py + derive_out.txt in hidden_files/v220probe/: an
in-memory transformation of the v216 generator — NO_GO replaced
by the 21 Vlan isis entries, the deferred-subtree filter
replaced by the isis scope filter) and derived **exactly 42
classes (24 range / 18 enumeration), 0 PRE_EXCLUDED** —
matching the probe and the v210 isis set's counts. SR/TE
eligibility by the established rule (not key-target, no
choice/case ancestor, not a single-member enumeration): **24
classes** (22 range plus the eligible circuit-type and
isis-lan authentication mode/options enumerations; ineligible:
the 16 key-target levels enumerations and the 2
choice-ancestor ti-lfa-maximum-metric range classes, per the
derivation). The generator asserts 42 / 24. The 21 isis NO-GO
classes of the probe (the isis entries in the v216 generator's
NO_GO set — ipv6 metric levels, isis-lan authentication
mode/levels and send-only, isis-lan password encrypt/levels,
isis-serial authentication mode-options, isis-serial
hello-multiplier, isis-serial password encrypt, isis-serial
three-way-handshake implementor, lsp-interval, the six
metric-fallback classes, metric levels, prefix-attributes
levels, tag, and te-metric levels/value) stay excluded; the
generator's NO_GO set is exactly those 21 Vlan isis entries of
gen_corpus_v216.py (the scope filter keeps isis only, so no
other NO_GO entry can bind). The ip / ipv6 protocol-subtree GO
classes (46) stay deferred. Scoped library UNMODIFIED (B1
stands).

## 2. Reservations (holdout first)

Interface list key is the interface name, whose schema type is
**uint16 range 1..4094** (v216 §2). Train contexts: Vlan names
**1, 2, 3** (VARIANT_CTXS rotation, the v216 pattern; pid/ip
dummy fields carried for non-name list keys). Holdout context:
name **24** ONLY — never in any train record (asserted
in-generator by the `"name": 24` marker check), with holdout IP
10.220.0.1 (new for v220; the v218 10.218.0.1 pool is not reused)
and the disjoint holdout value pools of the _values_for
derivation. The `_dummy_for` integer-name rule of v216 (context
integer name for the `name` list key) carries over unchanged.
Holdout is generated BEFORE the train parts; zero prompt overlap
with any prior file is gated in-generator and independently
verified. Reserved holdout pools (20,220 reserved-list interface
facts, 2,300 reserved-hash non-interface facts) stay holdout-only
and are NOT used here — reservations are fresh names/values only.
Note: the interface NAME values (1/2/3) coincide with the
v178–v219 tranches' names, but every prompt carries the Vlan list
key and full Vlan/isis path, so no prompt can collide with a
v93–v219 record (gated by the dedupe check against every earlier
file, as always).

## 3. Generation (the v218 method, unchanged)

- IV over all 42 classes (train: per class the _iv_cases_train
  rotation over 2 contexts; holdout: holdout pools, 1 bad +
  1 valid).
- SR/TE over the 24 eligible classes only: op rotation
  set/add/unset by class index, 4 variants per class; holdout 1
  scenario per class. SR/TE states use the corrected
  unqualified-interface encoding throughout (build_state _qkey).
- Verdicts ONLY from yangson against the scoped library; intended
  labels yangson disagrees with are DROPPED, never relabeled.
  SR/TE additionally apply-checked (v4 transparent applier).
- Splits: per-part dev quota 26 (the v218 pattern). Prompt
  dedupe against every earlier split/part/holdout, gated
  in-generator; every batch independently verified by fresh
  checker code (verify_v220_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v220.py` (adapted from gen_corpus_v218.py;
disclosed adaptations: scope Vlan ospfv3 subtree → Vlan isis
subtree only (SCOPE_SUBTREE value), NO_GO set replaced with the
21 Vlan isis entries of gen_corpus_v216.py, class-count
assertions 103/67 → 42/24, part names
iv_vlanospf/srte_vlanospf → iv_vlanisis/srte_vlanisis, holdout IP
10.218.0.1 → 10.220.0.1, finalize base-file set extended through
v219, RS deferral v219 → v221, tranche 215 → 217, coverage dir
v218cov → v220cov). The adapted generator is diffed against
gen_corpus_v218.py (normalizing the renamed tokens) before any
generation; the only differences are the intended
version/scope/count changes above. Verifiers:
`verify_v220_common.py`, `verify_v220_holdout.py`,
`verify_v220_iv.py`, `verify_v220_srte.py` (adapted from the
v218 verifiers, same token changes; part names updated).

Corpus v1–v219 files are FROZEN. All v220 work lands as new
files: `gen_corpus_v220.py`, `corpus/parts_v220/`,
`corpus/instances_v220/`, `corpus/train_v220_additions.jsonl`,
`corpus/dev_v220_additions.jsonl`, `corpus/holdout_v220.jsonl`,
`corpus/BUILD_V220_LOG.md`, `corpus/manifest_v220_addendum.json`,
`verify_v220_*.py`.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP PM-only. The 56 Vlan NO-GO classes of
  the v216 probe remain excluded (the 21 isis ones via NO_GO
  here; the rest are outside this tranche's scope). Library
  unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train.

## 5. After v220

With v220 the isis-under-Vlan classes have IV/SR/TE depth over
the v216 probe map (42 GO classes). RS profiles over these
classes follow in v221. What remains after that: the deferred
Vlan protocol subtrees (ip, then ipv6 — 46 GO classes), the
other non-reserved interface list types (Port-channel-subinterface
deferred in v216 for its nested two-level list shape, same
method where it fits), cross-family compositions tranche 2+, or
the held B1 library extension. Training stays held until Avinash
says run it in chat; v220 records land in later snapshots.
