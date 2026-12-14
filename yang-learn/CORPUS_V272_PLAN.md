# Corpus v272 plan — DEPTH tranche 269 (IV + SR/TE, /native/interface/ATM-subinterface, all subtrees)

Status: written 2026-12-13 BEFORE any v272 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v271 completed the CEM-ACR
tree (the twenty-fourth interface type, and the last single-level
interface list type with arbitrable ground on the probe map) and
named the next frontier: cross-family compositions or a planned
companion-state methodology extension for the
Port-channel-subinterface ground. This tranche opens the OTHER
named-but-unprobed ground first: the nested two-level subinterface
types. The v272 probe round (§1) found that three of them —
ATM-subinterface, LISP-subinterface, Serial-subinterface — plus
ATM-ACRsubinterface carry NO cross-tree must on their nested list
key, so they are arbitrable under the established chain-only
method WITHOUT any methodology extension; the remaining two
(L2LISP-subinterface, MFR-subinterface) carry the same parent must
as Port-channel-subinterface and stay blocked with it. This
tranche takes the largest of the newly arbitrable types,
ATM-subinterface, in the v270 all-subtrees shape; RS profiles are
deferred to v273 (the v270→v271 pattern).
ATM-subinterface is NOT one of the twenty-nine reserved holdout
lists (v21 plan §2, NO_TRAIN_LISTS21 in gen_corpus_v21.py —
re-verified 2026-12-13: ATM-subinterface is not in the set; the
set is AppNav-Compress, AppNav-UnCompress, Async, BD-VIF, BDI,
Bundle, Embedded-Service-Engine, Ethernet, Ethernet-Internal,
FiveGigabitEthernet, GMPLS, Group-Async, HSR-ring, HundredGigE,
L2LISP, LORAWAN, MFR, PRP-channel, SM, Service-Engine,
TwentyFiveGigE, TwoGigabitEthernet, Virtual-PPP, Virtual-WPAN,
WPAN, Wlan-GigabitEthernet, nve, vasileft, vasiright).
ATM-subinterface is a CONTAINER whose nested list `ATM` is keyed
by `name`, a string with pattern `([0-9]+/)*[0-9]+\.[0-9]+` and —
unlike the Port-channel-subinterface key — NO must (both facts
re-verified from the pyang wide load 2026-12-13, §1).
ATM-subinterface is NOT one of the twenty-nine reserved holdout
lists, so no reserved pool is touched; reservations below are
fresh names/values only, as in v93/v104/v114/v124/v134/v144/
v154/v164/v174/v176/v178/v186/v196/v206/v216/v226/v236/v242/
v246/v248/v252/v258/v264/v270.

Baseline (counted on disk 2026-12-13, manifest accounting):
train 195,977 / dev 12,405 / holdouts 38,371; coverage strict
75,189 raw / 39,775 normalized (97.6% of the 77,026 goal).

## 1. Yangson arbitration probes (run pre-generation, 2026-12-13)

Probe: `probe_subif.py` in the goal's hidden_files/v272probe/ —
the v270 probe_multi (unqualified-`interface` encoding) adapted
only by the output directory (v270probe → v272probe) and the
context name taken from the environment (PNAME, per type below —
the v235 lesson: the context key value must fit the list key's
pattern); one valid + one bad instance per class, yangson
verdicts only, scoped library UNMODIFIED. Results
(<TYPE>_out.txt + <TYPE>/result.json in hidden_files/v272probe/):

- ATM-subinterface slice (context name "1.1"): **67 candidates**
  (transp-distinct, range/enumeration, no must/when, no union,
  defining module in the scoped library), **0 PRE_EXCLUDED**.
  Arbitration: **33 GO / 34 NO-GO** (134 instances). GO by
  subtree (segment under the nested ATM list): atm 2, backup 3,
  ipv6 3, pvc 22, uplink-extension 3. Of the 33 GO classes,
  **16 are SR/TE-eligible** by the probe rule (not key-target,
  no choice/case ancestor) and the generator rule additionally
  excludes the single-member enumeration atm/bandwidth, leaving
  **15 SR/TE-eligible** in the generator's classes() table
  (derive_v272.py re-run pre-generation: exactly 33 classes,
  15 eligible, 0 PRE_EXCLUDED, identical to the probe GO set).
- LISP-subinterface slice (context name "1.1"): **12 candidates,
  9 GO / 3 NO-GO** (24 instances); GO = backup 3, ipv6 3,
  uplink-extension 3; 3 probe-eligible. Deferred to its own
  later tranche.
- Serial-subinterface slice (context name "1.1"): **12
  candidates, 9 GO / 3 NO-GO** (24 instances); GO = backup 3,
  ipv6 3, uplink-extension 3; 3 probe-eligible. Deferred to its
  own later tranche.
- ATM-ACRsubinterface slice (context name "1.1/1/1/1", its key
  pattern is `[0-9]\.([0-9]/){3}[0-9]`): **45 candidates, 24 GO
  / 21 NO-GO** (90 instances) — the CEM-ACR GO set under the
  subinterface prefix; 13 probe-eligible, 12 generator-eligible.
  Deferred to its own later tranche.
- NOT probed: L2LISP-subinterface and MFR-subinterface. Their
  nested list key leaves carry a cross-tree must referencing
  the sibling parent list (verified directly from the pyang
  wide load 2026-12-13: L2LISP key must xpath
  `/ios:native/ios:interface/ios:L2LISP[ios:name=number(substring-before(current(), '.'))]`,
  MFR key must the analogous `/ios:MFR[...]` form) — the
  PCS_PARENT_MUST mechanism of v235, under which chain-only
  instances cannot validate; they stay blocked with
  Port-channel-subinterface pending the companion-state
  methodology extension.
- NO-GO (34, all ATM-subinterface): atm/pvp xconnect classes
  (5), cdp (1), cem xconnect classes (5), ip classes (5),
  ipv6 classes (8), pppoe-session threshold classes (3),
  pvc pppoe classes (2), top-level xconnect classes (5) —
  recorded in the generator's NO_GO set for provenance and
  excluded at plan time.

**Scope of this tranche: all 33 GO classes** (29 range /
4 enumeration; 15 SR/TE-eligible, 18 IV-only):

- `/native/interface/ATM-subinterface/ATM/atm/bandwidth` — enumeration {dynamic}
- `/native/interface/ATM-subinterface/ATM/atm/route-bridged` — enumeration {ip, ipv6}
- `/native/interface/ATM-subinterface/ATM/backup/interface/CEM-ACR` — uint8 0..255
- `/native/interface/ATM-subinterface/ATM/backup/interface/Loopback` — uint32 0..2147483647
- `/native/interface/ATM-subinterface/ATM/backup/interface/MFR` — uint32 0..2147483647
- `/native/interface/ATM-subinterface/ATM/ipv6/nd/ra/interval/interval_sec` — uint16 4..65535
- `/native/interface/ATM-subinterface/ATM/ipv6/nd/ra/specific-route/lifetime` — uint32 0..4294967295
- `/native/interface/ATM-subinterface/ATM/ipv6/nd/ra/specific-route/preference` — enumeration {High, Medium, Low}
- `/native/interface/ATM-subinterface/ATM/pvc/bridge-dot1q/encap` — uint32 1..4094
- `/native/interface/ATM-subinterface/ATM/pvc/dialer/pool-member` — uint16 1..255
- `/native/interface/ATM-subinterface/ATM/pvc/encapsulation-pvc/aal5autoppp/Virtual-Template` — uint32 0..4095
- `/native/interface/ATM-subinterface/ATM/pvc/encapsulation-pvc/aal5ciscoppp/Virtual-Template` — uint32 0..4095
- `/native/interface/ATM-subinterface/ATM/pvc/encapsulation-pvc/aal5mux/ppp/Virtual-Template` — uint32 0..4095
- `/native/interface/ATM-subinterface/ATM/pvc/oam-pvc/loopback-frequency` — uint32 0..600
- `/native/interface/ATM-subinterface/ATM/pvc/oam-pvc/manage/loopback-freq` — uint32 0..600
- `/native/interface/ATM-subinterface/ATM/pvc/oam/retry/retry-count-DOWN` — uint32 1..600
- `/native/interface/ATM-subinterface/ATM/pvc/oam/retry/retry-count-UP` — uint32 1..600
- `/native/interface/ATM-subinterface/ATM/pvc/oam/retry/retry-poll-freq` — uint32 1..1000
- `/native/interface/ATM-subinterface/ATM/pvc/pvc-encapsulation/aal5autoppp/Virtual-Template` — uint32 0..4095
- `/native/interface/ATM-subinterface/ATM/pvc/pvc-encapsulation/aal5ciscoppp/Virtual-Template` — uint32 0..4095
- `/native/interface/ATM-subinterface/ATM/pvc/pvc-encapsulation/aal5mux/ppp/Virtual-Template` — uint32 0..4095
- `/native/interface/ATM-subinterface/ATM/pvc/vbr-nrt/MCR` — uint32 1..65535
- `/native/interface/ATM-subinterface/ATM/pvc/vbr-nrt/PCR` — uint32 48..25000
- `/native/interface/ATM-subinterface/ATM/pvc/vbr-rt/Burst-cell-size` — uint32 1..65535
- `/native/interface/ATM-subinterface/ATM/pvc/vbr-rt/PCR` — uint32 48..25000
- `/native/interface/ATM-subinterface/ATM/pvc/xconnect-pw-class/xconnect/vcid` — uint32 1..4294967295
- `/native/interface/ATM-subinterface/ATM/pvc/xconnect/backup/peer/priority` — uint8 1..10
- `/native/interface/ATM-subinterface/ATM/pvc/xconnect/backup/peer/vcid` — uint32 1..4294967295
- `/native/interface/ATM-subinterface/ATM/pvc/xconnect/encapsulation` — enumeration {mpls, l2tpv3}
- `/native/interface/ATM-subinterface/ATM/pvc/xconnect/vcid` — uint32 1..4294967295
- `/native/interface/ATM-subinterface/ATM/uplink-extension/interface/CEM-ACR` — uint8 0..255
- `/native/interface/ATM-subinterface/ATM/uplink-extension/interface/Loopback` — uint32 0..2147483647
- `/native/interface/ATM-subinterface/ATM/uplink-extension/interface/MFR` — uint32 0..2147483647

No subtree is deferred: the DEFERRED_SUBTREES tuple
(ospfv3/isis/ip/ipv6, carried unchanged) is matched against
transp segment [4], which for every ATM-subinterface class is
the nested list name `ATM`, so no GO class is deferred here —
the ipv6 GO classes (3) are in scope, as in the v270
all-subtrees pattern. The 34 NO-GO classes are excluded at plan
time in the generator (NO_GO set). Scoped library UNMODIFIED
(B1 stands). Note, disclosed: the many ATM-subinterface
subtrees whose classes never reached the probe are absent
because their leaves fail the candidate filter or their
defining modules are not in the scoped yangson library, the
same B1-class limitation as before; they are not arbitrable on
the current map.

## 2. Reservations (holdout first)

The nested ATM list key is the interface name, whose schema
type is **string with pattern `([0-9]+/)*[0-9]+\.[0-9]+`**
(re-verified 2026-12-13: /native/interface/ATM-subinterface/
ATM/name — the first string-named interface tranche; the
v235 pattern lesson applied). Train contexts: ATM names
**"1.1", "2.1", "3.1"** (VARIANT_CTXS rotation; pid/ip dummy
fields carried for non-name list keys). Holdout context: name
**"24.1"** ONLY — never in any train record (asserted
in-generator by the `"name": "24.1"` marker check), with
holdout IP 10.99.72.1 (new for v272; the v270 10.99.x pattern)
and the disjoint holdout value pools of the _values_for
derivation. Holdout is generated BEFORE the train parts; zero
prompt overlap with any prior file is gated in-generator and
independently verified.
Reserved holdout pools (20,220 reserved-list interface facts,
2,300 reserved-hash non-interface facts) stay holdout-only and
are NOT used here — reservations are fresh names/values only.
Note: the subinterface NAME values coincide in form with no
prior tranche's names (all prior interface tranches used
integer names or "1/0/1"-style strings under different list
keys), and every prompt carries the ATM-subinterface container
and the full ATM-subinterface path, so no prompt can collide
with a v93–v271 record (gated by the dedupe check against
every earlier file, as always).

## 3. Generation (the v270 method, unchanged)

- IV over all 33 in-scope classes (train: per class the
  _iv_cases_train rotation over 2 contexts; holdout: holdout
  pools, 1 bad + 1 valid).
- SR/TE over the 15 eligible classes only.
- Verdicts ONLY from yangson against the scoped library;
  intended labels yangson disagrees with are DROPPED, never
  relabeled. SR/TE additionally apply-checked (v4 transparent
  applier).

Batch order:

0. This plan (commit before generating).
1. **Holdout-v272** — IV from the 33 in-scope classes + SR/TE
   from the 15 eligible classes, split `held_out_v272`, zero
   prompt overlap against every v1–v271 file, gated
   in-generator.
2. **IV ATM-subinterface** — part `iv_atmsub`.
3. **SR/TE ATM-subinterface** — part `srte_atmsub`.
4. **Finalize** — additions assembly, manifest_v272_addendum
   with strict coverage before/after, BUILD_V272_LOG
   completion, git freeze check on v1–v271 files.

Split quota: interface IV/SR/TE tranches use the whole-group
quota of the v93 lineage (train/dev split by group; a small
class set can land whole groups in dev — the v244 disclosed
outcome); carried unchanged (quota 26, as in v270).

Every batch: generate → prompt dedupe → independent verification
(fresh checker per batch) → BUILD_V272_LOG.md entry → commit,
direct to main. No "Co-Authored-By: Muse" trailer. Publishing:
push to origin + coverage Pages refresh is authorized (Avinash,
2026-12-02); the slm.aag1091.com public-log clone is NOT touched
in this tranche. Hugging Face publishing still waits.

Generator: `gen_corpus_v272.py` (adapted from
gen_corpus_v270.py; disclosed adaptations: scope
CEM-ACR → ATM-subinterface throughout, version v270 → v272
throughout, RS deferral v271 → v273, prior-set references
v269 → v271, tranche 267 → 269, NO_GO replaced with the 34
v272-probe ATM-subinterface NO-GO classes, DEFERRED_SUBTREES
unchanged (matched at transp segment [4] = the nested list
name, so no GO class is deferred here), class-count
assertions 24/12 → 33/15, part names iv_cemacr/srte_cemacr →
iv_atmsub/srte_atmsub, contexts integer names 1/2/3/24 →
string names "1.1"/"2.1"/"3.1"/"24.1" (the nested ATM list
key is a patterned string, §2), holdout IP 10.99.70.1 →
10.99.72.1, finalize base-file set extended through v271,
coverage dir v270cov → v272cov, and the finalize blocker text
updated for the v272 probe round (subinterface round:
ATM-subinterface 67 candidates 33 GO / 34 NO-GO;
LISP-subinterface 12 candidates 9 GO; Serial-subinterface 12
candidates 9 GO; ATM-ACRsubinterface 45 candidates 24 GO;
L2LISP-subinterface and MFR-subinterface key-must blocked,
not probed)).
The adapted generator is diffed against gen_corpus_v270.py
(normalizing the renamed tokens) before any generation; the
only differences are the intended version/scope/profile
changes above.
Verifiers: `verify_v272_common.py`, `verify_v272_holdout.py`,
`verify_v272_iv.py`, `verify_v272_srte.py` (adapted from the
v270 verifiers, same token changes; part names updated;
holdout/train markers updated to the string names of §2).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson
  library → PM-only. The same absence holds for the
  modules/classes documented in v61/v65/v72/v76/v78/v80/v84/
  v86/v88/v90/v92/v93, the 21 NO-GO classes of the v264 probe,
  the whole overlay slice (63/63 NO-GO), the pseudowire slice
  (1/1), ATM-ACR (45/45) and CEM (45/45) of the v270 probe
  round, and the 34 NO-GO classes of the v272 probe.
  Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST** (v235): Port-channel-subinterface ground
  stays blocked under the chain-only method; this run verified
  the same key-must mechanism on L2LISP-subinterface and
  MFR-subinterface, which join it pending the companion-state
  methodology extension, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v272

With v272 the ATM-subinterface tree has IV/SR/TE depth over
its 33 GO classes; RS profiles over the GO classes follow in
v273. What remains after ATM-subinterface: the other newly
arbitrable subinterface types on the v272 probe map
(Serial-subinterface 9 GO, LISP-subinterface 9 GO,
ATM-ACRsubinterface 24 GO), then cross-family compositions,
or a planned companion-state methodology extension for the
Port-channel-subinterface / L2LISP-subinterface /
MFR-subinterface ground. This tranche launches NO training;
v272 records land in later snapshots.
