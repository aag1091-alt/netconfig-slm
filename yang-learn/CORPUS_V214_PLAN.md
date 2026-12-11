# Corpus v214 plan — DEPTH tranche 211 (IV + SR/TE, /native/interface/Virtual-Template/ipv6 only)

Status: written 2026-12-10 BEFORE any v214 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v206 took the 60
interface-native Virtual-Template GO classes (IV/SR/TE) and v207
their RS profiles; v208 took ospfv3 and v209 its RS; v210 took
isis and v211 its RS; v212 took ip and v213 its RS. This tranche
takes the FOURTH and LAST of the protocol subtrees v206 deferred:
**ipv6 under Virtual-Template only**, mirroring v212's
ip-under-Virtual-Template tranche and v204's ipv6-under-Tunnel
tranche with the subtree changed to ipv6. RS over these classes is
deferred to v215 (the v212→v213 pattern). This tranche launches NO
training, spends $0, and publishes nothing to Hugging Face — its
records land in later snapshots.

Baseline (counted on disk 2026-12-10, manifest accounting):
train 176,535 / dev 10,250 / holdouts 32,193; coverage strict
75,175 raw / 39,775 normalized (97.6% of the 77,026 goal).

## 1. Probe basis (reused from CORPUS_V206_PLAN.md §1, 2026-12-10, plus a v214 derivation confirmation)

The Virtual-Template slice of the /native/interface tree held 327
transp-distinct candidates. Probe (v206, unqualified-`interface`
encoding): **226 GO / 101 NO-GO / 0 PRE_EXCLUDED**. GO by subtree
included **ipv6 3**; the 166 protocol-subtree GO classes
(ospfv3 103, isis 42, ip 18, ipv6 3) were DEFERRED, not NO-GO.
v206 built the 60 interface-native classes; v207 their RS
profiles; v208/v209 built ospfv3; v210/v211 built isis;
v212/v213 built ip.

**Scope of this tranche: the 3 ipv6-under-Virtual-Template GO
classes.** No fresh yangson probe is run: the v206 probe results
are reused as the arbitration basis, exactly as v212 reused the
v206 GO supply for ip-under-Virtual-Template and v204 reused the
v196 GO supply for ipv6-under-Tunnel. The class derivation in
gen_corpus_v214.py (same filter as the probe: range/enumeration,
no must/when, no union, leaf's defining module in the scoped
library, transp-distinct, minus NO_GO, subtree == ipv6) was run
pre-generation as a confirmation count on 2026-12-10
(derive_v214.py + derive_out.txt in hidden_files/v214probe/: an
in-memory transformation of the v206 generator — NO_GO replaced
by the 8 Virtual-Template ipv6 entries, the deferred-subtree
filter replaced by the ipv6 scope filter) and derived **exactly
3 classes (2 range / 1 enumeration), 0 PRE_EXCLUDED** —
matching the probe and the v204 ipv6-under-Tunnel set's shape.
SR/TE eligibility by the established rule (not key-target, no
choice/case ancestor, not a single-member enumeration): **3
classes** (all eligible; the enumeration has 3 members). The
generator asserts 3 / 3. The 8 ipv6 NO-GO classes of the probe
(ipv6/flow/monitor-new/direction, ipv6/flow/monitor-new/subtraffic,
ipv6/nd/ns-interval, ipv6/nd/reachable-time,
ipv6/nd/router-preference, ipv6/nhrp/responder/CEM-ACR,
ipv6/nhrp/responder/Loopback, ipv6/nhrp/responder/MFR) stay
excluded; the generator's NO_GO set is exactly those 8
Virtual-Template ipv6 entries of gen_corpus_v206.py (the scope
filter keeps ipv6 only, so no other NO_GO entry can bind — note
the filter is split("/")[4] == "ipv6", so ip classes, whose split
element is "ip", cannot bind). Scoped library UNMODIFIED
(B1 stands).

The 3 classes (derive_out.txt): nd/ra/interval/interval_sec
(uint16 4..65535), nd/ra/specific-route/lifetime (uint32
0..4294967295), nd/ra/specific-route/preference (enum High/
Medium/Low).

## 2. Reservations (holdout first)

Interface list key is the interface name, whose schema type is
**uint16 range 1..4095** (v206 §2). Train contexts: Virtual-Template
names **1, 2, 3** (VARIANT_CTXS rotation, the v206 pattern;
pid/ip dummy fields carried for non-name list keys). Holdout
context: name **24** ONLY — never in any train record (asserted
in-generator by the `"name": 24` marker check), with holdout IP
10.214.0.1 (new for v214; the v212 10.212.0.1 pool is not
reused) and the disjoint holdout value pools of the
_values_for derivation. The `_dummy_for` integer-name rule of
v206 (context integer name for the `name` list key) carries over
unchanged. Holdout is generated BEFORE the train parts; zero
prompt overlap with any prior file is gated in-generator and
independently verified. Reserved holdout pools (20,220
reserved-list interface facts, 2,300 reserved-hash non-interface
facts) stay holdout-only and are NOT used here — reservations
are fresh names/values only. Note: the interface NAME values
(1/2/3) coincide with the v178–v213 tranches' names, but every
prompt carries the Virtual-Template list key and full
Virtual-Template/ipv6 path, so no prompt can collide with a
v93–v213 record (gated by the dedupe check against every earlier
file, as always).

## 3. Generation (the v212 method, unchanged)

- IV over all 3 classes (train: per class the _iv_cases_train
  rotation over 2 contexts; holdout: holdout pools, 1 bad +
  1 valid).
- SR/TE over the 3 eligible classes only: op rotation
  set/add/unset by class index, 4 variants per class; holdout 1
  scenario per class. SR/TE states use the corrected
  unqualified-interface encoding throughout (build_state _qkey).
- Verdicts ONLY from yangson against the scoped library; intended
  labels yangson disagrees with are DROPPED, never relabeled.
  SR/TE additionally apply-checked (v4 transparent applier).
- Splits: per-part dev quota 26 (the v212 pattern). Prompt
  dedupe against every earlier split/part/holdout, gated
  in-generator; every batch independently verified by fresh
  checker code (verify_v214_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v214.py` (adapted from gen_corpus_v212.py;
disclosed adaptations: scope subtree ip → ipv6, version
v212 → v214 throughout, NO_GO set replaced with the 8 ipv6
entries of the v206 generator's NO_GO, class-count assertions
18/12 → 3/3 (derivation confirmed pre-generation, §1), part
names iv_virtualtemplateip/srte_virtualtemplateip →
iv_virtualtemplateipv6/srte_virtualtemplateipv6, holdout IP
10.212.0.1 → 10.214.0.1, finalize base-file set extended through
v213, RS deferral v213 → v215, tranche 209 → 211, coverage
dir v212cov → v214cov). The adapted generator is diffed against
gen_corpus_v212.py (normalizing the renamed tokens) before any
generation; the only differences are the intended
version/scope/count changes above.
Verifiers: `verify_v214_common.py`, `verify_v214_holdout.py`,
`verify_v214_iv.py`, `verify_v214_srte.py` (adapted from the
v212 verifiers, same token changes; part names updated).

Corpus v1–v213 files are FROZEN. All v214 work lands as new
files: `gen_corpus_v214.py`, `corpus/parts_v214/`,
`corpus/instances_v214/`, `corpus/train_v214_additions.jsonl`,
`corpus/dev_v214_additions.jsonl`, `corpus/holdout_v214.jsonl`,
`corpus/BUILD_V214_LOG.md`, `corpus/manifest_v214_addendum.json`,
`verify_v214_*.py`.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP PM-only. The 101 Virtual-Template
  NO-GO classes of the v206 probe remain excluded (the 8 ipv6
  ones via NO_GO here; the rest are outside this tranche's scope).
  Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train.

## 5. After v214

RS profiles over the 3 classes' range leaves (v215), then the
other non-reserved interface list types (same method),
cross-family compositions tranche 2+, or the held B1 library
extension. With v214 (+ v215 RS) the
ipv6-under-Virtual-Template subtree deferred in v206 is built,
completing all four deferred Virtual-Template protocol subtrees.
Training stays held until Avinash says run it in chat; v214 records
land in later snapshots.
