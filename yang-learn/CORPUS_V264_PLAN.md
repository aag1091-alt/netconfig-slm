# Corpus v264 plan — DEPTH tranche 261 (IV + SR/TE, /native/interface/Vif, interface-native subtrees)

Status: written 2026-12-13 BEFORE any v264 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v263 completed the Multilink
tree on the v258 probe map (twenty-second interface type complete)
and named the next frontier: Vif, overlay and smaller remaining
non-reserved interface types. The inventory check for this tranche
(2026-12-13, wide load) found Vif the largest of those remaining
single-level types (804 wide facts; overlay 768) and NOT one of the
twenty-nine reserved holdout lists (v21 plan §2, NO_TRAIN_LISTS21
in gen_corpus_v21.py — re-verified 2026-12-13: Vif is not in the
set; the set is AppNav-Compress, AppNav-UnCompress, Async, BD-VIF,
BDI, Bundle, Embedded-Service-Engine, Ethernet, Ethernet-Internal,
FiveGigabitEthernet, GMPLS, Group-Async, HSR-ring, HundredGigE,
L2LISP, LORAWAN, MFR, PRP-channel, SM, Service-Engine,
TwentyFiveGigE, TwoGigabitEthernet, Virtual-PPP, Virtual-WPAN,
WPAN, Wlan-GigabitEthernet, nve, vasileft, vasiright).
Vif is a single-level list keyed by `name` whose subtree shape
matches the established v178 Dialer / v248 vmi / v258 Multilink
pattern exactly: protocol subtrees (ip 18 GO classes, ipv6 3 GO
classes) over a small interface-native ground (6 GO classes). This
tranche therefore follows the v93/v178/v248/v258 pattern:
interface-native subtrees only, the ip and ipv6 GO classes
DEFERRED to their own later tranches via DEFERRED_SUBTREES below,
RS profiles deferred to v265 (the v258→v259 pattern).
Vif is NOT one of the twenty-nine reserved holdout lists, so no
reserved pool is touched; reservations below are fresh names/values
only, as in v93/v104/v114/v124/v134/v144/v154/v164/v174/v176/
v178/v186/v196/v206/v216/v226/v236/v242/v246/v248/v252/v258.

Baseline (counted on disk 2026-12-13, manifest accounting):
train 194,173 / dev 12,118 / holdouts 37,735; coverage strict
75,189 raw / 39,775 normalized (97.6% of the 77,026 goal).

## 1. Yangson arbitration probe (run pre-generation, 2026-12-13)

Probe: `probe_v264.py` in the goal's hidden_files/v264probe/ —
the v258-style probe (unqualified-`interface` encoding) adapted
only by the list-type name (Vif), the version references and the
output directory; one valid + one bad instance per class, yangson
verdicts only, scoped library UNMODIFIED. Results (probe_out.txt
+ probe_v264_result.json in hidden_files/v264probe/; the probe was
run twice with identical results):

- Vif slice: **32 candidates** (transp-distinct, range/enumeration,
  no must/when, no union, defining module in the scoped library),
  **0 PRE_EXCLUDED**.
- Arbitration: **27 GO / 5 NO-GO** (64 instances; drops 8 —
  verdict 5, class 3).
- GO by subtree: backup 3, ip 18, ipv6 3, uplink-extension 3.
  Of the 27 GO classes (range and enumeration), **15 are
  SR/TE-eligible** overall (12 in the deferred ip subtree, 3 in
  the deferred ipv6 subtree) and 12 are not; in the
  interface-native scope below, 0 are SR/TE-eligible and 6 are
  IV-only.
- NO-GO (5): ip/igmp/filter, ip/igmp/max-groups/count,
  ipv6/nd/ns-interval, ipv6/nd/reachable-time,
  ipv6/nd/router-preference (all in the deferred ip/ipv6
  subtrees, recorded in the generator's NO_GO set for
  provenance).

**Scope of this tranche: the 6 interface-native GO classes**
(all range; all IV-only — no class is SR/TE-eligible, so the
SR/TE batch is empty by construction, the v178/v248/v258
precedent):

- `/native/interface/Vif/backup/interface/CEM-ACR` — uint8 0..255
- `/native/interface/Vif/backup/interface/Loopback` — uint32 0..2147483647
- `/native/interface/Vif/backup/interface/MFR` — uint32 0..2147483647
- `/native/interface/Vif/uplink-extension/interface/CEM-ACR` — uint8 0..255
- `/native/interface/Vif/uplink-extension/interface/Loopback` — uint32 0..2147483647
- `/native/interface/Vif/uplink-extension/interface/MFR` — uint32 0..2147483647

The 18 ip GO classes and the 3 ipv6 GO classes are DEFERRED to
their own later tranches (the v93 pattern, via
DEFERRED_SUBTREES). The 5 NO-GO classes are excluded at plan
time in the generator (NO_GO set). Scoped library UNMODIFIED
(B1 stands). Note, disclosed: the many Vif subtrees whose
classes never reached the probe (storm-control, ppp, standby
and the rest, and the direct leaves such as mtu) are absent
because their leaves fail the candidate filter or their
defining modules are not in the scoped yangson library, the
same B1-class limitation as before; they are not arbitrable on
the current map. (The direct leaves mtu/delay etc. are range
leaves but carry no candidate entry on this probe map — they
were not among the 32 transp-distinct candidates in the scoped
modules, exactly as in prior tranches.)

## 2. Reservations (holdout first)

Interface list key is the interface name, whose schema type is
**uint32 range 1..2147483647** (re-verified 2026-12-13:
/native/interface/Vif/name — the v178/v248/v258 integer-name
pattern). Train contexts: Vif names **1, 2, 3** (VARIANT_CTXS
rotation; pid/ip dummy fields carried for non-name list keys).
Holdout context: name **24** ONLY — never in any train record
(asserted in-generator by the `"name": 24` marker check), with
holdout IP 10.99.64.1 (new for v264; the version-based
10.<v>.0.1 pool cannot extend past 255, so the v256/v258
10.99.x pattern is followed) and the disjoint holdout value
pools of the _values_for derivation. Holdout is generated
BEFORE the train parts; zero prompt overlap with any prior file
is gated in-generator and independently verified.
Reserved holdout pools (20,220 reserved-list interface facts,
2,300 reserved-hash non-interface facts) stay holdout-only and
are NOT used here — reservations are fresh names/values only.
Note: the interface NAME values (1/2/3 etc.) coincide with the
v178/v226/v248/v252/v258 integer-named tranches' names, but
every prompt carries the Vif list key and full Vif path, so no
prompt can collide with a v93–v263 record (gated by the dedupe
check against every earlier file, as always).

## 3. Generation (the v178/v248/v258 method, unchanged)

- IV over all 6 in-scope classes (train: per class the
  _iv_cases_train rotation over 2 contexts; holdout: holdout
  pools, 1 bad + 1 valid).
- SR/TE over the 0 eligible classes only: the SR/TE batch is
  empty by construction (v178/v248/v258 precedent); the part
  file is still produced (empty) so finalize's part set is
  complete.
- Verdicts ONLY from yangson against the scoped library;
  intended labels yangson disagrees with are DROPPED, never
  relabeled. SR/TE additionally apply-checked (v4 transparent
  applier).

Batch order:

0. This plan (commit before generating).
1. **Holdout-v264** — IV from the 6 in-scope classes only,
   split `held_out_v264`, zero prompt overlap against every
   v1–v263 file, gated in-generator.
2. **IV Vif** — part `iv_vif`.
3. **SR/TE Vif** — part `srte_vif` (empty by construction).
4. **Finalize** — additions assembly, manifest_v264_addendum
   with strict coverage before/after, BUILD_V264_LOG
   completion, git freeze check on v1–v263 files.

Split quota: interface IV/SR/TE tranches use the whole-group
quota of the v93 lineage (train/dev split by group; a small
class set can land whole groups in dev — the v244 disclosed
outcome); carried unchanged.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V264_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

Generator: `gen_corpus_v264.py` (adapted from gen_corpus_v258.py;
disclosed adaptations: scope Multilink → Vif, version v258 → v264
throughout, NO_GO replaced with the 5 v264-probe Vif NO-GO
classes, DEFERRED_SUBTREES unchanged (ospfv3/isis/ip/ipv6 — ip
and ipv6 are the real deferred subtrees here, ospfv3/isis do not
occur under Vif), class-count assertions 6/0 unchanged, part
names iv_multilink/srte_multilink → iv_vif/srte_vif, holdout IP
10.99.58.1 → 10.99.64.1, finalize base-file set extended through
v263, coverage dir v258cov → v264cov, tranche 255 → 261, RS
deferral v259 → v265, and the finalize blocker text updated for
the v264 probe (32 candidates, 27 GO / 5 NO-GO, 21 ip/ipv6 GO
deferred)).
The adapted generator is diffed against gen_corpus_v258.py
(normalizing the renamed tokens) before any generation; the
only differences are the intended version/scope changes above.
Verifiers: `verify_v264_common.py`, `verify_v264_holdout.py`,
`verify_v264_iv.py`, `verify_v264_srte.py` (adapted from the
v258 verifiers, same token changes; part names updated).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson
  library → PM-only. The same absence holds for the
  modules/classes documented in v61/v65/v72/v76/v78/v80/v84/
  v86/v88/v90/v92/v93 and the 5 NO-GO classes of the v264
  probe. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST** (v235): Port-channel-subinterface ground
  stays blocked under the chain-only method, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v264

With v264 the Vif interface-native ground has IV depth
(SR/TE empty by construction — no eligible class); RS profiles
over the 6 native classes follow in v265, then the deferred
Vif ip subtree (18 GO classes, 12 SR/TE-eligible) and ipv6
subtree (3 GO classes) get their own IV/SR/TE + RS tranches.
What remains after Vif: the other remaining non-reserved
single-level interface list types (overlay and smaller types,
same method), cross-family compositions, or a planned
companion-state methodology extension for the
Port-channel-subinterface ground. This tranche launches NO
training; v264 records land in later snapshots.
