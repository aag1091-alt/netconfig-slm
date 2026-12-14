# Corpus v274 plan — DEPTH tranche 271 (IV + SR/TE, /native/interface/Serial-subinterface, all subtrees)

Status: written 2026-12-13 BEFORE any v274 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v273 completed the
ATM-subinterface tree (IV/SR/TE v272 + RS v273) and named the next
frontier: the other newly arbitrable subinterface types from the
v272 probe round (Serial-subinterface 9 GO, LISP-subinterface 9 GO,
ATM-ACRsubinterface 24 GO). This tranche takes the first of them,
Serial-subinterface, in the v272 all-subtrees shape; RS profiles are
deferred to v275 (the v272→v273 pattern).
Serial-subinterface is NOT one of the twenty-nine reserved holdout
lists (v21 plan §2, NO_TRAIN_LISTS21 in gen_corpus_v21.py — the set
is AppNav-Compress, AppNav-UnCompress, Async, BD-VIF, BDI, Bundle,
Embedded-Service-Engine, Ethernet, Ethernet-Internal,
FiveGigabitEthernet, GMPLS, Group-Async, HSR-ring, HundredGigE,
L2LISP, LORAWAN, MFR, PRP-channel, SM, Service-Engine,
TwentyFiveGigE, TwoGigabitEthernet, Virtual-PPP, Virtual-WPAN,
WPAN, Wlan-GigabitEthernet, nve, vasileft, vasiright).
Serial-subinterface is a CONTAINER whose nested list `Serial` is
keyed by `name`, a string with the same pattern family as the
ATM-subinterface key and — unlike the Port-channel-subinterface
key — NO must (the v272 probe arbitrated this slice with context
name "1.1", §1). No reserved pool is touched; reservations below
are fresh names/values only, as in v272.

Baseline (counted on disk 2026-12-13, manifest accounting):
train 196,654 / dev 12,483 / holdouts 38,587; coverage strict
75,189 raw / 39,775 normalized (97.6% of the 77,026 goal).

## 1. Yangson arbitration probes (v272 probe round, 2026-12-13)

Probe: `probe_subif.py` in the goal's hidden_files/v272probe/ —
one valid + one bad instance per class, yangson verdicts only,
scoped library UNMODIFIED. Results
(Serial-subinterface_out.txt + Serial-subinterface/result.json in
hidden_files/v272probe/):

- Serial-subinterface slice (context name "1.1"): **12 candidates**
  (transp-distinct, range/enumeration, no must/when, no union,
  defining module in the scoped library), **0 PRE_EXCLUDED**.
  Arbitration: **9 GO / 3 NO-GO** (24 instances). GO by subtree
  (segment under the nested Serial list): backup 3, ipv6 3,
  uplink-extension 3. Of the 9 GO classes, **3 are SR/TE-eligible**
  by the generator rule (not key-target, no choice/case ancestor,
  not a single-member enumeration) — the three ipv6 classes; the
  backup/uplink-extension classes carry a choice ancestor and are
  IV-only. The class derivation is re-run pre-generation in this
  tranche (derive_v274.py in hidden_files/v274probe/): exactly
  9 classes, 3 eligible, 0 PRE_EXCLUDED, identical to the probe
  GO set.
- NO-GO (3, all Serial-subinterface): the ipv6/nd classes
  ns-interval, reachable-time and router-preference (all failed
  with RawMemberError on /Cisco-IOS-XE-native:nat in the probe) —
  recorded in the generator's NO_GO set for provenance and
  excluded at plan time.

**Scope of this tranche: all 9 GO classes** (8 range /
1 enumeration; 3 SR/TE-eligible, 6 IV-only):

- `/native/interface/Serial-subinterface/Serial/backup/interface/CEM-ACR` — uint8 0..255
- `/native/interface/Serial-subinterface/Serial/backup/interface/Loopback` — uint32 0..2147483647
- `/native/interface/Serial-subinterface/Serial/backup/interface/MFR` — uint32 0..2147483647
- `/native/interface/Serial-subinterface/Serial/ipv6/nd/ra/interval/interval_sec` — uint16 4..65535
- `/native/interface/Serial-subinterface/Serial/ipv6/nd/ra/specific-route/lifetime` — uint32 0..4294967295
- `/native/interface/Serial-subinterface/Serial/ipv6/nd/ra/specific-route/preference` — enumeration {High, Medium, Low}
- `/native/interface/Serial-subinterface/Serial/uplink-extension/interface/CEM-ACR` — uint8 0..255
- `/native/interface/Serial-subinterface/Serial/uplink-extension/interface/Loopback` — uint32 0..2147483647
- `/native/interface/Serial-subinterface/Serial/uplink-extension/interface/MFR` — uint32 0..2147483647

No subtree is deferred: the DEFERRED_SUBTREES tuple
(ospfv3/isis/ip/ipv6, carried unchanged) is matched against
transp segment [4], which for every Serial-subinterface class is
the nested list name `Serial`, so no GO class is deferred here —
the ipv6 GO classes (3) are in scope, as in the v272 pattern.
The 3 NO-GO classes are excluded at plan time in the generator
(NO_GO set). Scoped library UNMODIFIED (B1 stands).

## 2. Reservations (holdout first)

The nested Serial list key is the interface name, a string with
the subinterface name pattern (the v272 probe arbitrated context
name "1.1" for this slice). Train contexts: Serial names
**"1.1", "2.1", "3.1"** (VARIANT_CTXS rotation; pid/ip dummy
fields carried for non-name list keys). Holdout context: name
**"24.1"** ONLY — never in any train record (asserted
in-generator by the `"name": "24.1"` marker check), with
holdout IP 10.99.74.1 (new for v274; the v272 10.99.x pattern)
and the disjoint holdout value pools of the _values_for
derivation. Holdout is generated BEFORE the train parts; zero
prompt overlap with any prior file is gated in-generator and
independently verified.
Reserved holdout pools (20,220 reserved-list interface facts,
2,300 reserved-hash non-interface facts) stay holdout-only and
are NOT used here — reservations are fresh names/values only.
Note: every prompt carries the Serial-subinterface container and
the full Serial-subinterface path, so no prompt can collide with
a v93–v273 record (gated by the dedupe check against every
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
1. **Holdout-v274** — IV from the 9 in-scope classes + SR/TE
   from the 3 eligible classes, split `held_out_v274`, zero
   prompt overlap against every v1–v273 file, gated
   in-generator.
2. **IV Serial-subinterface** — part `iv_serialsub`.
3. **SR/TE Serial-subinterface** — part `srte_serialsub`.
4. Independent verification of every batch (fresh
   verify_v274_* checkers), then finalize: additions files,
   manifest addendum, BUILD_V274_LOG.md, coverage refresh,
   push. RS profiles deferred to v275.

Corpus v1–v273 files are FROZEN. All v274 work lands as new
files: `gen_corpus_v274.py`, `corpus/parts_v274/`,
`corpus/instances_v274/`, `corpus/holdout_v274.jsonl`,
`corpus/train_v274_additions.jsonl`,
`corpus/dev_v274_additions.jsonl`, `corpus/BUILD_V274_LOG.md`,
`corpus/manifest_v274_addendum.json`, `verify_v274_iv.py`,
`verify_v274_srte.py`, `verify_v274_holdout.py`,
`verify_v274_common.py`. This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots.
