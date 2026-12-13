# Corpus v252 plan — DEPTH tranche 249 (IV + SR/TE, /native/interface/LISP, interface-native subtrees)

Status: written 2026-12-12 BEFORE any v252 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v251 completed the vmi tree
on the v248 probe map (twentieth interface type complete) and named
the next frontier: the other remaining non-reserved single-level
interface list types (LISP, Multilink, Vif, overlay and smaller
types). The inventory check for this tranche (2026-12-12, wide load)
found LISP the largest of those single-level types (846 wide facts;
the larger ATM-subinterface / Serial-subinterface / LISP-subinterface
counts are nested two-level subinterface types, not single-level
lists, and are not in this frontier order) and NOT one of the
twenty-nine reserved holdout lists (v21 plan §2, NO_TRAIN_LISTS21 in
gen_corpus_v21.py — re-verified 2026-12-12: LISP is not in the set;
the set is AppNav-Compress, AppNav-UnCompress, Async, BD-VIF, BDI,
Bundle, Embedded-Service-Engine, Ethernet, Ethernet-Internal,
FiveGigabitEthernet, GMPLS, Group-Async, HSR-ring, HundredGigE,
L2LISP, LORAWAN, MFR, PRP-channel, SM, Service-Engine,
TwentyFiveGigE, TwoGigabitEthernet, Virtual-PPP, Virtual-WPAN,
WPAN, Wlan-GigabitEthernet, nve, vasileft, vasiright — note L2LISP
is reserved, LISP is a distinct list and is not).
LISP is a single-level list keyed by `name` whose subtree shape
matches the established v178 Dialer / v248 vmi pattern: a large
isis protocol subtree (42 GO classes) over a small interface-native
ground (11 GO classes). This tranche therefore follows the
v93/v178/v248 pattern: interface-native subtrees only, the isis
and ipv6 GO classes DEFERRED to their own later tranches via
DEFERRED_SUBTREES below, RS profiles deferred to v253
(the v248→v249 pattern).
LISP is NOT one of the twenty-nine reserved holdout lists, so no
reserved pool is touched; reservations below are fresh
names/values only, as in v93/v104/v114/v124/v134/v144/v154/v164/
v174/v176/v178/v186/v196/v206/v216/v226/v236/v242/v246/v248.

Baseline (counted on disk 2026-12-12, manifest accounting):
train 191,444 / dev 11,684 / holdouts 36,757; coverage strict
75,189 raw / 39,775 normalized (97.6% of the 77,026 goal).

## 1. Yangson arbitration probe (run pre-generation, 2026-12-12)

Probe: `probe_v252.py` in the goal's hidden_files/v252probe/ — the
v248-style probe (unqualified-`interface` encoding) adapted only by
the list-type name (LISP), the version references and the output
directory; one valid + one bad instance per class, yangson
verdicts only, scoped library UNMODIFIED. Results
(probe_out.txt + probe_v252_result.json in
hidden_files/v252probe/):

- LISP slice: **78 candidates** (transp-distinct,
  range/enumeration, no must/when, no union, defining module in
  the scoped library), **0 PRE_EXCLUDED**.
- Arbitration: **56 GO / 22 NO-GO** (156 instances; drops 38 —
  verdict 20, node-mismatch 11, class 7).
- GO by subtree: isis 42, backup 3, cts 3, ipv6 3,
  uplink-extension 3, crypto 2. Of the 56 GO classes (range and
  enumeration), **31 are SR/TE-eligible** overall and 25 are not;
  in the interface-native scope below, 4 are SR/TE-eligible and
  7 are IV-only.
- NO-GO (22): clns/mtu; cts/role-based/sgt-cache;
  ipv6/nd/ns-interval, ipv6/nd/reachable-time,
  ipv6/nd/router-preference; and 17 isis classes
  (authentication-lan mode/levels + send-only, ipv6/metric
  levels, lsp-interval, the 6 metric-fallback anomaly classes,
  metric levels, password-lan encrypt + levels,
  prefix-attributes levels, tag, te-metric levels + value).

**Scope of this tranche: the 11 interface-native GO classes**
(9 range / 2 enumeration; 4 SR/TE-eligible):

- `/native/interface/LISP/backup/interface/CEM-ACR` — uint8 0..255
- `/native/interface/LISP/backup/interface/Loopback` — uint32 0..2147483647
- `/native/interface/LISP/backup/interface/MFR` — uint32 0..2147483647
- `/native/interface/LISP/crypto/ipsec/df-bit` — enumeration {clear, copy, set}
- `/native/interface/LISP/crypto/ipsec/fragmentation` — enumeration {after-encryption, before-encryption}
- `/native/interface/LISP/cts/role-based/sgt-map/sgt` — uint16 2..65519
- `/native/interface/LISP/cts/role-based/sgt-map/vlanid/id` — uint16 1..4094
- `/native/interface/LISP/cts/role-based/sgt-map/vlanid/sgt` — uint16 2..65521
- `/native/interface/LISP/uplink-extension/interface/CEM-ACR` — uint8 0..255
- `/native/interface/LISP/uplink-extension/interface/Loopback` — uint32 0..2147483647
- `/native/interface/LISP/uplink-extension/interface/MFR` — uint32 0..2147483647

The 42 isis GO classes and the 3 ipv6 GO classes are DEFERRED to
their own later tranches (the v93 pattern, via DEFERRED_SUBTREES).
The 22 NO-GO classes are excluded at plan time in the generator
(NO_GO set). Scoped library UNMODIFIED (B1 stands). Note,
disclosed: the many LISP subtrees whose classes never reached the
probe (storm-control, ppp, standby and the rest, and the direct
leaves such as mtu) are absent because their leaves fail the
candidate filter or their defining modules are not in the scoped
yangson library, the same B1-class limitation as before; they are
not arbitrable on the current map. (The direct leaves mtu/delay
etc. are range leaves but carry no candidate entry on this probe
map — they were not among the 78 transp-distinct candidates in
the scoped modules, exactly as in prior tranches.)

## 2. Reservations (holdout first)

Interface list key is the interface name, whose schema type is
**uint16 range 0..65520** (re-verified 2026-12-12:
/native/interface/LISP/name — the v178 integer-name pattern).
Train contexts: LISP names **1, 2, 3** (VARIANT_CTXS rotation;
pid/ip dummy fields carried for non-name list keys). Holdout
context: name **24** ONLY — never in any train record (asserted
in-generator by the `"name": 24` marker check), with holdout IP
10.252.0.1 (new for v252; the v248 10.248.0.1 pool is not reused)
and the disjoint holdout value pools of the _values_for
derivation. Holdout is generated BEFORE the train parts; zero
prompt overlap with any prior file is gated in-generator and
independently verified.
Reserved holdout pools (20,220 reserved-list interface facts,
2,300 reserved-hash non-interface facts) stay holdout-only and
are NOT used here — reservations are fresh names/values only.
Note: the interface NAME values (1/2/3 etc.) coincide with the
v178/v226/v248 integer-named tranches' names, but every prompt
carries the LISP list key and full LISP path, so no prompt can
collide with a v93–v251 record (gated by the dedupe check against
every earlier file, as always).

## 3. Generation (the v178/v248 method, unchanged)

- IV over all 11 in-scope classes (train: per class the
  _iv_cases_train rotation over 2 contexts; holdout: holdout
  pools, 1 bad + 1 valid).
- SR/TE over the 4 eligible classes only: op rotation
  set/add/unset by class index, 4 variants per class; holdout 1
  scenario per class.
- Verdicts ONLY from yangson against the scoped library; intended
  labels yangson disagrees with are DROPPED, never relabeled.
  SR/TE additionally apply-checked (v4 transparent applier).

Batch order:

0. This plan (commit before generating).
1. **Holdout-v252** — IV + SR/TE from the in-scope classes only,
   split `held_out_v252`, zero prompt overlap against every
   v1–v251 file, gated in-generator.
2. **IV LISP** — part `iv_lisp`.
3. **SR/TE LISP** — part `srte_lisp`.
4. **Finalize** — additions assembly, manifest_v252_addendum
   with strict coverage before/after, BUILD_V252_LOG
   completion, git freeze check on v1–v251 files.

Split quota: interface IV/SR/TE tranches use the whole-group
quota of the v93 lineage (train/dev split by group; a small
class set can land whole groups in dev — the v244 disclosed
outcome); carried unchanged.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V252_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

Generator: `gen_corpus_v252.py` (adapted from gen_corpus_v248.py;
disclosed adaptations: scope vmi/interface-native → LISP/
interface-native, version v248 → v252 throughout, NO_GO replaced
with the 22 v252-probe LISP NO-GO classes, class-count assertions
6/0 → 11/4, part names iv_vmi/srte_vmi → iv_lisp/srte_lisp,
holdout IP 10.248.0.1 → 10.252.0.1, finalize base-file set
extended through v251, coverage dir v248cov → v252cov, tranche
245 → 249, RS deferral v249 → v253, key-type texts updated to
LISP's uint16 0..65520 name, and denominator_normalized set to
68250, the v250/v251 manifest value (v248 carried a drifted
68248)).
The adapted generator is diffed against gen_corpus_v248.py
(normalizing the renamed tokens) before any generation; the
only differences are the intended version/scope/profile changes
above.
Verifiers: `verify_v252_common.py`, `verify_v252_holdout.py`,
`verify_v252_iv.py`, `verify_v252_srte.py` (adapted from the
v248 verifiers, same token changes; part names updated).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson
  library → PM-only. The same absence holds for the
  modules/classes documented in v61/v65/v72/v76/v78/v80/v84/
  v86/v88/v90/v92/v93 and the 22 NO-GO classes of the v252
  probe. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST** (v235): Port-channel-subinterface ground
  stays blocked under the chain-only method, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v252

With v252 the LISP interface-native ground has IV/SR/TE depth;
RS profiles over the in-scope range classes follow in v253,
then the deferred LISP isis subtree (42 GO classes) and ipv6
subtree (3 GO classes) get their own IV/SR/TE + RS tranches.
What remains after LISP: the other remaining non-reserved
single-level interface list types (Multilink, Vif, overlay and
smaller types, same method), cross-family compositions, or a
planned companion-state methodology extension for the
Port-channel-subinterface ground. This tranche launches NO
training; v252 records land in later snapshots.
