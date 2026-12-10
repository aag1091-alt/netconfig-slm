# Corpus v196 plan — DEPTH tranche 193 (IV + SR/TE, /native/interface/Tunnel, interface-native subtrees)

Status: written 2026-12-10 BEFORE any v196 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v195 completed the ipv6-under-
Port-channel RS profiles — with it the Port-channel tree, the
twelfth interface type, is mined out on the current probe map. This
tranche continues the frontier the v195 log named next: **the
remaining non-reserved interface list types**, continuing with
Tunnel — the largest remaining non-reserved list type (1,729 wide
facts) and NOT one of the twenty-nine reserved holdout lists (v21
plan §2). This tranche follows the v93/v186 pattern — **the
interface-native subtrees only**, with the protocol subtrees
(ospfv3 / isis / ip / ipv6) deferred to their own later tranches.
RS over the in-scope classes is deferred to v197 (the v186→v187
pattern). Tunnel is NOT one of the twenty-nine reserved holdout
lists, so no reserved pool is touched; reservations below are
fresh names/values only, as in v93/v104/v114/v124/v134/v144/v154/
v164/v174/v176/v178/v186.

Baseline (counted on disk 2026-12-10, manifest accounting):
train 168,119 / dev 9,534 / holdouts 29,665; coverage strict
75,168 raw / 39,775 normalized (97.6% of the 77,026 goal).

## 1. Yangson arbitration probe (run pre-generation, 2026-12-10)

Probe: `probe_v196.py` in the goal's hidden_files/v196probe/ — the
v186-style probe (unqualified-`interface` encoding) adapted only by
the list-type name (Tunnel), the version references and the output
directory; one valid + one bad instance per class, yangson
verdicts only, scoped library UNMODIFIED. Results (probe_out.txt +
probe_v196_result.json in hidden_files/v196probe/):

- Tunnel slice: **311 candidates** (transp-distinct, range/
  enumeration, no must/when, no union, defining module in the
  scoped library), **0 PRE_EXCLUDED**.
- Arbitration: **230 GO / 81 NO-GO** (622 instances).
- GO by subtree: ospfv3 103, isis 41, ip 35, ipv6 11, tunnel 20,
  cts 4, mpls 4, backup 3, lisp 3, uplink-extension 3, crypto 2,
  nhrp 1.
- NO-GO by subtree: tunnel 35, ipv6 14, isis 13, ip 10, ospfv3 4,
  cts 2, mpls 2, clns 1. (The 35 tunnel-subtree NO-GO classes are
  tunnel/key plus the 34 tunnel/mpls/traffic-eng classes, whose
  minimal chain states yangson rejects at a node other than the
  target leaf — kept 0 or 1 of 2 probe cases each.)

**Scope of this tranche: the 40 interface-native GO classes**
(36 range / 4 enumeration; **16 SR/TE-eligible** after the
generator rule excluding key-target, choice/case-ancestor and
single-member-enumeration classes — the one single-member
enumeration, cts/sgt {inline}, and the 21 choice-ancestor classes
(backup/interface, tunnel/protection, tunnel/raw-packet-interface-
config, tunnel/udlr-config, uplink-extension/interface interface-
name leaves) and the 2 key-target classes (cts sgt-map vlanid/id,
mpls traffic-eng backup-path Tunnel/name) keep IV depth only, the
v93/v186 precedent).

**Deferred, not NO-GO: the 190 protocol-subtree GO classes**
(ospfv3 103, isis 41, ip 35, ipv6 11) — they arbitrate, but they
are protocol-family ground under an interface key and are left
for their own future tranches (the v93/v186 pattern; the
generator excludes them via DEFERRED_SUBTREES). The 81 NO-GO
classes are excluded at plan time in the generator (NO_GO set).
Scoped library UNMODIFIED (B1 stands). Note, disclosed: the many
Tunnel subtrees whose classes never reached the probe
(storm-control, standby, access-session, arp, bfd, dampening and
others — transp-distinct candidates before the scoped-module
filter numbered 813) are absent because their leaves' defining
modules are not in the scoped yangson library, the same B1-class
limitation as before; they are not arbitrable on the current map.

## 2. Reservations (holdout first)

Interface list key is the interface name, whose schema type is
**uint32 range 0..2147483647** — integer names fit Tunnel's key
type (the v178/v186 pattern). Train contexts: Tunnel names
**1, 2, 3** (VARIANT_CTXS rotation; pid/ip dummy fields carried
for non-name list keys). Holdout context: name **24** ONLY —
never in any train record (asserted in-generator by the
`"name": 24` marker check), with holdout IP 10.196.0.1 (new for
v196; the v186 10.186.0.1 pool is not reused) and the disjoint
holdout value pools of the _values_for derivation. The
`_dummy_for` integer-name rule of v178/v186 (context integer
name for the `name` list key) carries over unchanged. Holdout is
generated BEFORE the train parts; zero prompt overlap with any
prior file is gated in-generator and independently verified.
Reserved holdout pools (20,220 reserved-list interface facts,
2,300 reserved-hash non-interface facts) stay holdout-only and
are NOT used here — reservations are fresh names/values only.
Note: the interface NAME values (1/2/3) coincide with the
v178–v195 tranches' names, but every prompt carries the Tunnel
list key and full Tunnel path, so no prompt can collide with a
v93–v195 record (gated by the dedupe check against every earlier
file, as always).

## 3. Generation (the v186 method, unchanged)

- IV over all 40 in-scope classes (train: per class the
  _iv_cases_train rotation over 2 contexts; holdout: holdout
  pools, 1 bad + 1 valid).
- SR/TE over the 16 eligible classes only: op rotation
  set/add/unset by class index, 4 variants per class; holdout 1
  scenario per class. SR/TE states use the corrected
  unqualified-interface encoding throughout (build_state _qkey).
- Verdicts ONLY from yangson against the scoped library; intended
  labels yangson disagrees with are DROPPED, never relabeled.
  SR/TE additionally apply-checked (v4 transparent applier).
- Splits: per-part dev quota 26 (the v186 pattern). Prompt
  dedupe against every earlier split/part/holdout, gated
  in-generator; every batch independently verified by fresh
  checker code (verify_v196_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v196.py` (adapted from gen_corpus_v186.py;
disclosed adaptations: scope Port-channel → Tunnel
interface-native subtrees, NO_GO set replaced with the 81
v196-probe Tunnel NO-GO classes, class-count assertions
106/71 → 40/16, part names iv_portchannel/srte_portchannel →
iv_tunnel/srte_tunnel, holdout IP 10.186.0.1 → 10.196.0.1,
finalize base-file set extended through v195, probe references
v186 → v196, RS deferral v187 → v197, tranche 183 → 193). The
adapted generator is diffed against gen_corpus_v186.py
(normalizing the renamed tokens) before any generation; the only
differences are the intended version/scope/count changes above.
Verifiers: `verify_v196_common.py`, `verify_v196_holdout.py`,
`verify_v196_iv.py`, `verify_v196_srte.py` (adapted from the
v186 verifiers, same token changes; the holdout verifier's
key-type text updated to Tunnel's uint32 0..2147483647).

Corpus v1–v195 files are FROZEN. All v196 work lands as new
files: `gen_corpus_v196.py`, `corpus/parts_v196/`,
`corpus/instances_v196/`, `corpus/train_v196_additions.jsonl`,
`corpus/dev_v196_additions.jsonl`, `corpus/holdout_v196.jsonl`,
`corpus/BUILD_V196_LOG.md`, `corpus/manifest_v196_addendum.json`,
`verify_v196_*.py`.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for the modules/classes
  documented in v61/v65/v72/v76/v78/v80/v84/v86/v88/v90/v92/v93/
  v104/v174/v176/v178/v186 and the 81 NO-GO Tunnel classes of §1.
  Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v196

With v196 the Tunnel interface-native subtrees have IV/SR/TE
depth over the v196 probe map (40 GO classes). RS profiles over
these classes follow in v197. What remains after that: the
deferred Tunnel protocol subtrees (ospfv3 first, then
isis/ip/ipv6 — 190 GO classes), the other non-reserved interface
list types (same method), cross-family compositions tranche 2+,
or the held B1 library extension. Training stays held until
Avinash says run it in chat; v196 records land in later
snapshots.
