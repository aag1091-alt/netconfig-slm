# Corpus v174 plan — DEPTH tranche 171 (IV + SR/TE, /native/interface/Cellular, all subtrees)

Status: written 2026-12-09 BEFORE any v174 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v173 completed the
ipv6-under-AppGigabitEthernet RS profiles, and with it every
protocol subtree deferred in v164 is complete and the
AppGigabitEthernet interface-type map is at full depth — the eighth
interface type finished (GigabitEthernet, TenGigabitEthernet,
FortyGigabitEthernet, FiftyGigabitEthernet, TwoHundredGigE,
FourHundredGigE, FastEthernet, AppGigabitEthernet). This tranche
opens the frontier the v173 log named next: **the remaining
interface list types**, continuing with Cellular — a non-Ethernet
list type that is NOT one of the twenty-nine reserved holdout lists
(v21 plan §2) and has not yet had depth tranches. Unlike the
Ethernet-like types, the Cellular slice is small (41 candidates,
§1), so this tranche scopes the WHOLE Cellular tree in one pass —
there are no large protocol subtrees to defer (its ip subtree is
mostly igmp, its ipv6 subtree is nd/dhcp/flow only; no ospfv3/isis
subtrees exist under Cellular). RS over these classes is deferred
to v175 (the v164→v165 pattern). Cellular is NOT one of the
twenty-nine reserved holdout lists, so no reserved pool is touched;
reservations below are fresh names/values only, as in
v93/v104/v114/v124/v134/v144/v154/v164.

Baseline (counted on disk 2026-12-09, manifest accounting):
train 158,366 / dev 8,681 / holdouts 26,729; coverage strict
75,154 raw / 39,775 normalized (97.5% of the 77,026 goal).

## 1. Yangson arbitration probe (run pre-generation, 2026-12-09)

Probe: `probe_v174.py` in the goal's hidden_files/v174probe/ — the
v164-style probe (unqualified-`interface` encoding) adapted only by
the list-type name (Cellular) and the output directory; one valid +
one bad instance per class, yangson verdicts only, scoped library
UNMODIFIED. Results (probe_out.txt + probe_v174_result.json in
hidden_files/v174probe/):

- Cellular slice: **41 candidates** (transp-distinct,
  range/enumeration, no must/when, no union, defining module in
  the scoped library), **0 PRE_EXCLUDED**.
- Arbitration: **29 GO / 12 NO-GO** (82 instances).
- GO by subtree: ip 18, backup 3, ipv6 3, uplink-extension 3,
  xconnect 2. Of the 29 GO classes, **17 are SR/TE-eligible**
  (not key-target, no choice/case ancestor, not a single-member
  enumeration) and **12 are IV-only** — all 12 are
  choice-ancestor interface-reference leaves (the
  backup/interface, ip/igmp/helper-address/udl,
  ip/igmp/mroute-proxy and uplink-extension/interface
  CEM-ACR/Loopback/MFR choice variants).
- The 12 NO-GO classes are excluded at plan time in the generator
  (NO_GO set, §3): ip/flow/monitor-new direction + subtraffic,
  ip/igmp/filter and ip/igmp/max-groups/count (uint64 classes
  whose bad instance yangson accepts / node-mismatch),
  ipv6/dhcp/relay/source-interface CEM-ACR/Loopback/MFR,
  ipv6/flow/monitor-new direction + subtraffic, ipv6/nd
  ns-interval, reachable-time and router-preference (kept fewer
  than 2/2 probe cases; drops include RawMemberError on
  /Cisco-IOS-XE-native:nat and node-mismatch — the probe log
  carries the per-class detail).

**Scope of this tranche: all 29 GO classes** (27 range / 2
enumeration; 17 SR/TE-eligible). No deferrals — the whole
Cellular tree is in scope. The 12 NO-GO classes are excluded at
plan time in the generator (NO_GO set, §3). Scoped library
UNMODIFIED (B1 stands).

## 2. Reservations (holdout first)

Interface list key is the interface name. Train contexts:
Cellular names 1/0/1, 1/0/2, 1/0/3 (VARIANT_CTXS rotation, the
v164 pattern; pid/ip dummy fields carried for non-name list
keys). Holdout context: name 1/0/24 ONLY — never in any train
record (asserted in-generator by the 1/0/24 marker check), with
holdout IP 10.174.0.1 (new for v174; the v164–v173 pools are not
reused) and the disjoint holdout value pools of the _values_for
derivation. Holdout is generated BEFORE the train parts; zero
prompt overlap with any prior file is gated in-generator and
independently verified. Reserved holdout pools (20,220
reserved-list interface facts, 2,300 reserved-hash non-interface
facts) stay holdout-only and are NOT used here — reservations
are fresh names/values only. Note: the interface NAME values
(1/0/1 etc.) coincide with the earlier interface-type tranches'
names, but every prompt carries the Cellular list key and full
Cellular path, so no prompt can collide with a v93–v173 record
(gated by the dedupe check against every earlier file, as
always).

## 3. Generation (the v164/v172 method, unchanged)

- IV over all 29 classes (train: per class the _iv_cases_train
  rotation over 2 contexts; holdout: holdout pools, 1 bad + 1
  valid).
- SR/TE over the 17 eligible classes only (not key-target, no
  choice/case ancestor, not a single-member enumeration): op
  rotation set/add/unset by class index, 4 variants per class;
  holdout 1 scenario per class. SR/TE states use the corrected
  unqualified-interface encoding throughout (build_state _qkey).
- Verdicts ONLY from yangson against the scoped library; intended
  labels yangson disagrees with are DROPPED, never relabeled.
  SR/TE additionally apply-checked (v4 transparent applier).
- Splits: per-part dev quota 26 (the v164 pattern). Prompt dedupe
  against every earlier split/part/holdout, gated in-generator;
  every batch independently verified by fresh checker code
  (verify_v174_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v174.py` (adapted from gen_corpus_v172.py;
disclosed adaptations: scope AppGigabitEthernet/ipv6 → the whole
Cellular tree, NO_GO set replaced with the 12 v174-probe Cellular
NO-GO classes, class-count assertions 11/10 → 29/17, part names
iv_ageipv6/srte_ageipv6 → iv_cell/srte_cell, holdout IP
10.172.0.1 → 10.174.0.1, finalize base-file set extended with the
v172–v173 additions, probe references v164 → v174, RS deferral
v173 → v175, tranche 169 → 171). The adapted generator is diffed
against gen_corpus_v172.py (normalizing the renamed tokens)
before any generation; the only differences are the intended
version/scope/count changes above.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for the modules/classes
  documented in v61/v65/v72/v76/v78/v80/v84/v86/v88/v90/v92/v93/v104
  and the 12 NO-GO Cellular classes of §1. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v174

With v174 the Cellular tree has IV/SR/TE depth over the v174
probe map; RS profiles over its range classes follow in v175.
What remains after Cellular: the other non-reserved interface
list types (same method), cross-family compositions tranche 2+,
or the held B1 library extension. Training stays held until
Avinash says run it in chat; v174 records land in later
snapshots.
