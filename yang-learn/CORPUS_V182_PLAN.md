# Corpus v182 plan — DEPTH tranche 179 (IV + SR/TE, /native/interface/Dialer/ip only)

Status: written 2026-12-09 BEFORE any v182 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v178 took the 6
interface-native Dialer GO classes (IV; SR/TE empty by
construction), v179 their RS profiles, v180 the 103
ospfv3-under-Dialer GO classes (IV/SR/TE), and v181 their RS
profiles. This tranche takes the SECOND of the protocol subtrees
v178 deferred: **ip under Dialer only** (all 17 GO classes sit
under `ip/router-ospf/ospf`), mirroring v180's ospfv3 tranche with
the scope subtree changed. RS over these classes is deferred to
v183 (the v180→v181 pattern). This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots.

Baseline (counted on disk 2026-12-09, manifest accounting):
train 161,760 / dev 8,967 / holdouts 27,741; coverage strict
75,154 raw / 39,775 normalized (97.5% of the 77,026 goal).

## 1. Probe basis (reused from CORPUS_V178_PLAN.md §1, 2026-12-09, plus a v182 derivation confirmation)

The Dialer slice of the /native/interface tree held 157
transp-distinct candidates. Probe (v178, unqualified-`interface`
encoding): **137 GO / 20 NO-GO / 0 PRE_EXCLUDED**. GO by subtree
included **ip 17**; the 131 protocol-subtree GO classes (ospfv3
103, ip 17, ipv6 11) were DEFERRED, not NO-GO. v178 built the 6
interface-native classes; v179 their RS profiles; v180/v181 the
ospfv3 subtree.

**Scope of this tranche: the 17 ip-under-Dialer GO classes.** No
fresh yangson probe is run: the v178 probe results are reused as
the arbitration basis, exactly as v180 reused them for ospfv3 and
v166 reused the v164 GO supply for ospfv3-under-AppGigabitEthernet.
The class derivation in gen_corpus_v182.py (same filter as the
probe: range/enumeration, no must/when, no union, leaf's defining
module in the scoped library, transp-distinct, minus NO_GO,
subtree == ip) was run pre-generation as a confirmation count on
2026-12-09 (in-memory derivation from the transformed v180
generator, no generator file written before this plan;
derive_v182.py + derive_out.txt in hidden_files/v182probe/) and
derived **exactly 17 classes (17 range / 0 enumeration),
0 PRE_EXCLUDED** — matching the probe. SR/TE eligibility by the
established rule (not key-target, no choice/case ancestor, not a
single-member enumeration): **15 classes** (all range; ineligible:
the message-digest-key/id class, which is a list key target, and
the ttl-security/hops class, which has a choice ancestor). The
generator asserts 17 / 15. The five ip-subtree NO-GO classes of
the probe (ip/dhcp/client/client-id/int-config/{CEM-ACR,Loopback,
MFR}, ip/flow/monitor-new/{direction,subtraffic}) stay excluded;
the full 20-class Dialer NO_GO set (taken from the v178
generator) is kept in the generator for provenance. The ipv6
protocol-subtree GO classes (11) stay deferred. Scoped library
UNMODIFIED (B1 stands).

The 17 classes (all under /native/interface/Dialer/ip/router-ospf/ospf/):

- authentication-key/auth-type — uint8 0..7 (eligible)
- cost — uint16 1..65535 (eligible)
- dead-interval — uint16 1..65535 (eligible)
- delay/normalize/interval — uint32 1..16777215 (eligible)
- delay/normalize/offset — uint32 0..16777215 (eligible)
- hello-interval — uint32 1..65535 (eligible)
- message-digest-key/id — uint8 1..255 (KEY TARGET, IV-only)
- message-digest-key/md5/auth-type — uint8 0..7 (eligible)
- multi-area/multi-area-id-cost/cost — uint32 1..65535 (eligible)
- multi-area/multi-area-id-delay/delay/normalize/interval — uint32 1..16777215 (eligible)
- multi-area/multi-area-id-delay/delay/normalize/offset — uint32 0..16777215 (eligible)
- packet-size — uint32 576..10000 (eligible)
- priority — uint8 0..255 (eligible)
- resync-timeout — uint32 1..65535 (eligible)
- retransmit-interval — uint32 1..65535 (eligible)
- transmit-delay — uint32 1..65535 (eligible)
- ttl-security/hops — uint8 1..254 (CHOICE ancestor, IV-only)

Note: the multi-area-id-cost class is IN scope here — the
leaf-omitted SR/TE exclusion of the ospfv3 tranches
(v95/v106/v116/v126/v136/v146/v156/v166/v180) applied to the
ospfv3 multi-area classes, whose SR/TE states yangson rejected;
this ip class derived ELIGIBLE by the standard rule and its
SR/TE records are yangson-arbitrated like every other class —
any record yangson disagrees with is DROPPED, never relabeled,
and the drop count is reported in the build log.

## 2. Reservations (holdout first)

Interface list key is the interface name, whose schema type is
**uint16 range 0..255** (v178 §2). Train contexts: Dialer names
**1, 2, 3** (VARIANT_CTXS rotation, the v178 pattern; pid/ip
dummy fields carried for non-name list keys). Holdout context:
name **24** ONLY — never in any train record (asserted
in-generator by the `"name": 24` marker check), with holdout IP
10.182.0.1 (new for v182; the v178 10.178.0.1 / v180 10.180.0.1
pools are not reused) and the disjoint holdout value pools of
the _values_for derivation. The `_dummy_for` integer-name rule
of v178 (context integer name for the `name` list key) carries
over unchanged. Holdout is generated BEFORE the train parts;
zero prompt overlap with any prior file is gated in-generator
and independently verified. Reserved holdout pools (20,220
reserved-list interface facts, 2,300 reserved-hash non-interface
facts) stay holdout-only and are NOT used here — reservations
are fresh names/values only. Note: the interface NAME values
(1/2/3) coincide with the v178–v181 tranches' names, but every
prompt carries the Dialer list key and full Dialer/ip path, so
no prompt can collide with a v93–v181 record (gated by the
dedupe check against every earlier file, as always).

## 3. Generation (the v180 method, unchanged)

- IV over all 17 classes (train: per class the _iv_cases_train
  rotation over 2 contexts; holdout: holdout pools, 1 bad +
  1 valid).
- SR/TE over the 15 eligible classes only: op rotation
  set/add/unset by class index, 4 variants per class; holdout 1
  scenario per class. SR/TE states use the corrected
  unqualified-interface encoding throughout (build_state _qkey).
- Verdicts ONLY from yangson against the scoped library; intended
  labels yangson disagrees with are DROPPED, never relabeled.
  SR/TE additionally apply-checked (v4 transparent applier).
- Splits: per-part dev quota 26 (the v178/v180 pattern). Prompt
  dedupe against every earlier split/part/holdout, gated
  in-generator; every batch independently verified by fresh
  checker code (verify_v182_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v182.py` (adapted from gen_corpus_v180.py;
disclosed adaptations: scope subtree ospfv3 → ip
(SCOPE_SUBTREE = "ip", the v166/v180 mechanism), class-count
assertions 103/67 → 17/15 (derivation confirmed pre-generation
2026-12-09: exactly 17 classes, 17 range / 0 enumeration,
0 PRE_EXCLUDED, 15 eligible), part names
iv_dialerospf/srte_dialerospf → iv_dialerip/srte_dialerip,
holdout IP 10.180.0.1 → 10.182.0.1, finalize base-file set
extended through v181, validation-method list extended with
v180/v181, blocker text updated with the v180/v181 outcomes and
this tranche's scope; the adapted generator is diffed against
gen_corpus_v180.py (normalizing the renamed tokens) before any
generation — only the intended token, tranche, scope, count,
precedent-list and finalize base-set changes may differ).
Verifiers: `verify_v182_common.py`, `verify_v182_holdout.py`,
`verify_v182_iv.py`, `verify_v182_srte.py` (adapted from the
v180 verifiers, same token changes).

Corpus v1–v181 files are FROZEN. All v182 work lands as new
files: `gen_corpus_v182.py`, `corpus/parts_v182/`,
`corpus/instances_v182/`, `corpus/train_v182_additions.jsonl`,
`corpus/dev_v182_additions.jsonl`, `corpus/holdout_v182.jsonl`,
`corpus/BUILD_V182_LOG.md`, `corpus/manifest_v182_addendum.json`,
`verify_v182_*.py`.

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

## 5. After v182

With v182 the ip-under-Dialer subtree has IV/SR/TE depth over
the v178 probe map. RS profiles over these classes are deferred
to v183 (the v180→v181 pattern). What remains after that: the
ipv6-under-Dialer subtree (11 GO classes, IV/SR/TE then RS),
the other non-reserved interface list types, cross-family
compositions tranche 2+, or the held B1 library extension.
Training stays held until Avinash says run it in chat; v182
records land in later snapshots.
