# Corpus v178 plan — DEPTH tranche 175 (IV + SR/TE, /native/interface/Dialer, interface-native subtrees)

Status: written 2026-12-09 BEFORE any v178 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v177 completed the ATM RS
profiles, and with it the ATM tree is at full depth — the tenth
interface type finished (GigabitEthernet, TenGigabitEthernet,
FortyGigabitEthernet, FiftyGigabitEthernet, TwoHundredGigE,
FourHundredGigE, FastEthernet, AppGigabitEthernet, Cellular, ATM).
This tranche continues the frontier the v177 log named next: **the
remaining non-reserved interface list types**, continuing with
Dialer — a non-Ethernet list type that is NOT one of the
twenty-nine reserved holdout lists (v21 plan §2) and has not yet
had depth tranches. The Dialer GO set is large (137 classes, §1),
so this tranche does NOT force the whole tree into one pass: it
follows the v93 GigabitEthernet pattern — **the interface-native
subtrees only**, with the protocol subtrees (ospfv3 / ip / ipv6)
deferred to their own later tranches. RS over the in-scope classes
is deferred to v179 (the v176→v177 pattern). Dialer is NOT one of
the twenty-nine reserved holdout lists, so no reserved pool is
touched; reservations below are fresh names/values only, as in
v93/v104/v114/v124/v134/v144/v154/v164/v174/v176.

Baseline (counted on disk 2026-12-09, manifest accounting):
train 159,709 / dev 8,837 / holdouts 27,157; coverage strict
75,154 raw / 39,775 normalized (97.5% of the 77,026 goal).

## 1. Yangson arbitration probe (run pre-generation, 2026-12-09)

Probe: `probe_v178.py` in the goal's hidden_files/v178probe/ — the
v176-style probe (unqualified-`interface` encoding) adapted only by
the list-type name (Dialer), the version references and the output
directory; one valid + one bad instance per class, yangson verdicts
only, scoped library UNMODIFIED. Results (probe_out.txt +
probe_v178_result.json in hidden_files/v178probe/):

- Dialer slice: **157 candidates** (transp-distinct, range/
  enumeration, no must/when, no union, defining module in the
  scoped library), **0 PRE_EXCLUDED**. (The Dialer direct leaves —
  mtu, delay, name itself, etc. — are defined in
  Cisco-IOS-XE-interfaces, which is not in the scoped library, so
  they are module-filtered out of the candidate set by the probe
  filter itself, exactly as in the v93/v176 probes; the candidate
  trees are backup / ip / ipv6 / ospfv3 / uplink-extension only.)
- Arbitration: **137 GO / 20 NO-GO** (314 instances; 35 dropped
  probe instances: 9 RawMemberError-class, 20 verdict, 6
  node-mismatch).
- GO by subtree: ospfv3 103, ip 17, ipv6 11, backup 3,
  uplink-extension 3. Of the 137 GO classes (131 range / 6
  enumeration), **93 are SR/TE-eligible** in generator terms —
  every one of them in the deferred protocol subtrees; the 6
  interface-native GO classes are all IV-only (choice-ancestor
  leaves, §scope below).
- The 20 NO-GO classes are excluded at plan time in the generator
  (NO_GO set, §3): ip dhcp client-id int-config CEM-ACR/Loopback/
  MFR, ip + ipv6 flow monitor-new direction + subtraffic, ipv6
  dhcp relay source-interface CEM-ACR/Loopback/MFR, ipv6 nd
  ns-interval / reachable-time / router-preference, the two ipv6
  ospf ipsec spi classes, ipv6 ospf process id, the two ospfv3
  ipsec spi classes, and the two ospfv3 process-id area instance
  classes — the probe log carries the per-class detail.

**Scope of this tranche: the 6 interface-native GO classes** (all
range; all IV-only — the backup/interface and
uplink-extension/interface leaves sit under a choice, so no class
is SR/TE-eligible and the SR/TE batch is empty by construction):

- `/native/interface/Dialer/backup/interface/CEM-ACR` — uint8 0..255
- `/native/interface/Dialer/backup/interface/Loopback` — uint32 0..2147483647
- `/native/interface/Dialer/backup/interface/MFR` — uint32 0..2147483647
- `/native/interface/Dialer/uplink-extension/interface/CEM-ACR` — uint8 0..255
- `/native/interface/Dialer/uplink-extension/interface/Loopback` — uint32 0..2147483647
- `/native/interface/Dialer/uplink-extension/interface/MFR` — uint32 0..2147483647

**Deferred, not NO-GO: the 131 protocol-subtree GO classes**
(ospfv3 103, ip 17, ipv6 11) — they arbitrate, but they are
protocol-family ground under an interface key and are left for
their own future tranches (the v93 pattern; the generator excludes
them via DEFERRED_SUBTREES, §3). The 20 NO-GO classes are excluded
at plan time in the generator (NO_GO set, §3). Scoped library
UNMODIFIED (B1 stands).

## 2. Reservations (holdout first)

Interface list key is the interface name, whose schema type is
**uint16 range 0..255** — unlike the string-pattern names of the
v93–v177 interface types, the v176 name values (1/0/1 etc.) do NOT
fit Dialer's key type. The pattern the generator actually accepts
(and the probe arbitrated with, its key dummy resolving to the
in-range integer 1) is integer names: train contexts Dialer names
**1, 2, 3** (VARIANT_CTXS rotation, the v176 pattern; pid/ip dummy
fields carried for non-name list keys). Holdout context: name
**24** ONLY — never in any train record (asserted in-generator by
the `"name": 24` marker check), with holdout IP 10.178.0.1 (new
for v178; the v164–v177 pools are not reused) and the disjoint
holdout value pools of the _values_for derivation. Disclosed
generator adaptation for the integer key: `_dummy_for` returns the
context's integer name when the list key leaf is `name` and the
context name is an in-range integer (the v176 code only special-
cased the `id` key). Holdout is generated BEFORE the train parts;
zero prompt overlap with any prior file is gated in-generator and
independently verified. Reserved holdout pools (20,220
reserved-list interface facts, 2,300 reserved-hash non-interface
facts) stay holdout-only and are NOT used here — reservations are
fresh names/values only. Note: the interface NAME values (1/2/3)
coincide numerically with the earlier tranches' name suffixes, but
every prompt carries the Dialer list key and full Dialer path, so
no prompt can collide with a v93–v177 record (gated by the dedupe
check against every earlier file, as always).

## 3. Generation (the v164/v174 method, unchanged)

- IV over all 6 in-scope classes (train: per class the
  _iv_cases_train rotation over 2 contexts; holdout: holdout
  pools, 1 bad + 1 valid).
- SR/TE over the eligible classes only — **none in this scope**
  (all 6 classes have a choice ancestor), so the SR/TE batch
  generates zero records by construction and is reported as such;
  no records are padded or relabeled to fill it.
- Verdicts ONLY from yangson against the scoped library; intended
  labels yangson disagrees with are DROPPED, never relabeled.
  SR/TE additionally apply-checked (v4 transparent applier).
- Splits: per-part dev quota 26 (the v164/v174 pattern). Prompt
  dedupe against every earlier split/part/holdout, gated
  in-generator; every batch independently verified by fresh
  checker code (verify_v178_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v178.py` (adapted from gen_corpus_v176.py;
disclosed adaptations: scope ATM → Dialer interface-native
subtrees, NO_GO set replaced with the 20 v178-probe Dialer NO-GO
classes, DEFERRED_SUBTREES filter added (ospfv3/isis/ip/ipv6, the
v93 mechanism), class-count assertions 33/15 → 6/0, part names
iv_atm/srte_atm → iv_dialer/srte_dialer, holdout IP
10.176.0.1 → 10.178.0.1, integer interface names 1/0/1..1/0/24 →
1..24 with the `_dummy_for` integer-name rule and `"name": 24`
holdout marker, finalize base-file set extended with the
v176–v177 additions, probe references v176 → v178, RS deferral
v177 → v179, tranche 173 → 175). The adapted generator is diffed
against gen_corpus_v176.py (normalizing the renamed tokens)
before any generation; the only differences are the intended
version/scope/count changes above.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for the modules/classes
  documented in v61/v65/v72/v76/v78/v80/v84/v86/v88/v90/v92/v93/
  v104/v174/v176 and the 20 NO-GO Dialer classes of §1. Library
  unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v178

With v178 the Dialer interface-native subtrees have IV depth over
the v178 probe map (6 GO classes; SR/TE empty by construction —
every in-scope class is a choice-ancestor leaf). RS profiles over
the Dialer range classes follow in v179 (sized to the in-scope
supply). What remains after Dialer: the deferred Dialer protocol
subtrees (ospfv3 first, then ip/ipv6 — 131 GO classes), the other
non-reserved interface list types (same method), cross-family
compositions tranche 2+, or the held B1 library extension.
Training stays held until Avinash says run it in chat; v178
records land in later snapshots.
