# Corpus v226 plan — DEPTH tranche 223 (IV + SR/TE, /native/interface/Loopback, interface-native subtrees)

Status: written 2026-12-11 BEFORE any v226 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v225 completed the
ipv6-under-Vlan RS profiles — with it all four deferred Vlan
protocol subtrees (ospfv3, isis, ip, ipv6) are mined out and the
Vlan map (the 15th interface type) is complete, and the v225 log
named the next frontier: **the remaining non-reserved interface
list types**. This tranche continues that frontier with Loopback —
the largest remaining non-reserved SINGLE-LEVEL list type (1,277
wide facts, measured 2026-12-11 from the wide load) and NOT one of
the twenty-nine reserved holdout lists (v21 plan §2,
NO_TRAIN_LISTS21 in gen_corpus_v21.py — re-verified 2026-12-11:
Loopback is not in the set). Port-channel-subinterface (1,654 wide
facts) remains deferred, not excluded: it is a nested two-level
list (/Port-channel-subinterface/Port-channel/...) whose chain
handling is not in the established generator, while Loopback is a
single-level list whose key and subtree shape match the
established v93/v186/v196/v206/v216 generator exactly (the v216
plan's tie-break, carried forward). This tranche follows the
v93/v186/v196/v206/v216 pattern — **the interface-native subtrees
only**, with the protocol subtrees (ospfv3 / isis / ip / ipv6)
deferred to their own later tranches. RS over the in-scope classes
is deferred to v227 (the v216→v217 pattern).
Loopback is NOT one of the twenty-nine reserved holdout lists, so
no reserved pool is touched; reservations below are fresh
names/values only, as in v93/v104/v114/v124/v134/v144/v154/v164/
v174/v176/v178/v186/v196/v206/v216.

Baseline (counted on disk 2026-12-11, manifest accounting):
train 182,047 / dev 10,728 / holdouts 33,855; coverage strict
75,182 raw / 39,775 normalized (97.6% of the 77,026 goal).

## 1. Yangson arbitration probe (run pre-generation, 2026-12-11)

Probe: `probe_v226.py` in the goal's hidden_files/v226probe/ — the
v216-style probe (unqualified-`interface` encoding) adapted only by
the list-type name (Loopback), the version references and the
output directory; one valid + one bad instance per class, yangson
verdicts only, scoped library UNMODIFIED. Results
(probe_out.txt + probe_v226_result.json in
hidden_files/v226probe/):

- Loopback slice: **201 candidates** (transp-distinct,
  range/enumeration, no must/when, no union, defining module in
  the scoped library), **0 PRE_EXCLUDED**.
- Arbitration: **168 GO / 33 NO-GO** (402 instances).
- GO by subtree: ospfv3 103, ip 35, ipv6 11, isis 4, mpls 4,
  backup 3, lisp 3, uplink-extension 3, crypto 2.
- NO-GO by subtree: ipv6 11, ip 7, isis 6, ospfv3 4, mpls 2,
  xconnect 2, clns 1.

**Scope of this tranche: the 15 interface-native GO classes**
(12 range / 3 enumeration; **8 SR/TE-eligible** after the
generator rule excluding key-target, choice/case-ancestor and
single-member-enumeration classes — the choice-ancestor classes
(backup/interface and uplink-extension/interface leaves, 6) and
the key-target class (mpls/traffic-eng/backup-path/Tunnel/name)
keep IV depth only, the v93/v186/v196/v206/v216 precedent).

**Deferred, not NO-GO: the 153 protocol-subtree GO classes**
(ospfv3 103, isis 4, ip 35, ipv6 11) — they arbitrate, but they
are protocol-family ground under an interface key and are left
for their own future tranches (the v93/v186/v196/v206/v216
pattern; the generator excludes them via DEFERRED_SUBTREES).
The 33 NO-GO classes are excluded at plan time in the generator
(NO_GO set). Scoped library UNMODIFIED (B1 stands). Note,
disclosed: the many Loopback subtrees whose classes never reached
the probe are absent because their leaves' defining modules are
not in the scoped yangson library, the same B1-class limitation
as before; they are not arbitrable on the current map.

## 2. Reservations (holdout first)

Interface list key is the interface name, whose schema type is
**uint32 range 0..2147483647** (re-verified from pyang wide facts
2026-12-11: /native/interface/Loopback/name, uint32
0..2147483647) — integer names fit Loopback's key type (the
v178/v186/v196/v206/v216 pattern). Train contexts: Loopback names
**1, 2, 3** (VARIANT_CTXS rotation; pid/ip dummy fields carried
for non-name list keys). Holdout context: name **24** ONLY —
never in any train record (asserted in-generator by the
`"name": 24` marker check), with holdout IP 10.226.0.1 (new for
v226; the v216 10.216.0.1 pool is not reused) and the disjoint
holdout value pools of the _values_for derivation. The
`_dummy_for` integer-name rule of v178/v186/v196/v206/v216
(context integer name for the `name` list key) carries over
unchanged. Holdout is generated BEFORE the train parts; zero
prompt overlap with any prior file is gated in-generator and
independently verified.
Reserved holdout pools (20,220 reserved-list interface facts,
2,300 reserved-hash non-interface facts) stay holdout-only and
are NOT used here — reservations are fresh names/values only.
Note: the interface NAME values (1/2/3) coincide with the
v178–v225 tranches' names, but every prompt carries the
Loopback list key and full Loopback path, so no
prompt can collide with a v93–v225 record (gated by the dedupe
check against every earlier file, as always).

## 3. Generation (the v216 method, unchanged)

- IV over all 15 in-scope classes (train: per class the
  _iv_cases_train rotation over 2 contexts; holdout: holdout
  pools, 1 bad + 1 valid).
- SR/TE over the 8 eligible classes only: op rotation
  set/add/unset by class index, 4 variants per class; holdout 1
  scenario per class. SR/TE states use the corrected
  unqualified-interface encoding throughout (build_state _qkey).
- Verdicts ONLY from yangson against the scoped library; intended
  labels yangson disagrees with are DROPPED, never relabeled.
  SR/TE additionally apply-checked (v4 transparent applier).
- Splits: per-part dev quota 26 (the v216 pattern). Prompt
  dedupe against every earlier split/part/holdout, gated
  in-generator; every batch independently verified by fresh
  checker code (verify_v226_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v226.py` (adapted from gen_corpus_v216.py;
disclosed adaptations: scope Vlan → Loopback
interface-native subtrees, NO_GO set replaced with the 33
v226-probe Loopback NO-GO classes, class-count assertions
94/59 → 15/8, part names iv_vlan/srte_vlan → iv_loopback/
srte_loopback, holdout IP 10.216.0.1 → 10.226.0.1, finalize
base-file set extended through v225, probe references v216 →
v226, RS deferral v217 → v227, tranche
213 → 223, key-type texts updated to Loopback's uint32
0..2147483647). The adapted generator is diffed against
gen_corpus_v216.py (normalizing the renamed tokens) before any
generation: only intended differences. Verifiers:
`verify_v226_common.py`, `verify_v226_holdout.py`,
`verify_v226_iv.py`, `verify_v226_srte.py` (adapted from the
v216 verifiers, same token changes; the holdout verifier's
key-type text updated to Loopback's uint32 0..2147483647).

Corpus v1–v225 files are FROZEN. All v226 work lands as new
files: `gen_corpus_v226.py`, `corpus/parts_v226/`,
`corpus/instances_v226/`, `corpus/train_v226_additions.jsonl`,
`corpus/dev_v226_additions.jsonl`, `corpus/holdout_v226.jsonl`,
`corpus/BUILD_V226_LOG.md`, `corpus/manifest_v226_addendum.json`,
`verify_v226_*.py`.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for the modules/classes
  documented in v61/v65/v72/v76/v78/v80/v84/v86/v88/v90/v92/v93/
  v104/v174/v176/v178/v186/v196/v206/v216 and the 33 NO-GO
  Loopback classes of §1. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v226

With v226 the Loopback interface-native subtrees have
IV/SR/TE depth over the v226 probe map (15 GO classes). RS
profiles over these classes follow in v227. What remains after
that: the deferred Loopback protocol subtrees (ospfv3
first, then isis/ip/ipv6 — 153 GO classes), the other
non-reserved interface list types (same method), cross-family
compositions tranche 2+, or the held B1 library extension.
Training stays held until Avinash says run it in chat; v226
records land in later snapshots.
