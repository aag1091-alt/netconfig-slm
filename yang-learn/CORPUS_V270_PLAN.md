# Corpus v270 plan — DEPTH tranche 267 (IV + SR/TE, /native/interface/CEM-ACR, all subtrees)

Status: written 2026-12-13 BEFORE any v270 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v269 completed the Vif tree on
the v264 probe map (twenty-third interface type complete) and named
the next frontier: overlay and smaller remaining non-reserved
interface types. This tranche's probe round (§1) found overlay,
pseudowire, ATM-ACR and CEM wholly NO-GO and
TwentyFiveGigabitEthernet empty on the scoped library, and CEM-ACR
the one remaining single-level type with arbitrable ground.
CEM-ACR is NOT one of the twenty-nine reserved holdout lists
(v21 plan §2, NO_TRAIN_LISTS21 in gen_corpus_v21.py — re-verified
2026-12-13: CEM-ACR is not in the set; the set is AppNav-Compress,
AppNav-UnCompress, Async, BD-VIF, BDI, Bundle,
Embedded-Service-Engine, Ethernet, Ethernet-Internal,
FiveGigabitEthernet, GMPLS, Group-Async, HSR-ring, HundredGigE,
L2LISP, LORAWAN, MFR, PRP-channel, SM, Service-Engine,
TwentyFiveGigE, TwoGigabitEthernet, Virtual-PPP, Virtual-WPAN,
WPAN, Wlan-GigabitEthernet, nve, vasileft, vasiright).
CEM-ACR is a single-level list keyed by `name` (uint8 0..255) whose
GO ground is its atm subtree (2 classes) and its pvc subtree
(22 classes). This tranche therefore follows the v174/v176/v246
all-subtrees pattern on the v93/v178/v264 generator lineage:
all 24 GO classes in scope in one IV/SR/TE tranche, RS profiles
deferred to v271 (the v258→v259 pattern).
CEM-ACR is NOT one of the twenty-nine reserved holdout lists, so no
reserved pool is touched; reservations below are fresh names/values
only, as in v93/v104/v114/v124/v134/v144/v154/v164/v174/v176/
v178/v186/v196/v206/v216/v226/v236/v242/v246/v248/v252/v258/v264.

Baseline (counted on disk 2026-12-13, manifest accounting):
train 195,401 / dev 12,327 / holdouts 38,179; coverage strict
75,189 raw / 39,775 normalized (97.6% of the 77,026 goal).

## 1. Yangson arbitration probes (run pre-generation, 2026-12-13)

Probes: `probe_overlay.py`, `probe_v270.py` (pseudowire) and
`probe_multi.py` (ATM-ACR / CEM / CEM-ACR /
TwentyFiveGigabitEthernet) in the goal's hidden_files/v270probe/ —
the v258-style probe (unqualified-`interface` encoding) adapted
only by the list-type name, the version references and the output
directory; one valid + one bad instance per class, yangson
verdicts only, scoped library UNMODIFIED. Results
(probe_overlay_out.txt + probe_overlay_result.json,
probe_out.txt + probe_v270_result.json, and per-type
<TYPE>/result.json in hidden_files/v270probe/):

- overlay slice: **63 candidates**, **0 GO / 63 NO-GO** — every
  instance fails RawMemberError; a direct validator re-check of a
  valid overlay instance shows the failure at
  `/Cisco-IOS-XE-native:native/interface/overlay=1/backup`
  (the identical Vif control instance validates cleanly), so the
  scoped yangson library cannot parse the overlay list's members
  at all — a B1-class library limitation, recorded as a blocker,
  NOT a probe-construction error.
- pseudowire slice: **1 candidate** (interworking enumeration),
  **0 GO / 1 NO-GO** (RawMemberError).
- ATM-ACR slice: **45 candidates**, **0 GO / 45 NO-GO**.
- CEM slice: **45 candidates**, **0 GO / 45 NO-GO** (the same
  candidate set as CEM-ACR; both have string-pattern list names,
  unlike CEM-ACR's uint8 name).
- TwentyFiveGigabitEthernet slice: **0 candidates** (its 8 wide
  facts carry no transp-distinct range/enumeration candidate in
  the scoped modules).
- CEM-ACR slice: **45 candidates** (transp-distinct,
  range/enumeration, no must/when, no union, defining module in
  the scoped library), **0 PRE_EXCLUDED**. Arbitration:
  **24 GO / 21 NO-GO** (90 instances). GO by subtree: atm 2,
  pvc 22. Of the 24 GO classes, **13 are SR/TE-eligible** by the
  probe rule (not key-target, no choice/case ancestor) and the
  generator rule additionally excludes the single-member
  enumeration atm/bandwidth, leaving **12 SR/TE-eligible** in the
  generator's classes() table (derive_v270.py re-run
  pre-generation: exactly 24 classes, 12 eligible,
  0 PRE_EXCLUDED, identical to the probe GO set).
- NO-GO (21, all CEM-ACR): atm/pvp xconnect classes (5),
  cdp (1), cem xconnect classes (5), pppoe-session threshold
  classes (3), pvc pppoe classes (2), top-level xconnect
  classes (5) — recorded in the generator's NO_GO set for
  provenance and excluded at plan time.

**Scope of this tranche: all 24 GO classes** (19 range /
5 enumeration; 12 SR/TE-eligible, 12 IV-only):

- `/native/interface/CEM-ACR/atm/bandwidth` — enumeration {dynamic}
- `/native/interface/CEM-ACR/atm/route-bridged` — enumeration {ip, ipv6}
- `/native/interface/CEM-ACR/pvc/bridge-dot1q/encap` — uint32 1..4094
- `/native/interface/CEM-ACR/pvc/dialer/pool-member` — uint16 1..255
- `/native/interface/CEM-ACR/pvc/encapsulation-pvc/aal5autoppp/Virtual-Template` — uint32 0..4095
- `/native/interface/CEM-ACR/pvc/encapsulation-pvc/aal5ciscoppp/Virtual-Template` — uint32 0..4095
- `/native/interface/CEM-ACR/pvc/encapsulation-pvc/aal5mux/ppp/Virtual-Template` — uint32 0..4095
- `/native/interface/CEM-ACR/pvc/oam-pvc/loopback-frequency` — uint32 0..600
- `/native/interface/CEM-ACR/pvc/oam-pvc/manage/loopback-freq` — uint32 0..600
- `/native/interface/CEM-ACR/pvc/oam/retry/retry-count-DOWN` — uint32 1..600
- `/native/interface/CEM-ACR/pvc/oam/retry/retry-count-UP` — uint32 1..600
- `/native/interface/CEM-ACR/pvc/oam/retry/retry-poll-freq` — uint32 1..1000
- `/native/interface/CEM-ACR/pvc/pvc-encapsulation/aal5autoppp/Virtual-Template` — uint32 0..4095
- `/native/interface/CEM-ACR/pvc/pvc-encapsulation/aal5ciscoppp/Virtual-Template` — uint32 0..4095
- `/native/interface/CEM-ACR/pvc/pvc-encapsulation/aal5mux/ppp/Virtual-Template` — uint32 0..4095
- `/native/interface/CEM-ACR/pvc/vbr-nrt/MCR` — uint32 1..65535
- `/native/interface/CEM-ACR/pvc/vbr-nrt/PCR` — uint32 48..25000
- `/native/interface/CEM-ACR/pvc/vbr-rt/Burst-cell-size` — uint32 1..65535
- `/native/interface/CEM-ACR/pvc/vbr-rt/PCR` — uint32 48..25000
- `/native/interface/CEM-ACR/pvc/xconnect-pw-class/xconnect/vcid` — uint32 1..4294967295
- `/native/interface/CEM-ACR/pvc/xconnect/backup/peer/priority` — uint8 1..10
- `/native/interface/CEM-ACR/pvc/xconnect/backup/peer/vcid` — uint32 1..4294967295
- `/native/interface/CEM-ACR/pvc/xconnect/encapsulation` — enumeration {mpls, l2tpv3}
- `/native/interface/CEM-ACR/pvc/xconnect/vcid` — uint32 1..4294967295

No subtree is deferred: the GO trees (atm, pvc) are not in
DEFERRED_SUBTREES (ospfv3/isis/ip/ipv6, carried unchanged; none
occur under CEM-ACR). The 21 NO-GO classes are excluded at plan
time in the generator (NO_GO set). Scoped library UNMODIFIED
(B1 stands). Note, disclosed: the many CEM-ACR subtrees whose
classes never reached the probe are absent because their leaves
fail the candidate filter or their defining modules are not in
the scoped yangson library, the same B1-class limitation as
before; they are not arbitrable on the current map.

## 2. Reservations (holdout first)

Interface list key is the interface name, whose schema type is
**uint8 range 0..255** (re-verified 2026-12-13:
/native/interface/CEM-ACR/name — the v178 integer-name pattern).
Train contexts: CEM-ACR names **1, 2, 3** (VARIANT_CTXS
rotation; pid/ip dummy fields carried for non-name list keys).
Holdout context: name **24** ONLY — never in any train record
(asserted in-generator by the `"name": 24` marker check), with
holdout IP 10.99.70.1 (new for v270; the v256/v258 10.99.x
pattern) and the disjoint holdout value pools of the
_values_for derivation. Holdout is generated BEFORE the train
parts; zero prompt overlap with any prior file is gated
in-generator and independently verified.
Reserved holdout pools (20,220 reserved-list interface facts,
2,300 reserved-hash non-interface facts) stay holdout-only and
are NOT used here — reservations are fresh names/values only.
Note: the interface NAME values (1/2/3 etc.) coincide with the
v178/v226/v248/v252/v258/v264 integer-named tranches' names, but
every prompt carries the CEM-ACR list key and full CEM-ACR path,
so no prompt can collide with a v93–v269 record (gated by the
dedupe check against every earlier file, as always).

## 3. Generation (the v178/v248/v258/v264 method, unchanged)

- IV over all 24 in-scope classes (train: per class the
  _iv_cases_train rotation over 2 contexts; holdout: holdout
  pools, 1 bad + 1 valid).
- SR/TE over the 12 eligible classes only.
- Verdicts ONLY from yangson against the scoped library;
  intended labels yangson disagrees with are DROPPED, never
  relabeled. SR/TE additionally apply-checked (v4 transparent
  applier).

Batch order:

0. This plan (commit before generating).
1. **Holdout-v270** — IV from the 24 in-scope classes + SR/TE
   from the 12 eligible classes, split `held_out_v270`, zero
   prompt overlap against every v1–v269 file, gated
   in-generator.
2. **IV CEM-ACR** — part `iv_cemacr`.
3. **SR/TE CEM-ACR** — part `srte_cemacr`.
4. **Finalize** — additions assembly, manifest_v270_addendum
   with strict coverage before/after, BUILD_V270_LOG
   completion, git freeze check on v1–v269 files.

Split quota: interface IV/SR/TE tranches use the whole-group
quota of the v93 lineage (train/dev split by group; a small
class set can land whole groups in dev — the v244 disclosed
outcome); carried unchanged.

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V270_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

Generator: `gen_corpus_v270.py` (adapted from gen_corpus_v264.py;
disclosed adaptations: scope Vif/interface-native → CEM-ACR/all
subtrees, version v264 → v270 throughout, NO_GO replaced with
the 21 v270-probe CEM-ACR NO-GO classes, DEFERRED_SUBTREES
unchanged (ospfv3/isis/ip/ipv6 — none occur under CEM-ACR),
class-count assertions 6/0 → 24/12, part names
iv_vif/srte_vif → iv_cemacr/srte_cemacr, holdout IP
10.99.58.1 → 10.99.70.1 (the v264 make_gen's cnt=0 replacement
was a Python no-op, which is why v264 kept the v258 IP; the
v270 adaptation replaces it in full, in the generator and the
holdout verifier alike), finalize base-file set extended
through v269, coverage dir v264cov → v270cov, tranche
261 → 267, RS deferral v265 → v271, and the finalize blocker
text updated for the v270 probe round (CEM-ACR 45 candidates,
24 GO / 21 NO-GO; overlay 0/63, pseudowire 0/1, ATM-ACR 0/45,
CEM 0/45, TwentyFiveGigabitEthernet 0 candidates)).
The adapted generator was diffed against gen_corpus_v264.py
(normalizing the renamed tokens) before any generation; the
only differences are the intended version/scope/profile
changes above (diff_out.txt in hidden_files/v270probe/).
Verifiers: `verify_v270_common.py`, `verify_v270_holdout.py`,
`verify_v270_iv.py`, `verify_v270_srte.py` (adapted from the
v264 verifiers, same token changes; part names updated).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson
  library → PM-only. The same absence holds for the
  modules/classes documented in v61/v65/v72/v76/v78/v80/v84/
  v86/v88/v90/v92/v93, the 5 NO-GO classes of the v264 probe,
  and now the whole overlay slice (63/63 NO-GO, RawMemberError
  at the list's own members), the pseudowire slice (1/1),
  ATM-ACR (45/45) and CEM (45/45) of the v270 probe round.
  Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST** (v235): Port-channel-subinterface ground
  stays blocked under the chain-only method, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v270

With v270 the CEM-ACR tree has IV/SR/TE depth over its 24 GO
classes; RS profiles over the GO classes follow in v271. What
remains after CEM-ACR: no further single-level interface list
type has arbitrable ground on the current probe map (overlay,
pseudowire, ATM-ACR, CEM wholly NO-GO;
TwentyFiveGigabitEthernet empty; the subinterface types are
nested two-level and out of this frontier order) — the frontier
then is cross-family compositions, or a planned companion-state
methodology extension for the Port-channel-subinterface ground.
This tranche launches NO training; v270 records land in later
snapshots.
