# Corpus v188 plan — DEPTH tranche 185 (IV + SR/TE, /native/interface/Port-channel/ospfv3 only)

Status: written 2026-12-09 BEFORE any v188 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v186 took the 106
interface-native Port-channel GO classes (IV/SR/TE) and v187 their
RS profiles. This tranche takes the FIRST of the protocol subtrees
v186 deferred: **ospfv3 under Port-channel only**, mirroring v180's
ospfv3-under-Dialer tranche (itself mirroring v166's
ospfv3-under-AppGigabitEthernet tranche) with the list type changed.
RS over these classes is deferred to v189 (the v186→v187 pattern).
This tranche launches NO training, spends $0, and publishes nothing
to Hugging Face — its records land in later snapshots.

Baseline (counted on disk 2026-12-09, manifest accounting):
train 164,429 / dev 9,206 / holdouts 28,557; coverage strict
75,161 raw / 39,775 normalized (97.6% of the 77,026 goal).

## 1. Probe basis (reused from CORPUS_V186_PLAN.md §1, 2026-12-09, plus a v188 derivation confirmation)

The Port-channel slice of the /native/interface tree held 364
transp-distinct candidates. Probe (v186, unqualified-`interface`
encoding): **297 GO / 67 NO-GO / 1 PRE_EXCLUDED**. GO by subtree
included **ospfv3 103**; the 191 protocol-subtree GO classes
(ospfv3 103, isis 42, ip 35, ipv6 11) were DEFERRED, not NO-GO.
v186 built the 106 interface-native classes; v187 their RS
profiles.

**Scope of this tranche: the 103 ospfv3-under-Port-channel GO
classes.** No fresh yangson probe is run: the v186 probe results
are reused as the arbitration basis, exactly as v180 reused the
v178 GO supply for ospfv3-under-Dialer and v166 reused the v164
GO supply for ospfv3-under-AppGigabitEthernet. The class
derivation in gen_corpus_v188.py (same filter as the probe:
range/enumeration, no must/when, no union, leaf's defining module
in the scoped library, transp-distinct, minus NO_GO, subtree ==
ospfv3) was run pre-generation as a confirmation count on
2026-12-09 (in-memory derivation from the transformed v180
generator, no generator file written before this plan;
derive_v188.py + derive_out.txt in hidden_files/v188probe/) and
derived **exactly 103 classes (99 range / 4 enumeration),
0 PRE_EXCLUDED** — matching the probe and the v156/v166/v180
ospfv3 sets' counts. SR/TE eligibility by the established rule
(not key-target, no choice/case ancestor, not a single-member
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
generator's NO_GO set is exactly those four Port-channel ospfv3
entries of gen_corpus_v186.py (the scope filter keeps ospfv3
only, so no other NO_GO entry can bind). The isis / ip / ipv6
protocol-subtree GO classes (88) stay deferred. Scoped library
UNMODIFIED (B1 stands).

## 2. Reservations (holdout first)

Interface list key is the interface name, whose schema type is
**uint32 range 1..512** (v186 §2). Train contexts: Port-channel
names **1, 2, 3** (VARIANT_CTXS rotation, the v186 pattern;
pid/ip dummy fields carried for non-name list keys). Holdout
context: name **24** ONLY — never in any train record (asserted
in-generator by the `"name": 24` marker check), with holdout IP
10.188.0.1 (new for v188; the v186 10.186.0.1 pool is not
reused) and the disjoint holdout value pools of the
_values_for derivation. The `_dummy_for` integer-name rule of
v178 (context integer name for the `name` list key) carries over
unchanged. Holdout is generated BEFORE the train parts; zero
prompt overlap with any prior file is gated in-generator and
independently verified. Reserved holdout pools (20,220
reserved-list interface facts, 2,300 reserved-hash non-interface
facts) stay holdout-only and are NOT used here — reservations
are fresh names/values only. Note: the interface NAME values
(1/2/3) coincide with the v178–v187 tranches' names, but every
prompt carries the Port-channel list key and full
Port-channel/ospfv3 path, so no prompt can collide with a
v93–v187 record (gated by the dedupe check against every earlier
file, as always).

## 3. Generation (the v180 method, unchanged)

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
- Splits: per-part dev quota 26 (the v180 pattern). Prompt
  dedupe against every earlier split/part/holdout, gated
  in-generator; every batch independently verified by fresh
  checker code (verify_v188_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v188.py` (adapted from gen_corpus_v180.py;
disclosed adaptations: scope Dialer → Port-channel (list key
uint16 0..255 → uint32 1..512 in the reservation text), version
v180 → v188 throughout, probe references v178 → v186 (the
whole-tree Port-channel probe, reused as the arbitration basis),
NO_GO set replaced with the four ospfv3 entries of the v186
generator's NO_GO, part names iv_dialerospf/srte_dialerospf →
iv_portchannelospf/srte_portchannelospf, holdout IP 10.180.0.1 →
10.188.0.1, finalize base-file set extended with the v180–v187
additions, RS deferral v181 → v189, tranche 177 → 185, coverage
dir v180cov → v188cov). The adapted generator is diffed against
gen_corpus_v180.py (normalizing the renamed tokens) before any
generation; the only differences are the intended
version/scope/count changes above.
Verifiers: `verify_v188_common.py`, `verify_v188_holdout.py`,
`verify_v188_iv.py`, `verify_v188_srte.py` (adapted from the
v180 verifiers, same token changes; part names updated).

Corpus v1–v187 files are FROZEN. All v188 work lands as new
files: `gen_corpus_v188.py`, `corpus/parts_v188/`,
`corpus/instances_v188/`, `corpus/train_v188_additions.jsonl`,
`corpus/dev_v188_additions.jsonl`, `corpus/holdout_v188.jsonl`,
`corpus/BUILD_V188_LOG.md`, `corpus/manifest_v188_addendum.json`,
`verify_v188_*.py`.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP PM-only. The 67 Port-channel NO-GO
  classes of the v186 probe remain excluded (the four ospfv3
  ones via NO_GO here; the rest are outside this tranche's
  scope). Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train.

## 5. After v188

RS profiles over the 103 classes' range leaves (v189), then the
remaining deferred Port-channel protocol subtrees (isis, then
ip, then ipv6 — 88 GO classes), the other non-reserved interface
list types (same method), cross-family compositions tranche 2+,
or the held B1 library extension. With v188 (+ v189 RS) the
ospfv3-under-Port-channel subtree deferred in v186 is built. No
new training is launched by this tranche; v188 records land in
later snapshots.
