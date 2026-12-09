# Corpus v184 plan — DEPTH tranche 181 (IV + SR/TE, /native/interface/Dialer/ipv6 only)

Status: written 2026-12-09 BEFORE any v184 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v178 took the 6
interface-native Dialer GO classes (IV; SR/TE empty by
construction), v179 their RS profiles, v180 the 103
ospfv3-under-Dialer GO classes (IV/SR/TE), v181 their RS
profiles, v182 the 17 ip-under-Dialer GO classes (IV/SR/TE), and
v183 their RS profiles. This tranche takes the LAST of the
protocol subtrees v178 deferred: **ipv6 under Dialer only** (all
11 GO classes), mirroring v182's ip tranche with the scope subtree
changed. RS over these classes is deferred to v185 (the
v182→v183 pattern). This tranche launches NO training, spends $0,
and publishes nothing to Hugging Face — its records land in later
snapshots.

Baseline (counted on disk 2026-12-09, manifest accounting):
train 162,315 / dev 9,045 / holdouts 27,925; coverage strict
75,154 raw / 39,775 normalized (97.5% of the 77,026 goal).

## 1. Probe basis (reused from CORPUS_V178_PLAN.md §1, 2026-12-09, plus a v184 derivation confirmation)

The Dialer slice of the /native/interface tree held 157
transp-distinct candidates. Probe (v178, unqualified-`interface`
encoding): **137 GO / 20 NO-GO / 0 PRE_EXCLUDED**. GO by subtree
included **ipv6 11**; the 131 protocol-subtree GO classes (ospfv3
103, ip 17, ipv6 11) were DEFERRED, not NO-GO. v178 built the 6
interface-native classes; v179 their RS profiles; v180/v181 the
ospfv3 subtree; v182/v183 the ip subtree.

**Scope of this tranche: the 11 ipv6-under-Dialer GO classes.** No
fresh yangson probe is run: the v178 probe results are reused as
the arbitration basis, exactly as v180 reused them for ospfv3 and
v182 reused them for ip. The class derivation in
gen_corpus_v184.py (same filter as the probe: range/enumeration,
no must/when, no union, leaf's defining module in the scoped
library, transp-distinct, minus NO_GO, subtree == ipv6) was run
pre-generation as a confirmation count on 2026-12-09 (in-memory
derivation from the transformed v182 generator, no generator file
written before this plan; derive_v184.py + derive_out.txt in
hidden_files/v184probe/) and derived **exactly 11 classes
(9 range / 2 enumeration), 0 PRE_EXCLUDED** — matching the probe.
SR/TE eligibility by the established rule (not key-target, no
choice/case ancestor, not a single-member enumeration):
**10 classes** (ineligible: the ospf/database-filter/all class,
which has a choice ancestor and is a single-member enumeration).
The generator asserts 11 / 10. The eleven ipv6-subtree NO-GO
classes of the probe (ipv6/dhcp relay source-interface
CEM-ACR/Loopback/MFR, ipv6/flow monitor-new direction/subtraffic,
ipv6/nd ns-interval/reachable-time/router-preference, the two
ipv6/ospf ipsec spi classes, ipv6/ospf process/id) stay excluded;
the full 20-class Dialer NO_GO set (taken from the v178
generator) is kept in the generator for provenance. Scoped
library UNMODIFIED (B1 stands).

The 11 classes (all under /native/interface/Dialer/ipv6/):

- nd/ra/interval/interval_sec — uint16 4..65535 (eligible)
- nd/ra/specific-route/lifetime — uint32 0..4294967295 (eligible)
- nd/ra/specific-route/preference — enumeration {High, Medium, Low} (eligible)
- ospf/cost — uint16 1..65535 (eligible)
- ospf/database-filter/all — enumeration {out} (CHOICE ancestor, IV-only; full transp …/database-filter/database/all/all)
- ospf/dead-interval — uint16 1..65535 (eligible)
- ospf/hello-interval — uint32 1..65535 (eligible)
- ospf/packet-size — uint32 576..10000 (eligible)
- ospf/priority — uint8 0..255 (eligible)
- ospf/retransmit-interval — uint32 1..65535 (eligible)
- ospf/transmit-delay — uint32 1..65535 (eligible)

Note: any class whose SR/TE states yangson disagrees with is
DROPPED, never relabeled, and the drop count is reported in the
build log (the v182 precedent for classes that derived eligible
by the standard rule).

## 2. Reservations (holdout first)

Interface list key is the interface name, whose schema type is
**uint16 range 0..255** (v178 §2). Train contexts: Dialer names
**1, 2, 3** (VARIANT_CTXS rotation, the v178 pattern; pid/ip
dummy fields carried for non-name list keys). Holdout context:
name **24** ONLY — never in any train record (asserted
in-generator by the `"name": 24` marker check), with holdout IP
10.184.0.1 (new for v184; the v178 10.178.0.1 / v180 10.180.0.1 /
v182 10.182.0.1 pools are not reused) and the disjoint holdout
value pools of the _values_for derivation. The `_dummy_for`
integer-name rule of v178 (context integer name for the `name`
list key) carries over unchanged. Holdout is generated BEFORE
the train parts; zero prompt overlap with any prior file is
gated in-generator and independently verified. Reserved holdout
pools (20,220 reserved-list interface facts, 2,300 reserved-hash
non-interface facts) stay holdout-only and are NOT used here —
reservations are fresh names/values only. Note: the interface
NAME values (1/2/3) coincide with the v178–v183 tranches' names,
but every prompt carries the Dialer list key and full
Dialer/ipv6 path, so no prompt can collide with a v93–v183 record
(gated by the dedupe check against every earlier file, as always).

## 3. Generation (the v182 method, unchanged)

- IV over all 11 classes (train: per class the _iv_cases_train
  rotation over 2 contexts; holdout: holdout pools, 1 bad +
  1 valid).
- SR/TE over the 10 eligible classes only: op rotation
  set/add/unset by class index, 4 variants per class; holdout 1
  scenario per class. SR/TE states use the corrected
  unqualified-interface encoding throughout (build_state _qkey).
- Verdicts ONLY from yangson against the scoped library; intended
  labels yangson disagrees with are DROPPED, never relabeled.
  SR/TE additionally apply-checked (v4 transparent applier).
- Splits: per-part dev quota 26 (the v178/v180/v182 pattern).
  Prompt dedupe against every earlier split/part/holdout, gated
  in-generator; every batch independently verified by fresh
  checker code (verify_v184_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v184.py` (adapted from gen_corpus_v182.py;
disclosed adaptations: scope subtree ip → ipv6
(SCOPE_SUBTREE = "ipv6", the v166/v180/v182 mechanism), class-count
assertions 17/15 → 11/10 (derivation confirmed pre-generation
2026-12-09: exactly 11 classes, 9 range / 2 enumeration,
0 PRE_EXCLUDED, 10 eligible), part names
iv_dialerip/srte_dialerip → iv_dialeripv6/srte_dialeripv6,
holdout IP 10.182.0.1 → 10.184.0.1, finalize base-file set
extended through v183, validation-method list extended with
v182/v183, blocker text updated with the v182/v183 outcomes and
this tranche's scope; the adapted generator is diffed against
gen_corpus_v182.py (normalizing the renamed tokens) before any
generation — only the intended token, tranche, scope, count,
precedent-list and finalize base-set changes may differ).
Verifiers: `verify_v184_common.py`, `verify_v184_holdout.py`,
`verify_v184_iv.py`, `verify_v184_srte.py` (adapted from the
v182 verifiers, same token changes).

Corpus v1–v183 files are FROZEN. All v184 work lands as new
files: `gen_corpus_v184.py`, `corpus/parts_v184/`,
`corpus/instances_v184/`, `corpus/train_v184_additions.jsonl`,
`corpus/dev_v184_additions.jsonl`, `corpus/holdout_v184.jsonl`,
`corpus/BUILD_V184_LOG.md`, `corpus/manifest_v184_addendum.json`,
`verify_v184_*.py`.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson library
  → PM-only. The same absence holds for the modules/classes
  documented in v61/v65/v72/v76/v78/v80/v84/v86/v88/v90/v92/v93/v104/
  v174/v176/v178 and the 20 NO-GO Dialer classes of the v178 plan §1,
  and the four ospfv3 multi-area-id-cost classes' leaf-omitted
  SR/TE states (v95/v106/v116/v126/v136/v146/v156/v166/v180).
  Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v184

With v184 the ipv6-under-Dialer subtree has IV/SR/TE depth over
the v178 probe map, and with it every Dialer protocol subtree
(ospfv3, ip, ipv6) has IV/SR/TE depth. RS profiles over these
classes are deferred to v185 (the v182→v183 pattern). What
remains after that: the other non-reserved interface list types,
cross-family compositions tranche 2+, or the held B1 library
extension. Training stays held until Avinash says run it in
chat; v184 records land in later snapshots.
