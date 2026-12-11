# Corpus v210 plan — DEPTH tranche 207 (IV + SR/TE, /native/interface/Virtual-Template/isis only)

Status: written 2026-12-10 BEFORE any v210 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v206 took the 60
interface-native Virtual-Template GO classes (IV/SR/TE) and v207
their RS profiles; v208 took the first deferred protocol subtree
(ospfv3, 103 classes) and v209 its RS profiles. This tranche takes
the SECOND of the protocol subtrees v206 deferred: **isis under
Virtual-Template only**, mirroring v200's isis-under-Tunnel tranche
(itself mirroring v190) with the list type changed to
Virtual-Template. RS over these classes is deferred to v211 (the
v208→v209 pattern). This tranche launches NO training, spends $0,
and publishes nothing to Hugging Face — its records land in later
snapshots.

Baseline (counted on disk 2026-12-10, manifest accounting):
train 175,235 / dev 10,095 / holdouts 31,761; coverage strict
75,175 raw / 39,775 normalized (97.6% of the 77,026 goal).

## 1. Probe basis (reused from CORPUS_V206_PLAN.md §1, 2026-12-10, plus a v210 derivation confirmation)

The Virtual-Template slice of the /native/interface tree held 327
transp-distinct candidates. Probe (v206, unqualified-`interface`
encoding): **226 GO / 101 NO-GO / 0 PRE_EXCLUDED**. GO by subtree
included **isis 42**; the 166 protocol-subtree GO classes
(ospfv3 103, isis 42, ip 18, ipv6 3) were DEFERRED, not NO-GO.
v206 built the 60 interface-native classes; v207 their RS
profiles; v208/v209 built ospfv3.

**Scope of this tranche: the 42 isis-under-Virtual-Template GO
classes.** No fresh yangson probe is run: the v206 probe results
are reused as the arbitration basis, exactly as v208 reused the
v206 GO supply for ospfv3-under-Virtual-Template and v200 reused
the v196 GO supply for isis-under-Tunnel. The class
derivation in gen_corpus_v210.py (same filter as the probe:
range/enumeration, no must/when, no union, leaf's defining module
in the scoped library, transp-distinct, minus NO_GO, subtree ==
isis) was run pre-generation as a confirmation count on
2026-12-10 (derive_v210.py + derive_out.txt in
hidden_files/v210probe/: an in-memory transformation of the v206
generator — NO_GO replaced by the 17 Virtual-Template isis
entries, the deferred-subtree filter replaced by the isis scope
filter) and derived **exactly 42 classes (24 range / 18
enumeration), 0 PRE_EXCLUDED** — matching the probe. SR/TE
eligibility by the established rule (not key-target, no
choice/case ancestor, not a single-member enumeration): **24
classes** (22 range plus the eligible circuit-type and
authentication mode/options enumerations; ineligible: the 2
choice-ancestor ti-lfa-maximum-metric range classes and the 16
key-target levels enumerations, per the derivation). The
generator asserts 42 / 24. The 17 isis NO-GO classes of the probe
(the isis entries in the v206 generator's NO_GO set —
authentication-lan mode/levels and send-only, ipv6 metric levels,
lsp-interval, metric-fallback classes, metric levels,
password-lan encrypt/levels, prefix-attributes levels, tag, and
te-metric levels/value) stay excluded; the generator's NO_GO set
is exactly those 17 Virtual-Template isis entries of
gen_corpus_v206.py (the scope filter keeps isis only, so no other
NO_GO entry can bind). The ip / ipv6 protocol-subtree GO classes
(21) stay deferred. Scoped library UNMODIFIED (B1 stands).

## 2. Reservations (holdout first)

Interface list key is the interface name, whose schema type is
**uint16 range 1..4095** (v206 §2). Train contexts: Virtual-Template
names **1, 2, 3** (VARIANT_CTXS rotation, the v206 pattern;
pid/ip dummy fields carried for non-name list keys). Holdout
context: name **24** ONLY — never in any train record (asserted
in-generator by the `"name": 24` marker check), with holdout IP
10.210.0.1 (new for v210; the v208 10.208.0.1 pool is not
reused) and the disjoint holdout value pools of the
_values_for derivation. The `_dummy_for` integer-name rule of
v206 (context integer name for the `name` list key) carries over
unchanged. Holdout is generated BEFORE the train parts; zero
prompt overlap with any prior file is gated in-generator and
independently verified. Reserved holdout pools (20,220
reserved-list interface facts, 2,300 reserved-hash non-interface
facts) stay holdout-only and are NOT used here — reservations
are fresh names/values only. Note: the interface NAME values
(1/2/3) coincide with the v178–v209 tranches' names, but every
prompt carries the Virtual-Template list key and full
Virtual-Template/isis path, so no prompt can collide with a
v93–v209 record (gated by the dedupe check against every earlier
file, as always).

## 3. Generation (the v208 method, unchanged)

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
- Splits: per-part dev quota 26 (the v208 pattern). Prompt
  dedupe against every earlier split/part/holdout, gated
  in-generator; every batch independently verified by fresh
  checker code (verify_v210_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v210.py` (adapted from gen_corpus_v208.py;
disclosed adaptations: scope subtree ospfv3 → isis, version
v208 → v210 throughout, NO_GO set replaced with the 17 isis
entries of the v206 generator's NO_GO, class-count assertions
103/67 → 42/24 (derivation confirmed pre-generation, §1), part
names iv_virtualtemplateospf/srte_virtualtemplateospf →
iv_virtualtemplateisis/srte_virtualtemplateisis, holdout IP
10.208.0.1 → 10.210.0.1, finalize base-file set extended through
v209, RS deferral v209 → v211, tranche 205 → 207, coverage
dir v208cov → v210cov). The adapted generator is diffed against
gen_corpus_v208.py (normalizing the renamed tokens) before any
generation; the only differences are the intended
version/scope/count changes above.
Verifiers: `verify_v210_common.py`, `verify_v210_holdout.py`,
`verify_v210_iv.py`, `verify_v210_srte.py` (adapted from the
v208 verifiers, same token changes; part names updated).

Corpus v1–v209 files are FROZEN. All v210 work lands as new
files: `gen_corpus_v210.py`, `corpus/parts_v210/`,
`corpus/instances_v210/`, `corpus/train_v210_additions.jsonl`,
`corpus/dev_v210_additions.jsonl`, `corpus/holdout_v210.jsonl`,
`corpus/BUILD_V210_LOG.md`, `corpus/manifest_v210_addendum.json`,
`verify_v210_*.py`.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP PM-only. The 101 Virtual-Template
  NO-GO classes of the v206 probe remain excluded (the 17 isis
  ones via NO_GO here; the rest are outside this tranche's scope).
  Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train.

## 5. After v210

RS profiles over the 42 classes' range leaves (v211), then the
remaining deferred Virtual-Template protocol subtrees (ip, then
ipv6 — 21 GO classes), the other non-reserved interface list types
(same method), cross-family compositions tranche 2+, or the
held B1 library extension. With v210 (+ v211 RS) the
isis-under-Virtual-Template subtree deferred in v206 is built.
Training stays held until Avinash says run it in chat; v210 records
land in later snapshots.
