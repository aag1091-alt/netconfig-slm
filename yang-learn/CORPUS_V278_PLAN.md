# Corpus v278 plan — DEPTH tranche 275 (IV + SR/TE, /native/interface/ATM-ACRsubinterface, all subtrees)

Status: written 2026-12-14 BEFORE any v278 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v277 completed the
LISP-subinterface tree (IV/SR/TE v276 + RS v277) and named the next
frontier: the last newly arbitrable subinterface type on the v272
probe map, ATM-ACRsubinterface (24 GO). This tranche takes it in the
v272/v274/v276 all-subtrees shape; RS profiles are deferred to v279
(the v272→v273 / v274→v275 / v276→v277 pattern).
ATM-ACRsubinterface is NOT one of the twenty-nine reserved holdout
lists (v21 plan §2, NO_TRAIN_LISTS21 in gen_corpus_v21.py — the set
is AppNav-Compress, AppNav-UnCompress, Async, BD-VIF, BDI, Bundle,
Embedded-Service-Engine, Ethernet, Ethernet-Internal,
FiveGigabitEthernet, GMPLS, Group-Async, HSR-ring, HundredGigE,
L2LISP, LORAWAN, MFR, PRP-channel, SM, Service-Engine,
TwentyFiveGigE, TwoGigabitEthernet, Virtual-PPP, Virtual-WPAN,
WPAN, Wlan-GigabitEthernet, nve, vasileft, vasiright).
ATM-ACRsubinterface is a CONTAINER whose nested list `ATM-ACR` is
keyed by `name`, a string with pattern `[0-9]\.([0-9]/){3}[0-9]`
(re-verified 2026-12-14 directly from the pyang wide load: leaf
`name`, type string, pattern `[0-9]\.([0-9]/){3}[0-9]`, parent list
ATM-ACR key `name`, must/when empty) and — unlike the
Port-channel-subinterface key — NO must (the v272 probe arbitrated
this slice with context name "1.1/1/1/1", §1). No reserved pool is
touched; reservations below are fresh names/values only, as in v276.

Baseline (counted on disk 2026-12-14, manifest accounting):
train 197,419 / dev 12,640 / holdouts 38,875; coverage strict
75,189 raw / 39,775 normalized (97.6% of the 77,026 goal).

## 1. Yangson arbitration probes (v272 probe round, 2026-12-13)

Probe: `probe_subif.py` in the goal's hidden_files/v272probe/ —
one valid + one bad instance per class, yangson verdicts only,
scoped library UNMODIFIED. Results
(ATM-ACRsubinterface_out.txt + ATM-ACRsubinterface/result.json in
hidden_files/v272probe/):

- ATM-ACRsubinterface slice (context name "1.1/1/1/1"): **45
  candidates** (transp-distinct, range/enumeration, no must/when,
  no union, defining module in the scoped library), **0
  PRE_EXCLUDED**. Arbitration: **24 GO / 21 NO-GO** (90 instances).
  GO by subtree (segment under the nested ATM-ACR list): atm 2,
  pvc 22. Of the 24 GO classes, **13 are probe-eligible**
  (not key-target, no choice/case ancestor) and the generator rule
  additionally excludes the single-member enumeration
  atm/bandwidth, leaving **12 SR/TE-eligible** in the generator's
  classes() table (the class derivation is re-run pre-generation
  in this tranche, derive_v278.py in hidden_files/v278probe/:
  exactly 24 classes, 12 eligible, 0 PRE_EXCLUDED, identical to
  the probe GO set).
- NO-GO (21, all ATM-ACRsubinterface): atm/pvp xconnect classes
  (5), cdp (1), cem xconnect classes (5), pppoe-session threshold
  classes (3), pvc pppoe classes (2), top-level xconnect classes
  (5) — recorded in the generator's NO_GO set for provenance and
  excluded at plan time.

**Scope of this tranche: all 24 GO classes** (22 range /
2 enumeration; 12 SR/TE-eligible, 12 IV-only):

- `/native/interface/ATM-ACRsubinterface/ATM-ACR/atm/bandwidth` — enumeration {dynamic}
- `/native/interface/ATM-ACRsubinterface/ATM-ACR/atm/route-bridged` — enumeration {ip, ipv6}
- `/native/interface/ATM-ACRsubinterface/ATM-ACR/pvc/bridge-dot1q/encap` — uint32 1..4094
- `/native/interface/ATM-ACRsubinterface/ATM-ACR/pvc/dialer/pool-member` — uint16 1..255
- `/native/interface/ATM-ACRsubinterface/ATM-ACR/pvc/encapsulation-pvc/aal5autoppp/Virtual-Template` — uint32 0..4095
- `/native/interface/ATM-ACRsubinterface/ATM-ACR/pvc/encapsulation-pvc/aal5ciscoppp/Virtual-Template` — uint32 0..4095
- `/native/interface/ATM-ACRsubinterface/ATM-ACR/pvc/encapsulation-pvc/aal5mux/ppp/Virtual-Template` — uint32 0..4095
- `/native/interface/ATM-ACRsubinterface/ATM-ACR/pvc/oam-pvc/loopback-frequency` — uint32 0..600
- `/native/interface/ATM-ACRsubinterface/ATM-ACR/pvc/oam-pvc/manage/loopback-freq` — uint32 0..600
- `/native/interface/ATM-ACRsubinterface/ATM-ACR/pvc/oam/retry/retry-count-DOWN` — uint32 1..600
- `/native/interface/ATM-ACRsubinterface/ATM-ACR/pvc/oam/retry/retry-count-UP` — uint32 1..600
- `/native/interface/ATM-ACRsubinterface/ATM-ACR/pvc/oam/retry/retry-poll-freq` — uint32 1..1000
- `/native/interface/ATM-ACRsubinterface/ATM-ACR/pvc/pvc-encapsulation/aal5autoppp/Virtual-Template` — uint32 0..4095
- `/native/interface/ATM-ACRsubinterface/ATM-ACR/pvc/pvc-encapsulation/aal5ciscoppp/Virtual-Template` — uint32 0..4095
- `/native/interface/ATM-ACRsubinterface/ATM-ACR/pvc/pvc-encapsulation/aal5mux/ppp/Virtual-Template` — uint32 0..4095
- `/native/interface/ATM-ACRsubinterface/ATM-ACR/pvc/vbr-nrt/MCR` — uint32 1..65535
- `/native/interface/ATM-ACRsubinterface/ATM-ACR/pvc/vbr-nrt/PCR` — uint32 48..25000
- `/native/interface/ATM-ACRsubinterface/ATM-ACR/pvc/vbr-rt/Burst-cell-size` — uint32 1..65535
- `/native/interface/ATM-ACRsubinterface/ATM-ACR/pvc/vbr-rt/PCR` — uint32 48..25000
- `/native/interface/ATM-ACRsubinterface/ATM-ACR/pvc/xconnect-pw-class/xconnect/vcid` — uint32 1..4294967295
- `/native/interface/ATM-ACRsubinterface/ATM-ACR/pvc/xconnect/backup/peer/priority` — uint8 1..10
- `/native/interface/ATM-ACRsubinterface/ATM-ACR/pvc/xconnect/backup/peer/vcid` — uint32 1..4294967295
- `/native/interface/ATM-ACRsubinterface/ATM-ACR/pvc/xconnect/encapsulation` — enumeration {mpls, l2tpv3}
- `/native/interface/ATM-ACRsubinterface/ATM-ACR/pvc/xconnect/vcid` — uint32 1..4294967295

No subtree is deferred: the DEFERRED_SUBTREES tuple
(ospfv3/isis/ip/ipv6, carried unchanged) is matched against
transp segment [4], which for every ATM-ACRsubinterface class is
the nested list name `ATM-ACR`, so no GO class is deferred here.
The 21 NO-GO classes are excluded at plan time in the generator
(NO_GO set). Scoped library UNMODIFIED (B1 stands).

## 2. Reservations (holdout first)

The nested ATM-ACR list key is the interface name, a string with
pattern `[0-9]\.([0-9]/){3}[0-9]` (re-verified 2026-12-14, §1).
Train contexts: ATM-ACR names **"1.1/1/1/1", "2.1/1/1/1",
"3.1/1/1/1"** (VARIANT_CTXS rotation; pid/ip dummy fields carried
for non-name list keys). Holdout context: name **"9.9/9/9/9"**
ONLY — never in any train record (asserted in-generator by the
`"name": "9.9/9/9/9"` marker check), with holdout IP 10.99.78.1
(new for v278; the v272 10.99.x pattern) and the disjoint holdout
value pools of the _values_for derivation. Holdout is generated
BEFORE the train parts; zero prompt overlap with any prior file
is gated in-generator and independently verified.
Reserved holdout pools (20,220 reserved-list interface facts,
2,300 reserved-hash non-interface facts) stay holdout-only and
are NOT used here — reservations are fresh names/values only.
Note: every prompt carries the ATM-ACRsubinterface container and
the full ATM-ACRsubinterface path, so no prompt can collide with
a v93–v277 record (gated by the dedupe check against every
earlier file, as always).

## 3. Generation (the v276 method, unchanged)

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
1. **Holdout-v278** — IV from the 24 in-scope classes + SR/TE
   from the 12 eligible classes, split `held_out_v278`, zero
   prompt overlap against every v1–v277 file, gated
   in-generator.
2. **IV ATM-ACRsubinterface** — part `iv_atmacrsub`.
3. **SR/TE ATM-ACRsubinterface** — part `srte_atmacrsub`.
4. Independent verification of every batch (fresh
   verify_v278_* checkers), then finalize: additions files,
   manifest addendum, BUILD_V278_LOG.md, coverage refresh,
   push. RS profiles deferred to v279.

Split quota: interface IV/SR/TE tranches use the whole-group
quota of the v93 lineage (quota 26, as in v272/v274/v276);
carried unchanged.

Corpus v1–v277 files are FROZEN. All v278 work lands as new
files: `gen_corpus_v278.py`, `corpus/parts_v278/`,
`corpus/instances_v278/`, `corpus/holdout_v278.jsonl`,
`corpus/train_v278_additions.jsonl`,
`corpus/dev_v278_additions.jsonl`, `corpus/BUILD_V278_LOG.md`,
`corpus/manifest_v278_addendum.json`, `verify_v278_iv.py`,
`verify_v278_srte.py`, `verify_v278_holdout.py`,
`verify_v278_common.py`. This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots.

Generator: `gen_corpus_v278.py` (adapted from
`gen_corpus_v276.py`; disclosed adaptations: scope
LISP-subinterface/LISP → ATM-ACRsubinterface/ATM-ACR throughout,
version v276 → v278 throughout, previous version v275 → v277,
part names iv_lispsub/srte_lispsub → iv_atmacrsub/srte_atmacrsub,
NO_GO set replaced wholesale with the 21 ATM-ACRsubinterface
NO-GO paths, context names "1.1"/"2.1"/"3.1"/"24.1" →
"1.1/1/1/1"/"2.1/1/1/1"/"3.1/1/1/1"/"9.9/9/9/9" (the nested
ATM-ACR list key pattern `[0-9]\.([0-9]/){3}[0-9]`, §2), holdout
IP 10.99.76.1 → 10.99.78.1, tranche 273 → 275, RS deferral
v277 → v279, class-count assertions 9/3 → 24/12, finalize
base-file set extended through v277 (the version sweep turns
range(236, 276) into range(236, 278)), coverage dir
v276cov → v278cov, and the finalize blocker text updated for
the ATM-ACRsubinterface slice of the v272 probe round
(LISP-subinterface now recorded as built in v276/v277;
ATM-ACRsubinterface built here)). The adapted generator is
diffed against gen_corpus_v276.py (normalizing the renamed
tokens) before any generation; the only differences are the
intended version/scope/profile changes above.
Verifiers: `verify_v278_common.py`, `verify_v278_holdout.py`,
`verify_v278_iv.py`, `verify_v278_srte.py` (adapted from the
v276 verifiers, same token changes; part names updated;
holdout/train markers updated to the string names of §2).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson
  library → PM-only; the same absence holds for the classes
  documented in earlier plans and the 21 NO-GO classes of the
  v272 probe's ATM-ACRsubinterface slice. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST** (v235): Port-channel-subinterface ground
  stays blocked under the chain-only method; L2LISP-subinterface
  and MFR-subinterface carry the same key-must mechanism and
  stay blocked with it pending the companion-state methodology
  extension, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v278

With v278 the ATM-ACRsubinterface tree has IV/SR/TE depth over
its 24 GO classes; RS profiles over the GO classes follow in
v279. What remains after ATM-ACRsubinterface: cross-family
compositions, or a planned companion-state methodology
extension for the Port-channel-subinterface /
L2LISP-subinterface / MFR-subinterface ground. This tranche
launches NO training; v278 records land in later snapshots.
