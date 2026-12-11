# Corpus v212 plan — DEPTH tranche 209 (IV + SR/TE, /native/interface/Virtual-Template/ip only)

Status: written 2026-12-10 BEFORE any v212 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v206 took the 60
interface-native Virtual-Template GO classes (IV/SR/TE) and v207
their RS profiles; v208 took the first deferred protocol subtree
(ospfv3, 103 classes) and v209 its RS profiles; v210 took the
second deferred subtree (isis, 42 classes) and v211 its RS
profiles. This tranche takes the THIRD of the protocol subtrees
v206 deferred: **ip under Virtual-Template only**, mirroring v202's
ip-under-Tunnel tranche and v210's isis-under-Virtual-Template
tranche with the subtree changed to ip. RS over these classes is
deferred to v213 (the v210→v211 pattern). This tranche launches NO
training, spends $0, and publishes nothing to Hugging Face — its
records land in later snapshots.

Baseline (counted on disk 2026-12-10, manifest accounting):
train 175,997 / dev 10,172 / holdouts 32,013; coverage strict
75,175 raw / 39,775 normalized (97.6% of the 77,026 goal).

## 1. Probe basis (reused from CORPUS_V206_PLAN.md §1, 2026-12-10, plus a v212 derivation confirmation)

The Virtual-Template slice of the /native/interface tree held 327
transp-distinct candidates. Probe (v206, unqualified-`interface`
encoding): **226 GO / 101 NO-GO / 0 PRE_EXCLUDED**. GO by subtree
included **ip 18**; the 166 protocol-subtree GO classes
(ospfv3 103, isis 42, ip 18, ipv6 3) were DEFERRED, not NO-GO.
v206 built the 60 interface-native classes; v207 their RS
profiles; v208/v209 built ospfv3; v210/v211 built isis.

**Scope of this tranche: the 18 ip-under-Virtual-Template GO
classes.** No fresh yangson probe is run: the v206 probe results
are reused as the arbitration basis, exactly as v210 reused the
v206 GO supply for isis-under-Virtual-Template and v202 reused
the v196 GO supply for ip-under-Tunnel. The class derivation in
gen_corpus_v212.py (same filter as the probe: range/enumeration,
no must/when, no union, leaf's defining module in the scoped
library, transp-distinct, minus NO_GO, subtree == ip) was run
pre-generation as a confirmation count on 2026-12-10
(derive_v212.py + derive_out.txt in hidden_files/v212probe/: an
in-memory transformation of the v206 generator — NO_GO replaced
by the 7 Virtual-Template ip entries, the deferred-subtree
filter replaced by the ip scope filter) and derived **exactly
18 classes (18 range / 0 enumeration), 0 PRE_EXCLUDED** —
matching the probe and the v192/v202 ip sets' shape. SR/TE
eligibility by the established rule (not key-target, no
choice/case ancestor, not a single-member enumeration): **12
classes** (all range; ineligible: the 6 choice-ancestor igmp
helper-address/udl and mroute-proxy classes — CEM-ACR, Loopback
and MFR under each — per the derivation). The generator asserts
18 / 12. The 7 ip NO-GO classes of the probe (ip/flow/monitor-new
direction and subtraffic, ip/igmp/filter, ip/igmp/max-groups/count,
ip/nhrp-v4/nhrp/responder CEM-ACR/Loopback/MFR) stay excluded; the
generator's NO_GO set is exactly those 7 Virtual-Template ip
entries of gen_corpus_v206.py (the scope filter keeps ip only, so
no other NO_GO entry can bind — note the filter is
split("/")[4] == "ip", so ipv6 classes, whose split element is
"ipv6", cannot bind). The ipv6 protocol-subtree GO classes (3)
stay deferred. Scoped library UNMODIFIED (B1 stands).

## 2. Reservations (holdout first)

Interface list key is the interface name, whose schema type is
**uint16 range 1..4095** (v206 §2). Train contexts: Virtual-Template
names **1, 2, 3** (VARIANT_CTXS rotation, the v206 pattern;
pid/ip dummy fields carried for non-name list keys). Holdout
context: name **24** ONLY — never in any train record (asserted
in-generator by the `"name": 24` marker check), with holdout IP
10.212.0.1 (new for v212; the v210 10.210.0.1 pool is not
reused) and the disjoint holdout value pools of the
_values_for derivation. The `_dummy_for` integer-name rule of
v206 (context integer name for the `name` list key) carries over
unchanged. Holdout is generated BEFORE the train parts; zero
prompt overlap with any prior file is gated in-generator and
independently verified. Reserved holdout pools (20,220
reserved-list interface facts, 2,300 reserved-hash non-interface
facts) stay holdout-only and are NOT used here — reservations
are fresh names/values only. Note: the interface NAME values
(1/2/3) coincide with the v178–v211 tranches' names, but every
prompt carries the Virtual-Template list key and full
Virtual-Template/ip path, so no prompt can collide with a
v93–v211 record (gated by the dedupe check against every earlier
file, as always).

## 3. Generation (the v210 method, unchanged)

- IV over all 18 classes (train: per class the _iv_cases_train
  rotation over 2 contexts; holdout: holdout pools, 1 bad +
  1 valid).
- SR/TE over the 12 eligible classes only: op rotation
  set/add/unset by class index, 4 variants per class; holdout 1
  scenario per class. SR/TE states use the corrected
  unqualified-interface encoding throughout (build_state _qkey).
- Verdicts ONLY from yangson against the scoped library; intended
  labels yangson disagrees with are DROPPED, never relabeled.
  SR/TE additionally apply-checked (v4 transparent applier).
- Splits: per-part dev quota 26 (the v210 pattern). Prompt
  dedupe against every earlier split/part/holdout, gated
  in-generator; every batch independently verified by fresh
  checker code (verify_v212_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v212.py` (adapted from gen_corpus_v210.py;
disclosed adaptations: scope subtree isis → ip, version
v210 → v212 throughout, NO_GO set replaced with the 7 ip
entries of the v206 generator's NO_GO, class-count assertions
42/24 → 18/12 (derivation confirmed pre-generation, §1), part
names iv_virtualtemplateisis/srte_virtualtemplateisis →
iv_virtualtemplateip/srte_virtualtemplateip, holdout IP
10.210.0.1 → 10.212.0.1, finalize base-file set extended through
v211, RS deferral v211 → v213, tranche 207 → 209, coverage
dir v210cov → v212cov). The adapted generator is diffed against
gen_corpus_v210.py (normalizing the renamed tokens) before any
generation; the only differences are the intended
version/scope/count changes above.
Verifiers: `verify_v212_common.py`, `verify_v212_holdout.py`,
`verify_v212_iv.py`, `verify_v212_srte.py` (adapted from the
v210 verifiers, same token changes; part names updated).

Corpus v1–v211 files are FROZEN. All v212 work lands as new
files: `gen_corpus_v212.py`, `corpus/parts_v212/`,
`corpus/instances_v212/`, `corpus/train_v212_additions.jsonl`,
`corpus/dev_v212_additions.jsonl`, `corpus/holdout_v212.jsonl`,
`corpus/BUILD_V212_LOG.md`, `corpus/manifest_v212_addendum.json`,
`verify_v212_*.py`.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP PM-only. The 101 Virtual-Template
  NO-GO classes of the v206 probe remain excluded (the 7 ip
  ones via NO_GO here; the rest are outside this tranche's scope).
  Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train.

## 5. After v212

RS profiles over the 18 classes' range leaves (v213), then the
last deferred Virtual-Template protocol subtree (ipv6 — 3 GO
classes), the other non-reserved interface list types (same
method), cross-family compositions tranche 2+, or the held B1
library extension. With v212 (+ v213 RS) the
ip-under-Virtual-Template subtree deferred in v206 is built.
Training stays held until Avinash says run it in chat; v212 records
land in later snapshots.
