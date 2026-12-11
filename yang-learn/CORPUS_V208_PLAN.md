# Corpus v208 plan — DEPTH tranche 205 (IV + SR/TE, /native/interface/Virtual-Template/ospfv3 only)

Status: written 2026-12-10 BEFORE any v208 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v206 took the 60
interface-native Virtual-Template GO classes (IV/SR/TE) and v207
their RS profiles. This tranche takes the FIRST of the protocol
subtrees v206 deferred: **ospfv3 under Virtual-Template only**,
mirroring v198's ospfv3-under-Tunnel tranche (itself mirroring
v188/v180/v166) with the list type changed. RS over these classes
is deferred to v209 (the v206→v207 pattern). This tranche launches
NO training, spends $0, and publishes nothing to Hugging Face — its
records land in later snapshots.

Baseline (counted on disk 2026-12-10, manifest accounting):
train 173,546 / dev 10,017 / holdouts 31,309; coverage strict
75,175 raw / 39,775 normalized (97.6% of the 77,026 goal).

## 1. Probe basis (reused from CORPUS_V206_PLAN.md §1, 2026-12-10, plus a v208 derivation confirmation)

The Virtual-Template slice of the /native/interface tree held 327
transp-distinct candidates. Probe (v206, unqualified-`interface`
encoding): **226 GO / 101 NO-GO / 0 PRE_EXCLUDED**. GO by subtree
included **ospfv3 103**; the 166 protocol-subtree GO classes
(ospfv3 103, isis 42, ip 18, ipv6 3) were DEFERRED, not NO-GO.
v206 built the 60 interface-native classes; v207 their RS
profiles.

**Scope of this tranche: the 103 ospfv3-under-Virtual-Template GO
classes.** No fresh yangson probe is run: the v206 probe results
are reused as the arbitration basis, exactly as v198 reused the
v196 GO supply for ospfv3-under-Tunnel and v188 reused the v186 GO
supply for ospfv3-under-Port-channel. The class derivation in
gen_corpus_v208.py (same filter as the probe: range/enumeration,
no must/when, no union, leaf's defining module in the scoped
library, transp-distinct, minus NO_GO, subtree == ospfv3) was run
pre-generation as a confirmation count on 2026-12-10
(derive_v208.py + derive_out.txt in hidden_files/v208probe/:
an in-memory transformation of the v206 generator — NO_GO
replaced by the four Virtual-Template ospfv3 entries, the
deferred-subtree filter replaced by the ospfv3 scope filter) and
derived **exactly 103 classes (99 range / 4 enumeration),
0 PRE_EXCLUDED** — matching the probe and the v198/v188 ospfv3
sets' counts. SR/TE eligibility by the established rule (not
key-target, no choice/case ancestor, not a single-member
enumeration): **67 classes** (all range; ineligible: the 32
cost-config choice-ancestor range classes — 8 under each of
ospfv3, ospfv3/process-id, ospfv3/process-id/ipv4 and
ospfv3/process-id/ipv6 — and all 4 enumeration classes, the
database-filter/all {out} leaves). The generator asserts
103 / 67. The four ospfv3 NO-GO classes of the probe
(ospfv3/authentication-int-config/authentication-type/ipsec/spi,
ospfv3/encryption-config/ipsec/spi,
ospfv3/process-id/ipv4/area/instance,
ospfv3/process-id/ipv6/area/instance) stay excluded; the
generator's NO_GO set is exactly those four Virtual-Template
ospfv3 entries of gen_corpus_v206.py (the scope filter keeps
ospfv3 only, so no other NO_GO entry can bind). The isis / ip /
ipv6 protocol-subtree GO classes (63) stay deferred. Scoped
library UNMODIFIED (B1 stands).

## 2. Reservations (holdout first)

Interface list key is the interface name, whose schema type is
**uint16 range 1..4095** (v206 §2). Train contexts: Virtual-Template
names **1, 2, 3** (VARIANT_CTXS rotation, the v206 pattern;
pid/ip dummy fields carried for non-name list keys). Holdout
context: name **24** ONLY — never in any train record (asserted
in-generator by the `"name": 24` marker check), with holdout IP
10.208.0.1 (new for v208; the v206 10.206.0.1 pool is not
reused) and the disjoint holdout value pools of the
_values_for derivation. The `_dummy_for` integer-name rule of
v206 (context integer name for the `name` list key) carries over
unchanged. Holdout is generated BEFORE the train parts; zero
prompt overlap with any prior file is gated in-generator and
independently verified. Reserved holdout pools (20,220
reserved-list interface facts, 2,300 reserved-hash non-interface
facts) stay holdout-only and are NOT used here — reservations
are fresh names/values only. Note: the interface NAME values
(1/2/3) coincide with the v178–v207 tranches' names, but every
prompt carries the Virtual-Template list key and full
Virtual-Template/ospfv3 path, so no prompt can collide with a
v93–v207 record (gated by the dedupe check against every earlier
file, as always).

## 3. Generation (the v198 method, unchanged)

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
- Splits: per-part dev quota 26 (the v198 pattern). Prompt
  dedupe against every earlier split/part/holdout, gated
  in-generator; every batch independently verified by fresh
  checker code (verify_v208_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v208.py` (adapted from gen_corpus_v206.py;
disclosed adaptations: scope Virtual-Template interface-native
subtrees → Virtual-Template ospfv3 subtree only (DEFERRED filter
replaced by the SCOPE_SUBTREE filter, the v198 mechanism), NO_GO
set replaced with the four Virtual-Template ospfv3 entries of
gen_corpus_v206.py, class-count assertions 60/32 → 103/67, part
names iv_virtualtemplate/srte_virtualtemplate →
iv_virtualtemplateospf/srte_virtualtemplateospf, holdout IP
10.206.0.1 → 10.208.0.1, finalize base-file set extended through
v207, probe references v206 → v206 (whole-tree Virtual-Template
probe, reused as the arbitration basis), RS deferral v207 →
v209, tranche 203 → 205, coverage dir v206cov → v208cov). The
adapted generator is diffed against gen_corpus_v206.py
(normalizing the renamed tokens) before any generation; the only
differences are the intended version/scope/count changes above.
Verifiers: `verify_v208_common.py`, `verify_v208_holdout.py`,
`verify_v208_iv.py`, `verify_v208_srte.py` (adapted from the
v206 verifiers, same token changes; part names updated).

Corpus v1–v207 files are FROZEN. All v208 work lands as new
files: `gen_corpus_v208.py`, `corpus/parts_v208/`,
`corpus/instances_v208/`, `corpus/train_v208_additions.jsonl`,
`corpus/dev_v208_additions.jsonl`, `corpus/holdout_v208.jsonl`,
`corpus/BUILD_V208_LOG.md`, `corpus/manifest_v208_addendum.json`,
`verify_v208_*.py`.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP PM-only. The 101 Virtual-Template
  NO-GO classes of the v206 probe remain excluded (the four
  ospfv3 ones via NO_GO here; the rest are outside this tranche's
  scope). Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train.

## 5. After v208

RS profiles over the 103 classes' range leaves (v209), then the
remaining deferred Virtual-Template protocol subtrees (isis, then
ip, then ipv6 — 63 GO classes), the other non-reserved interface
list types (same method), cross-family compositions tranche 2+,
or the held B1 library extension. With v208 (+ v209 RS) the
ospfv3-under-Virtual-Template subtree deferred in v206 is built.
Training stays held until Avinash says run it in chat; v208
records land in later snapshots.
