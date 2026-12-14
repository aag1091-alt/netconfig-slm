# Corpus v276 plan — DEPTH tranche 273 (IV + SR/TE, /native/interface/LISP-subinterface, all subtrees)

Status: written 2026-12-14 BEFORE any v276 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v275 completed the
Serial-subinterface tree (IV/SR/TE v274 + RS v275) and named the next
frontier: the remaining newly arbitrable subinterface types from the
v272 probe round (LISP-subinterface 9 GO, ATM-ACRsubinterface 24 GO).
This tranche takes the first of them, LISP-subinterface, in the
v272/v274 all-subtrees shape; RS profiles are deferred to v277
(the v272→v273 / v274→v275 pattern).
LISP-subinterface is NOT one of the twenty-nine reserved holdout
lists (v21 plan §2, NO_TRAIN_LISTS21 in gen_corpus_v21.py — the set
is AppNav-Compress, AppNav-UnCompress, Async, BD-VIF, BDI, Bundle,
Embedded-Service-Engine, Ethernet, Ethernet-Internal,
FiveGigabitEthernet, GMPLS, Group-Async, HSR-ring, HundredGigE,
L2LISP, LORAWAN, MFR, PRP-channel, SM, Service-Engine,
TwentyFiveGigE, TwoGigabitEthernet, Virtual-PPP, Virtual-WPAN,
WPAN, Wlan-GigabitEthernet, nve, vasileft, vasiright).
LISP-subinterface is a CONTAINER whose nested list `LISP` is
keyed by `name`, a string with the same pattern family as the
ATM-subinterface / Serial-subinterface key and — unlike the
Port-channel-subinterface key — NO must (the v272 probe arbitrated
this slice with context name "1.1", §1). No reserved pool is
touched; reservations below are fresh names/values only, as in v274.

Baseline (counted on disk 2026-12-14, manifest accounting):
train 197,034 / dev 12,564 / holdouts 38,731; coverage strict
75,189 raw / 39,775 normalized (97.6% of the 77,026 goal).

## 1. Yangson arbitration probes (v272 probe round, 2026-12-13)

Probe: `probe_subif.py` in the goal's hidden_files/v272probe/ —
one valid + one bad instance per class, yangson verdicts only,
scoped library UNMODIFIED. Results
(LISP-subinterface_out.txt + LISP-subinterface/result.json in
hidden_files/v272probe/):

- LISP-subinterface slice (context name "1.1"): **12 candidates**
  (transp-distinct, range/enumeration, no must/when, no union,
  defining module in the scoped library), **0 PRE_EXCLUDED**.
  Arbitration: **9 GO / 3 NO-GO** (24 instances). GO by subtree
  (segment under the nested LISP list): backup 3, ipv6 3,
  uplink-extension 3. Of the 9 GO classes, **3 are SR/TE-eligible**
  by the generator rule (not key-target, no choice/case ancestor,
  not a single-member enumeration) — the three ipv6 classes; the
  backup/uplink-extension classes carry a choice ancestor and are
  IV-only. The class derivation is re-run pre-generation in this
  tranche (derive_v276.py in hidden_files/v276probe/): exactly
  9 classes, 3 eligible, 0 PRE_EXCLUDED, identical to the probe
  GO set.
- NO-GO (3, all LISP-subinterface): the ipv6/nd classes
  ns-interval, reachable-time and router-preference (all failed
  with RawMemberError on /Cisco-IOS-XE-native:nat in the probe) —
  recorded in the generator's NO_GO set for provenance and
  excluded at plan time.

**Scope of this tranche: all 9 GO classes** (8 range /
1 enumeration; 3 SR/TE-eligible, 6 IV-only):

- `/native/interface/LISP-subinterface/LISP/backup/interface/CEM-ACR` — uint8 0..255
- `/native/interface/LISP-subinterface/LISP/backup/interface/Loopback` — uint32 0..2147483647
- `/native/interface/LISP-subinterface/LISP/backup/interface/MFR` — uint32 0..2147483647
- `/native/interface/LISP-subinterface/LISP/ipv6/nd/ra/interval/interval_sec` — uint16 4..65535
- `/native/interface/LISP-subinterface/LISP/ipv6/nd/ra/specific-route/lifetime` — uint32 0..4294967295
- `/native/interface/LISP-subinterface/LISP/ipv6/nd/ra/specific-route/preference` — enumeration {High, Medium, Low}
- `/native/interface/LISP-subinterface/LISP/uplink-extension/interface/CEM-ACR` — uint8 0..255
- `/native/interface/LISP-subinterface/LISP/uplink-extension/interface/Loopback` — uint32 0..2147483647
- `/native/interface/LISP-subinterface/LISP/uplink-extension/interface/MFR` — uint32 0..2147483647

No subtree is deferred: the DEFERRED_SUBTREES tuple
(ospfv3/isis/ip/ipv6, carried unchanged) is matched against
transp segment [4], which for every LISP-subinterface class is
the nested list name `LISP`, so no GO class is deferred here —
the ipv6 GO classes (3) are in scope, as in the v272/v274 pattern.
The 3 NO-GO classes are excluded at plan time in the generator
(NO_GO set). Scoped library UNMODIFIED (B1 stands).

## 2. Reservations (holdout first)

The nested LISP list key is the interface name, a string with
the subinterface name pattern (the v272 probe arbitrated context
name "1.1" for this slice). Train contexts: LISP names
**"1.1", "2.1", "3.1"** (VARIANT_CTXS rotation; pid/ip dummy
fields carried for non-name list keys). Holdout context: name
**"24.1"** ONLY — never in any train record (asserted
in-generator by the `"name": "24.1"` marker check), with
holdout IP 10.99.76.1 (new for v276; the v272 10.99.x pattern)
and the disjoint holdout value pools of the _values_for
derivation. Holdout is generated BEFORE the train parts; zero
prompt overlap with any prior file is gated in-generator and
independently verified.
Reserved holdout pools (20,220 reserved-list interface facts,
2,300 reserved-hash non-interface facts) stay holdout-only and
are NOT used here — reservations are fresh names/values only.
Note: every prompt carries the LISP-subinterface container and
the full LISP-subinterface path, so no prompt can collide with
a v93–v275 record (gated by the dedupe check against every
earlier file, as always).

## 3. Generation (the v272 method, unchanged)

- IV over all 9 in-scope classes (train: per class the
  _iv_cases_train rotation over 2 contexts; holdout: holdout
  pools, 1 bad + 1 valid).
- SR/TE over the 3 eligible classes only.
- Verdicts ONLY from yangson against the scoped library;
  intended labels yangson disagrees with are DROPPED, never
  relabeled. SR/TE additionally apply-checked (v4 transparent
  applier).

Batch order:

0. This plan (commit before generating).
1. **Holdout-v276** — IV from the 9 in-scope classes + SR/TE
   from the 3 eligible classes, split `held_out_v276`, zero
   prompt overlap against every v1–v275 file, gated
   in-generator.
2. **IV LISP-subinterface** — part `iv_lispsub`.
3. **SR/TE LISP-subinterface** — part `srte_lispsub`.
4. Independent verification of every batch (fresh
   verify_v276_* checkers), then finalize: additions files,
   manifest addendum, BUILD_V276_LOG.md, coverage refresh,
   push. RS profiles deferred to v277.

Split quota: interface IV/SR/TE tranches use the whole-group
quota of the v93 lineage (quota 26, as in v272/v274); carried
unchanged.

Corpus v1–v275 files are FROZEN. All v276 work lands as new
files: `gen_corpus_v276.py`, `corpus/parts_v276/`,
`corpus/instances_v276/`, `corpus/holdout_v276.jsonl`,
`corpus/train_v276_additions.jsonl`,
`corpus/dev_v276_additions.jsonl`, `corpus/BUILD_V276_LOG.md`,
`corpus/manifest_v276_addendum.json`, `verify_v276_iv.py`,
`verify_v276_srte.py`, `verify_v276_holdout.py`,
`verify_v276_common.py`. This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots.

Generator: `gen_corpus_v276.py` (adapted from
`gen_corpus_v274.py`; disclosed adaptations: scope
Serial-subinterface/Serial → LISP-subinterface/LISP throughout,
version v274 → v276 throughout, previous version v273 → v275,
part names iv_serialsub/srte_serialsub → iv_lispsub/srte_lispsub,
NO_GO set replaced wholesale with the 3 LISP-subinterface NO-GO
paths, holdout IP 10.99.74.1 → 10.99.76.1, tranche 271 → 273,
RS deferral v275 → v277, finalize base-file set extended through
v275, coverage dir v274cov → v276cov, and the finalize blocker
text updated for the LISP-subinterface slice of the v272 probe
round (Serial-subinterface now recorded as built in v274/v275;
ATM-ACRsubinterface still deferred). One verifier fix carried
disclosed: verify_v276_holdout.py's holdout-token IP is
10.99.76.1 (the v274 verifier carried a stale 10.99.72.1 token;
the name "24.1" / pid 9000 tokens were what gated there).
The adapted generator is diffed against gen_corpus_v274.py
(normalizing the renamed tokens) before any generation; the
only differences are the intended version/scope changes above.
Verifiers: `verify_v276_common.py`, `verify_v276_holdout.py`,
`verify_v276_iv.py`, `verify_v276_srte.py` (adapted from the
v274 verifiers, same token changes; part names updated).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson
  library → PM-only; the same absence holds for the classes
  documented in earlier plans and the 3 NO-GO classes of the
  v272 probe's LISP-subinterface slice. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST** (v235): Port-channel-subinterface ground
  stays blocked under the chain-only method; L2LISP-subinterface
  and MFR-subinterface carry the same key-must mechanism and
  stay blocked with it pending the companion-state methodology
  extension, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v276

With v276 the LISP-subinterface tree has IV/SR/TE depth over
its 9 GO classes; RS profiles over the GO classes follow in
v277. What remains after LISP-subinterface: ATM-ACRsubinterface
(24 GO) from the v272 probe round, then cross-family
compositions, or a planned companion-state methodology
extension for the Port-channel-subinterface /
L2LISP-subinterface / MFR-subinterface ground. This tranche
launches NO training; v276 records land in later snapshots.
