# Corpus v190 plan — DEPTH tranche 187 (IV + SR/TE, /native/interface/Port-channel/isis only)

Status: written 2026-12-09 BEFORE any v190 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v186 took the 106
interface-native Port-channel GO classes (IV/SR/TE) and v187 their
RS profiles; v188 took the first deferred protocol subtree
(ospfv3, 103 classes) and v189 its RS profiles. This tranche takes
the SECOND of the protocol subtrees v186 deferred: **isis under
Port-channel only**, mirroring v168's isis-under-AppGigabitEthernet
tranche (itself mirroring v158) with the list type changed to the
integer-keyed Port-channel. RS over these classes is deferred to
v191 (the v188→v189 pattern). This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records land
in later snapshots.

Baseline (counted on disk 2026-12-09, manifest accounting):
train 166,118 / dev 9,284 / holdouts 29,009; coverage strict
75,161 raw / 39,775 normalized (97.6% of the 77,026 goal).

## 1. Probe basis (reused from CORPUS_V186_PLAN.md §1, 2026-12-09, plus a v190 derivation confirmation)

The Port-channel slice of the /native/interface tree held 364
transp-distinct candidates. Probe (v186, unqualified-`interface`
encoding): **297 GO / 67 NO-GO / 1 PRE_EXCLUDED**. GO by subtree
included **isis 42**; the 191 protocol-subtree GO classes
(ospfv3 103, isis 42, ip 35, ipv6 11) were DEFERRED, not NO-GO.
v186 built the 106 interface-native classes; v187 their RS
profiles; v188/v189 built ospfv3.

**Scope of this tranche: the 42 isis-under-Port-channel GO
classes.** No fresh yangson probe is run: the v186 probe results
are reused as the arbitration basis, exactly as v188 reused the
v186 GO supply for ospfv3-under-Port-channel and v168 reused the
v164 GO supply for isis-under-AppGigabitEthernet. The class
derivation in gen_corpus_v190.py (same filter as the probe:
range/enumeration, no must/when, no union, leaf's defining module
in the scoped library, transp-distinct, minus NO_GO, subtree ==
isis) was run pre-generation as a confirmation count on
2026-12-09 (in-memory derivation from the transformed v188
generator, no generator file written before this plan;
derive_v190.py + derive_out.txt in hidden_files/v190probe/) and
derived **exactly 42 classes (24 range / 18 enumeration),
0 PRE_EXCLUDED** — matching the probe and the v158/v168 isis sets'
counts. SR/TE eligibility by the established rule (not key-target,
no choice/case ancestor, not a single-member enumeration):
**24 classes** (all range; ineligible: the 17 key-target
enumeration classes, the 2 choice-ancestor ti-lfa-maximum-metric
range classes, offset by the eligible circuit-type and
authentication mode/options enumerations — net 24 eligible per
the derivation). The generator asserts 42 / 24. The 21 isis
NO-GO classes of the probe (the isis entries in the v186
generator's NO_GO set — ipv6 metric levels, authentication-lan
mode levels/send-only, password-lan encrypt/levels, isis-serial
classes, lsp-interval, metric-fallback classes, metric levels,
prefix-attributes levels, tag, te-metric levels/value) stay
excluded; the generator's NO_GO set is exactly those 21
Port-channel isis entries of gen_corpus_v186.py (the scope filter
keeps isis only, so no other NO_GO entry can bind). The ip / ipv6
protocol-subtree GO classes (46) stay deferred. Scoped library
UNMODIFIED (B1 stands).

## 2. Reservations (holdout first)

Interface list key is the interface name, whose schema type is
**uint32 range 1..512** (v186 §2). Train contexts: Port-channel
names **1, 2, 3** (VARIANT_CTXS rotation, the v186 pattern;
pid/ip dummy fields carried for non-name list keys). Holdout
context: name **24** ONLY — never in any train record (asserted
in-generator by the `"name": 24` marker check), with holdout IP
10.190.0.1 (new for v190; the v188 10.188.0.1 pool is not
reused) and the disjoint holdout value pools of the
_values_for derivation. The `_dummy_for` integer-name rule of
v178 (context integer name for the `name` list key) carries over
unchanged. Holdout is generated BEFORE the train parts; zero
prompt overlap with any prior file is gated in-generator and
independently verified. Reserved holdout pools (20,220
reserved-list interface facts, 2,300 reserved-hash non-interface
facts) stay holdout-only and are NOT used here — reservations
are fresh names/values only. Note: the interface NAME values
(1/2/3) coincide with the v178–v189 tranches' names, but every
prompt carries the Port-channel list key and full
Port-channel/isis path, so no prompt can collide with a
v93–v189 record (gated by the dedupe check against every earlier
file, as always).

## 3. Generation (the v188 method, unchanged)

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
- Splits: per-part dev quota 26 (the v188 pattern). Prompt
  dedupe against every earlier split/part/holdout, gated
  in-generator; every batch independently verified by fresh
  checker code (verify_v190_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v190.py` (adapted from gen_corpus_v188.py;
disclosed adaptations: scope subtree ospfv3 → isis, version
v188 → v190 throughout, NO_GO set replaced with the 21 isis
entries of the v186 generator's NO_GO, class-count assertions
103/67 → 42/24 (derivation confirmed pre-generation, §1), part
names iv_portchannelospf/srte_portchannelospf →
iv_portchannelisis/srte_portchannelisis, holdout IP 10.188.0.1 →
10.190.0.1, finalize base-file set extended with the v188–v189
additions, RS deferral v189 → v191, tranche 185 → 187, coverage
dir v188cov → v190cov). The adapted generator is diffed against
gen_corpus_v188.py (normalizing the renamed tokens) before any
generation; the only differences are the intended
version/scope/count changes above.
Verifiers: `verify_v190_common.py`, `verify_v190_holdout.py`,
`verify_v190_iv.py`, `verify_v190_srte.py` (adapted from the
v188 verifiers, same token changes; part names updated).

Corpus v1–v189 files are FROZEN. All v190 work lands as new
files: `gen_corpus_v190.py`, `corpus/parts_v190/`,
`corpus/instances_v190/`, `corpus/train_v190_additions.jsonl`,
`corpus/dev_v190_additions.jsonl`, `corpus/holdout_v190.jsonl`,
`corpus/BUILD_V190_LOG.md`, `corpus/manifest_v190_addendum.json`,
`verify_v190_*.py`.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP PM-only. The 67 Port-channel NO-GO
  classes of the v186 probe remain excluded (the 21 isis ones via
  NO_GO here; the rest are outside this tranche's scope). Library
  unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train.

## 5. After v190

RS profiles over the 42 classes' range leaves (v191), then the
remaining deferred Port-channel protocol subtrees (ip, then
ipv6 — 46 GO classes), the other non-reserved interface list
types (same method), cross-family compositions tranche 2+, or
the held B1 library extension. With v190 (+ v191 RS) the
isis-under-Port-channel subtree deferred in v186 is built. No
new training is launched by this tranche; v190 records land in
later snapshots.
