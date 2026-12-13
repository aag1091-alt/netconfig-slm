# Corpus v248 plan — DEPTH tranche 245 (IV + SR/TE, /native/interface/vmi, interface-native subtrees)

Status: written 2026-12-12 BEFORE any v248 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v247 completed the Serial tree
on the v246 probe map (nineteenth interface type complete) and named
the next frontier: the other remaining non-reserved single-level
interface list types (vmi, LISP, Multilink, Vif, overlay and smaller
types). The inventory check for this tranche (2026-12-12, wide load)
found vmi the largest of those (392 wide facts) and NOT one of the
twenty-nine reserved holdout lists (v21 plan §2, NO_TRAIN_LISTS21 in
gen_corpus_v21.py — re-verified 2026-12-12: vmi is not in the set;
the set is AppNav-Compress, AppNav-UnCompress, Async, BD-VIF, BDI,
Bundle, Embedded-Service-Engine, Ethernet, Ethernet-Internal,
FiveGigabitEthernet, GMPLS, Group-Async, HSR-ring, HundredGigE,
L2LISP, LORAWAN, MFR, PRP-channel, SM, Service-Engine,
TwentyFiveGigE, TwoGigabitEthernet, Virtual-PPP, Virtual-WPAN,
WPAN, Wlan-GigabitEthernet, nve, vasileft, vasiright).
vmi is a single-level list keyed by `name` whose subtree shape
matches the established v178 Dialer pattern exactly: a large
ospfv3 protocol subtree (103 GO classes, the same count as
Dialer's) over a small interface-native ground (6 GO classes).
This tranche therefore follows the v93/v178 pattern:
interface-native subtrees only, the ospfv3 GO classes DEFERRED to
their own later tranche via DEFERRED_SUBTREES below, RS profiles
deferred to v249 (the v178→v179 pattern).
vmi is NOT one of the twenty-nine reserved holdout lists, so no
reserved pool is touched; reservations below are fresh
names/values only, as in v93/v104/v114/v124/v134/v144/v154/v164/
v174/v176/v178/v186/v196/v206/v216/v226/v236/v242/v246.

Baseline (counted on disk 2026-12-12, manifest accounting):
train 189,393 / dev 11,554 / holdouts 36,173; coverage strict
75,189 raw / 39,775 normalized (97.6% of the 77,026 goal).

## 1. Yangson arbitration probe (run pre-generation, 2026-12-12)

Probe: `probe_v248.py` in the goal's hidden_files/v248probe/ — the
v246-style probe (unqualified-`interface` encoding) adapted only by
the list-type name (vmi), the version references and the output
directory; one valid + one bad instance per class, yangson
verdicts only, scoped library UNMODIFIED. Results
(probe_out.txt + probe_v248_result.json in
hidden_files/v248probe/):

- vmi slice: **113 candidates** (transp-distinct,
  range/enumeration, no must/when, no union, defining module in
  the scoped library), **0 PRE_EXCLUDED**.
- Arbitration: **109 GO / 4 NO-GO** (226 instances; drops 6 —
  verdict 4, node-mismatch 2).
- GO by subtree: ospfv3 103, backup 3, uplink-extension 3. Of
  the 109 GO classes (all range on the native ground; the
  ospfv3 set carries the enumerations), **68 are SR/TE-eligible
  — all of them in the deferred ospfv3 subtree**; the 6
  interface-native GO classes are all IV-only (the
  backup/interface and uplink-extension/interface leaves sit
  under a choice, the v178 Dialer shape exactly).
- NO-GO (4, all in the deferred ospfv3 subtree, recorded here
  and in the generator's NO_GO set for provenance):
  ospfv3/authentication-int-config/authentication-type/ipsec/spi,
  ospfv3/encryption-config/ipsec/spi,
  ospfv3/process-id/ipv4/area/instance,
  ospfv3/process-id/ipv6/area/instance.

**Scope of this tranche: the 6 interface-native GO classes**
(all range; all IV-only — no class is SR/TE-eligible, so the
SR/TE batch is empty by construction, the v178 precedent):

- `/native/interface/vmi/backup/interface/CEM-ACR` — uint8 0..255
- `/native/interface/vmi/backup/interface/Loopback` — uint32 0..2147483647
- `/native/interface/vmi/backup/interface/MFR` — uint32 0..2147483647
- `/native/interface/vmi/uplink-extension/interface/CEM-ACR` — uint8 0..255
- `/native/interface/vmi/uplink-extension/interface/Loopback` — uint32 0..2147483647
- `/native/interface/vmi/uplink-extension/interface/MFR` — uint32 0..2147483647

The 103 ospfv3 GO classes are DEFERRED to their own later
tranche (the v93 pattern, via DEFERRED_SUBTREES). The 4 NO-GO
classes are excluded at plan time in the generator (NO_GO set).
Scoped library UNMODIFIED (B1 stands). Note, disclosed: the many
vmi subtrees whose classes never reached the probe (storm-control,
ppp, standby and the rest, and the direct leaves such as mtu) are
absent because their leaves fail the candidate filter or their
defining modules are not in the scoped yangson library, the same
B1-class limitation as before; they are not arbitrable on the
current map.

## 2. Reservations (holdout first)

Interface list key is the interface name, whose schema type is
**uint32 range 1..2147483647** (re-verified 2026-12-12:
/native/interface/vmi/name — the v178 integer-name pattern).
Train contexts: vmi names **1, 2, 3** (VARIANT_CTXS rotation;
pid/ip dummy fields carried for non-name list keys). Holdout
context: name **24** ONLY — never in any train record (asserted
in-generator by the `"name": 24` marker check), with holdout IP
10.248.0.1 (new for v248; the v246 10.246.0.1 pool is not reused)
and the disjoint holdout value pools of the _values_for
derivation. Holdout is generated BEFORE the train parts; zero
prompt overlap with any prior file is gated in-generator and
independently verified.
Reserved holdout pools (20,220 reserved-list interface facts,
2,300 reserved-hash non-interface facts) stay holdout-only and
are NOT used here — reservations are fresh names/values only.
Note: the interface NAME values (1/2/3 etc.) coincide with the
v93–v245 integer-named tranches' names, but every prompt carries
the vmi list key and full vmi path, so no prompt can collide
with a v93–v247 record (gated by the dedupe check against every
earlier file, as always).

## 3. Generation (the v178/v246 method, unchanged)

- IV over all 6 in-scope classes (train: per class the
  _iv_cases_train rotation over 2 contexts; holdout: holdout
  pools, 1 bad + 1 valid).
- SR/TE over the 0 eligible classes only: the SR/TE batch is
  empty by construction (v178 precedent); the part file is
  still produced (empty) so finalize's part set is complete.
- Verdicts ONLY from yangson against the scoped library; intended
  labels yangson disagrees with are DROPPED, never relabeled.
  SR/TE additionally apply-checked (v4 transparent applier).

Batch order:

0. This plan (commit before generating).
1. **Holdout-v248** — IV from the 6 in-scope classes only,
   split `held_out_v248`, zero prompt overlap against every
   v1–v247 file, gated in-generator.
2. **IV vmi** — part `iv_vmi`.
3. **SR/TE vmi** — part `srte_vmi` (empty by construction).
4. **Finalize** — additions assembly, manifest_v248_addendum
   with strict coverage before/after, BUILD_V248_LOG
   completion, git freeze check on v1–v247 files.

Split quota: interface IV/SR/TE tranches use the whole-group
quota of the v93 lineage (train/dev split by group; a small
class set can land whole groups in dev — the v244 disclosed
outcome); carried unchanged.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V248_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

Generator: `gen_corpus_v248.py` (adapted from gen_corpus_v246.py;
disclosed adaptations: scope Serial/all-subtrees → vmi/
interface-native subtrees, version v246 → v248 throughout,
NO_GO replaced with the 4 v248-probe vmi NO-GO classes,
DEFERRED_SUBTREES () → ("ospfv3", "isis", "ip", "ipv6"),
class-count assertions 28/20 → 6/0, part names
iv_serial/srte_serial → iv_vmi/srte_vmi, string interface names
1/0/1..1/0/24 → integer names 1..24 with the `"name": 24`
holdout marker (the v178 integer-name pattern; the generator's
_dummy_for integer-name branch now fires), holdout IP
10.246.0.1 → 10.248.0.1, finalize base-file set extended through
v247, coverage dir v246cov → v248cov, tranche 243 → 245, RS
deferral v247 → v249, and the finalize blocker text updated for
the v248 probe (113 candidates, 109 GO / 4 NO-GO, 103 ospfv3 GO
deferred)).
The adapted generator is diffed against gen_corpus_v246.py
(normalizing the renamed tokens) before any generation; the
only differences are the intended version/scope/profile changes
above.
Verifiers: `verify_v248_common.py`, `verify_v248_holdout.py`,
`verify_v248_iv.py`, `verify_v248_srte.py` (adapted from the
v246 verifiers, same token changes; part names updated).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for the modules/classes
  documented in v61/v65/v72/v76/v78/v80/v84/v86/v88/v90/v92/v93
  and the 4 NO-GO vmi classes of the v248 probe. Library
  unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST** (v235): Port-channel-subinterface ground
  stays blocked under the chain-only method, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v248

With v248 the vmi interface-native ground has IV depth (SR/TE
empty by construction — no eligible class); RS profiles over
the 6 native classes follow in v249, then the deferred vmi
ospfv3 subtree (103 GO classes, 68 SR/TE-eligible) gets its own
IV/SR/TE tranche and RS tranche. What remains after vmi: the
other remaining non-reserved single-level interface list types
(LISP, Multilink, Vif, overlay and smaller types, same method),
cross-family compositions, or a planned companion-state
methodology extension for the Port-channel-subinterface ground.
This tranche launches NO training; v248 records land in later
snapshots.
