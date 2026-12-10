# Corpus v206 plan — DEPTH tranche 203 (IV + SR/TE, /native/interface/Virtual-Template, interface-native subtrees)

Status: written 2026-12-10 BEFORE any v206 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v205 completed the
ipv6-under-Tunnel RS profiles — with it all four deferred Tunnel
protocol subtrees (ospfv3, isis, ip, ipv6) are mined out, and the
v205 log named the next frontier: **the remaining non-reserved
interface list types**. This tranche continues that frontier with
Virtual-Template — the largest remaining non-reserved list type
(1,709 wide facts) and NOT one of the twenty-nine reserved holdout
lists (v21 plan §2, NO_TRAIN_LISTS21 in gen_corpus_v21.py —
re-verified 2026-12-10: Virtual-Template is not in the set). This
tranche follows the v93/v186/v196 pattern — **the interface-native
subtrees only**, with the protocol subtrees (ospfv3 / isis / ip /
ipv6) deferred to their own later tranches. RS over the in-scope
classes is deferred to v207 (the v196→v197 pattern).
Virtual-Template is NOT one of the twenty-nine reserved holdout
lists, so no reserved pool is touched; reservations below are
fresh names/values only, as in v93/v104/v114/v124/v134/v144/v154/
v164/v174/v176/v178/v186/v196.

Baseline (counted on disk 2026-12-10, manifest accounting):
train 172,559 / dev 9,936 / holdouts 31,005; coverage strict
75,175 raw / 39,775 normalized (97.6% of the 77,026 goal).

## 1. Yangson arbitration probe (run pre-generation, 2026-12-10)

Probe: `probe_v206.py` in the goal's hidden_files/v206probe/ — the
v196-style probe (unqualified-`interface` encoding) adapted only by
the list-type name (Virtual-Template), the version references and
the output directory; one valid + one bad instance per class,
yangson verdicts only, scoped library UNMODIFIED. Results
(probe_out.txt + probe_v206_result.json in
hidden_files/v206probe/):

- Virtual-Template slice: **327 candidates** (transp-distinct,
  range/enumeration, no must/when, no union, defining module in
  the scoped library), **0 PRE_EXCLUDED**.
- Arbitration: **226 GO / 101 NO-GO** (654 instances).
- GO by subtree: ospfv3 103, isis 42, ip 18, ipv6 3, plim 33,
  carrier-delay 6, backup 3, loopback 3, port-settings 3,
  uplink-extension 3, crypto 2, cts 2, lacp 2, pagp 2, eapol 1.
- NO-GO by subtree: tunnel 55, isis 17, ipv6 8, ip 7, ospfv3 4,
  pppoe-session 3, channel-protocol 1, clns 1, duplex 1, nhrp 1,
  port-settings 1, pppoe 1, pppoe-client 1. (The 55
  tunnel-subtree NO-GO classes are the Virtual-Template tunnel
  classes whose minimal chain states yangson rejects at a node
  other than the target leaf — kept 0 or 1 of 2 probe cases
  each.)

**Scope of this tranche: the 60 interface-native GO classes**
(39 range / 21 enumeration; **32 SR/TE-eligible** after the
generator rule excluding key-target, choice/case-ancestor and
single-member-enumeration classes — the three single-member
enumerations (cts/sgt, eapol/eth-type, plim qos cos-range
range-val) and the 25 choice-ancestor classes (backup/interface,
carrier-delay, loopback, plim qos precedence/exp,
port-settings/speed and uplink-extension/interface interface-name
leaves) keep IV depth only, the v93/v186/v196 precedent; no
in-scope class is key-target).

**Deferred, not NO-GO: the 166 protocol-subtree GO classes**
(ospfv3 103, isis 42, ip 18, ipv6 3) — they arbitrate, but they
are protocol-family ground under an interface key and are left
for their own future tranches (the v93/v186/v196 pattern; the
generator excludes them via DEFERRED_SUBTREES). The 101 NO-GO
classes are excluded at plan time in the generator (NO_GO set).
Scoped library UNMODIFIED (B1 stands). Note, disclosed: the many
Virtual-Template subtrees whose classes never reached the probe
are absent because their leaves' defining modules are not in the
scoped yangson library, the same B1-class limitation as before;
they are not arbitrable on the current map.

## 2. Reservations (holdout first)

Interface list key is the interface name, whose schema type is
**uint16 range 1..4095** (re-verified from pyang wide facts
2026-12-10: /native/interface/Virtual-Template/name, uint16
1..4095) — integer names fit Virtual-Template's key type (the
v178/v186/v196 pattern). Train contexts: Virtual-Template names
**1, 2, 3** (VARIANT_CTXS rotation; pid/ip dummy fields carried
for non-name list keys). Holdout context: name **24** ONLY —
never in any train record (asserted in-generator by the
`"name": 24` marker check), with holdout IP 10.206.0.1 (new for
v206; the v196 10.196.0.1 pool is not reused) and the disjoint
holdout value pools of the _values_for derivation. The
`_dummy_for` integer-name rule of v178/v186/v196 (context integer
name for the `name` list key) carries over unchanged. Holdout is
generated BEFORE the train parts; zero prompt overlap with any
prior file is gated in-generator and independently verified.
Reserved holdout pools (20,220 reserved-list interface facts,
2,300 reserved-hash non-interface facts) stay holdout-only and
are NOT used here — reservations are fresh names/values only.
Note: the interface NAME values (1/2/3) coincide with the
v178–v205 tranches' names, but every prompt carries the
Virtual-Template list key and full Virtual-Template path, so no
prompt can collide with a v93–v205 record (gated by the dedupe
check against every earlier file, as always).

## 3. Generation (the v196 method, unchanged)

- IV over all 60 in-scope classes (train: per class the
  _iv_cases_train rotation over 2 contexts; holdout: holdout
  pools, 1 bad + 1 valid).
- SR/TE over the 32 eligible classes only: op rotation
  set/add/unset by class index, 4 variants per class; holdout 1
  scenario per class. SR/TE states use the corrected
  unqualified-interface encoding throughout (build_state _qkey).
- Verdicts ONLY from yangson against the scoped library; intended
  labels yangson disagrees with are DROPPED, never relabeled.
  SR/TE additionally apply-checked (v4 transparent applier).
- Splits: per-part dev quota 26 (the v196 pattern). Prompt
  dedupe against every earlier split/part/holdout, gated
  in-generator; every batch independently verified by fresh
  checker code (verify_v206_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v206.py` (adapted from gen_corpus_v196.py;
disclosed adaptations: scope Tunnel → Virtual-Template
interface-native subtrees, NO_GO set replaced with the 101
v206-probe Virtual-Template NO-GO classes, class-count assertions
40/16 → 60/32, part names iv_tunnel/srte_tunnel →
iv_virtualtemplate/srte_virtualtemplate, holdout IP 10.196.0.1 →
10.206.0.1, finalize base-file set extended through v205, probe
references v196 → v206, RS deferral v197 → v207, tranche
193 → 203, key-type texts updated to Virtual-Template's uint16
1..4095). The adapted generator is diffed against
gen_corpus_v196.py (normalizing the renamed tokens) before any
generation; the only differences are the intended
version/scope/count changes above. Verifiers:
`verify_v206_common.py`, `verify_v206_holdout.py`,
`verify_v206_iv.py`, `verify_v206_srte.py` (adapted from the
v196 verifiers, same token changes; the holdout verifier's
key-type text updated to Virtual-Template's uint16 1..4095).

Corpus v1–v205 files are FROZEN. All v206 work lands as new
files: `gen_corpus_v206.py`, `corpus/parts_v206/`,
`corpus/instances_v206/`, `corpus/train_v206_additions.jsonl`,
`corpus/dev_v206_additions.jsonl`, `corpus/holdout_v206.jsonl`,
`corpus/BUILD_V206_LOG.md`, `corpus/manifest_v206_addendum.json`,
`verify_v206_*.py`.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for the modules/classes
  documented in v61/v65/v72/v76/v78/v80/v84/v86/v88/v90/v92/v93/
  v104/v174/v176/v178/v186/v196 and the 101 NO-GO
  Virtual-Template classes of §1. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v206

With v206 the Virtual-Template interface-native subtrees have
IV/SR/TE depth over the v206 probe map (60 GO classes). RS
profiles over these classes follow in v207. What remains after
that: the deferred Virtual-Template protocol subtrees (ospfv3
first, then isis/ip/ipv6 — 166 GO classes), the other
non-reserved interface list types (same method), cross-family
compositions tranche 2+, or the held B1 library extension.
Training stays held until Avinash says run it in chat; v206
records land in later snapshots.
