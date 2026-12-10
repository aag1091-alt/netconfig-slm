# Corpus v200 plan — DEPTH tranche 197 (IV + SR/TE, /native/interface/Tunnel/isis only)

Status: written 2026-12-10 BEFORE any v200 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v196 took the 40
interface-native Tunnel GO classes (IV/SR/TE) and v197 their RS
profiles; v198 took the first deferred protocol subtree (ospfv3,
103 classes) and v199 its RS profiles. This tranche takes the
SECOND of the protocol subtrees v196 deferred: **isis under
Tunnel only**, mirroring v190's isis-under-Port-channel tranche
(itself mirroring v168) with the list type changed to Tunnel.
RS over these classes is deferred to v201 (the v198→v199 pattern).
This tranche launches NO training, spends $0, and publishes
nothing to Hugging Face — its records land in later snapshots.

Baseline (counted on disk 2026-12-10, manifest accounting):
train 170,533 / dev 9,697 / holdouts 30,345; coverage strict
75,168 raw / 39,775 normalized (97.6% of the 77,026 goal).

## 1. Probe basis (reused from CORPUS_V196_PLAN.md §1, 2026-12-10, plus a v200 derivation confirmation)

The Tunnel slice of the /native/interface tree held 311
transp-distinct candidates. Probe (v196, unqualified-`interface`
encoding): **230 GO / 81 NO-GO / 0 PRE_EXCLUDED**. GO by subtree
included **isis 41**; the 190 protocol-subtree GO classes
(ospfv3 103, isis 41, ip 35, ipv6 11) were DEFERRED, not NO-GO.
v196 built the 40 interface-native classes; v197 their RS
profiles; v198/v199 built ospfv3.

**Scope of this tranche: the 41 isis-under-Tunnel GO
classes.** No fresh yangson probe is run: the v196 probe results
are reused as the arbitration basis, exactly as v198 reused the
v196 GO supply for ospfv3-under-Tunnel and v190 reused the
v186 GO supply for isis-under-Port-channel. The class
derivation in gen_corpus_v200.py (same filter as the probe:
range/enumeration, no must/when, no union, leaf's defining module
in the scoped library, transp-distinct, minus NO_GO, subtree ==
isis) was run pre-generation as a confirmation count on
2026-12-10 (derive_v200.py + derive_out.txt in
hidden_files/v200probe/: an in-memory transformation of the v196
generator — NO_GO replaced by the 13 Tunnel isis entries, the
deferred-subtree filter replaced by the isis scope filter) and
derived **exactly 41 classes (24 range / 17 enumeration),
0 PRE_EXCLUDED** — matching the probe. SR/TE eligibility by the
established rule (not key-target, no choice/case ancestor, not a
single-member enumeration): **26 classes** (24 range minus the
2 choice-ancestor ti-lfa-maximum-metric classes, plus the
eligible circuit-type and isis-serial authentication
mode/options, password encrypt and three-way-handshake
implementor enumerations, per the derivation). The generator
asserts 41 / 26. The 13 isis NO-GO classes of the probe (the
isis entries in the v196 generator's NO_GO set — ipv6 metric
levels, lsp-interval, metric-fallback classes, metric levels,
prefix-attributes levels, tag, te-metric levels/value) stay
excluded; the generator's NO_GO set is exactly those 13 Tunnel
isis entries of gen_corpus_v196.py (the scope filter keeps isis
only, so no other NO_GO entry can bind). The ip / ipv6
protocol-subtree GO classes (46) stay deferred. Scoped library
UNMODIFIED (B1 stands).

## 2. Reservations (holdout first)

Interface list key is the interface name, whose schema type is
**uint32 range 0..2147483647** (v196 §2). Train contexts: Tunnel
names **1, 2, 3** (VARIANT_CTXS rotation, the v196 pattern;
pid/ip dummy fields carried for non-name list keys). Holdout
context: name **24** ONLY — never in any train record (asserted
in-generator by the `"name": 24` marker check), with holdout IP
10.200.0.1 (new for v200; the v198 10.198.0.1 pool is not
reused) and the disjoint holdout value pools of the
_values_for derivation. The `_dummy_for` integer-name rule of
v196 (context integer name for the `name` list key) carries over
unchanged. Holdout is generated BEFORE the train parts; zero
prompt overlap with any prior file is gated in-generator and
independently verified. Reserved holdout pools (20,220
reserved-list interface facts, 2,300 reserved-hash non-interface
facts) stay holdout-only and are NOT used here — reservations
are fresh names/values only. Note: the interface NAME values
(1/2/3) coincide with the v178–v199 tranches' names, but every
prompt carries the Tunnel list key and full Tunnel/isis path,
so no prompt can collide with a v93–v199 record (gated by the
dedupe check against every earlier file, as always).

## 3. Generation (the v198 method, unchanged)

- IV over all 41 classes (train: per class the _iv_cases_train
  rotation over 2 contexts; holdout: holdout pools, 1 bad +
  1 valid).
- SR/TE over the 26 eligible classes only: op rotation
  set/add/unset by class index, 4 variants per class; holdout 1
  scenario per class. SR/TE states use the corrected
  unqualified-interface encoding throughout (build_state _qkey).
- Verdicts ONLY from yangson against the scoped library; intended
  labels yangson disagrees with are DROPPED, never relabeled.
  SR/TE additionally apply-checked (v4 transparent applier).
- Splits: per-part dev quota 26 (the v198 pattern). Prompt
  dedupe against every earlier split/part/holdout, gated
  in-generator; every batch independently verified by fresh
  checker code (verify_v200_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v200.py` (adapted from gen_corpus_v198.py;
disclosed adaptations: scope subtree ospfv3 → isis, version
v198 → v200 throughout, NO_GO set replaced with the 13 isis
entries of the v196 generator's NO_GO, class-count assertions
103/67 → 41/26 (derivation confirmed pre-generation, §1), part
names iv_tunnelospf/srte_tunnelospf →
iv_tunnelisis/srte_tunnelisis, holdout IP 10.198.0.1 →
10.200.0.1, finalize base-file set extended with the v198–v199
additions, RS deferral v199 → v201, tranche 195 → 197, coverage
dir v198cov → v200cov). The adapted generator is diffed against
gen_corpus_v198.py (normalizing the renamed tokens) before any
generation; the only differences are the intended
version/scope/count changes above.
Verifiers: `verify_v200_common.py`, `verify_v200_holdout.py`,
`verify_v200_iv.py`, `verify_v200_srte.py` (adapted from the
v198 verifiers, same token changes; part names updated).

Corpus v1–v199 files are FROZEN. All v200 work lands as new
files: `gen_corpus_v200.py`, `corpus/parts_v200/`,
`corpus/instances_v200/`, `corpus/train_v200_additions.jsonl`,
`corpus/dev_v200_additions.jsonl`, `corpus/holdout_v200.jsonl`,
`corpus/BUILD_V200_LOG.md`, `corpus/manifest_v200_addendum.json`,
`verify_v200_*.py`.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP PM-only. The 81 Tunnel NO-GO classes
  of the v196 probe remain excluded (the 13 isis ones via
  NO_GO here; the rest are outside this tranche's scope).
  Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train.

## 5. After v200

RS profiles over the 41 classes' range leaves (v201), then the
remaining deferred Tunnel protocol subtrees (ip, then ipv6 —
46 GO classes), the other non-reserved interface list types
(same method), cross-family compositions tranche 2+, or the
held B1 library extension. With v200 (+ v201 RS) the
isis-under-Tunnel subtree deferred in v196 is built. Training
stays held until Avinash says run it in chat; v200 records land
in later snapshots.
