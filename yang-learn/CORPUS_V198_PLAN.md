# Corpus v198 plan — DEPTH tranche 195 (IV + SR/TE, /native/interface/Tunnel/ospfv3 only)

Status: written 2026-12-10 BEFORE any v198 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v196 took the 40
interface-native Tunnel GO classes (IV/SR/TE) and v197 their RS
profiles. This tranche takes the FIRST of the protocol subtrees
v196 deferred: **ospfv3 under Tunnel only**, mirroring v188's
ospfv3-under-Port-channel tranche (itself mirroring v180/v166)
with the list type changed. RS over these classes is deferred to
v199 (the v196→v197 pattern). This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots.

Baseline (counted on disk 2026-12-10, manifest accounting):
train 168,847 / dev 9,616 / holdouts 29,893; coverage strict
75,168 raw / 39,775 normalized (97.6% of the 77,026 goal).

## 1. Probe basis (reused from CORPUS_V196_PLAN.md §1, 2026-12-10, plus a v198 derivation confirmation)

The Tunnel slice of the /native/interface tree held 311
transp-distinct candidates. Probe (v196, unqualified-`interface`
encoding): **230 GO / 81 NO-GO / 0 PRE_EXCLUDED**. GO by subtree
included **ospfv3 103**; the 190 protocol-subtree GO classes
(ospfv3 103, isis 41, ip 35, ipv6 11) were DEFERRED, not NO-GO.
v196 built the 40 interface-native classes; v197 their RS
profiles.

**Scope of this tranche: the 103 ospfv3-under-Tunnel GO
classes.** No fresh yangson probe is run: the v196 probe results
are reused as the arbitration basis, exactly as v188 reused the
v186 GO supply for ospfv3-under-Port-channel and v180 reused the
v178 GO supply for ospfv3-under-Dialer. The class derivation in
gen_corpus_v198.py (same filter as the probe: range/enumeration,
no must/when, no union, leaf's defining module in the scoped
library, transp-distinct, minus NO_GO, subtree == ospfv3) was run
pre-generation as a confirmation count on 2026-12-10
(derive_v198.py + derive_out.txt in hidden_files/v198probe/:
an in-memory transformation of the v196 generator — NO_GO
replaced by the four Tunnel ospfv3 entries, the deferred-subtree
filter replaced by the ospfv3 scope filter) and derived
**exactly 103 classes (99 range / 4 enumeration),
0 PRE_EXCLUDED** — matching the probe and the v106/v188 ospfv3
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
generator's NO_GO set is exactly those four Tunnel ospfv3
entries of gen_corpus_v196.py (the scope filter keeps ospfv3
only, so no other NO_GO entry can bind). The isis / ip / ipv6
protocol-subtree GO classes (87) stay deferred. Scoped library
UNMODIFIED (B1 stands).

## 2. Reservations (holdout first)

Interface list key is the interface name, whose schema type is
**uint32 range 0..2147483647** (v196 §2). Train contexts: Tunnel
names **1, 2, 3** (VARIANT_CTXS rotation, the v196 pattern;
pid/ip dummy fields carried for non-name list keys). Holdout
context: name **24** ONLY — never in any train record (asserted
in-generator by the `"name": 24` marker check), with holdout IP
10.198.0.1 (new for v198; the v196 10.196.0.1 pool is not
reused) and the disjoint holdout value pools of the
_values_for derivation. The `_dummy_for` integer-name rule of
v196 (context integer name for the `name` list key) carries over
unchanged. Holdout is generated BEFORE the train parts; zero
prompt overlap with any prior file is gated in-generator and
independently verified. Reserved holdout pools (20,220
reserved-list interface facts, 2,300 reserved-hash non-interface
facts) stay holdout-only and are NOT used here — reservations
are fresh names/values only. Note: the interface NAME values
(1/2/3) coincide with the v178–v197 tranches' names, but every
prompt carries the Tunnel list key and full Tunnel/ospfv3 path,
so no prompt can collide with a v93–v197 record (gated by the
dedupe check against every earlier file, as always).

## 3. Generation (the v188 method, unchanged)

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
- Splits: per-part dev quota 26 (the v188 pattern). Prompt
  dedupe against every earlier split/part/holdout, gated
  in-generator; every batch independently verified by fresh
  checker code (verify_v198_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v198.py` (adapted from gen_corpus_v188.py;
disclosed adaptations: scope Port-channel → Tunnel (list key
uint32 1..512 → uint32 0..2147483647 in the reservation text),
version v188 → v198 throughout, probe references v186 → v196
(the whole-tree Tunnel probe, reused as the arbitration basis),
part names iv_portchannelospf/srte_portchannelospf →
iv_tunnelospf/srte_tunnelospf, holdout IP 10.188.0.1 →
10.198.0.1, finalize base-file set extended with the
v188–v197 additions, RS deferral v189 → v199, tranche 185 →
195, coverage dir v188cov → v198cov). The adapted generator is
diffed against gen_corpus_v188.py (normalizing the renamed
tokens) before any generation; the only differences are the
intended version/scope/count changes above.
Verifiers: `verify_v198_common.py`, `verify_v198_holdout.py`,
`verify_v198_iv.py`, `verify_v198_srte.py` (adapted from the
v188 verifiers, same token changes; part names updated).

Corpus v1–v197 files are FROZEN. All v198 work lands as new
files: `gen_corpus_v198.py`, `corpus/parts_v198/`,
`corpus/instances_v198/`, `corpus/train_v198_additions.jsonl`,
`corpus/dev_v198_additions.jsonl`, `corpus/holdout_v198.jsonl`,
`corpus/BUILD_V198_LOG.md`, `corpus/manifest_v198_addendum.json`,
`verify_v198_*.py`.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP PM-only. The 81 Tunnel NO-GO classes
  of the v196 probe remain excluded (the four ospfv3 ones via
  NO_GO here; the rest are outside this tranche's scope).
  Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train.

## 5. After v198

RS profiles over the 103 classes' range leaves (v199), then the
remaining deferred Tunnel protocol subtrees (isis, then ip, then
ipv6 — 87 GO classes), the other non-reserved interface list
types (same method), cross-family compositions tranche 2+, or
the held B1 library extension. With v198 (+ v199 RS) the
ospfv3-under-Tunnel subtree deferred in v196 is built. Training
stays held until Avinash says run it in chat; v198 records land
in later snapshots.
