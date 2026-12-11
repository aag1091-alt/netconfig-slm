# Corpus v224 plan — DEPTH tranche 221 (IV + SR/TE, /native/interface/Vlan/ipv6 only)

Status: written 2026-12-11 BEFORE any v224 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v218 took the ospfv3-under-Vlan
classes (IV/SR/TE) and v219 their RS profiles; v220 took isis and
v221 their RS; v222 took ip and v223 their RS. This tranche takes
the FOURTH and LAST of the protocol subtrees v216 deferred:
**ipv6 under Vlan only**, mirroring v214's
ipv6-under-Virtual-Template tranche (itself mirroring v204's
ipv6-under-Tunnel tranche) with the list type changed to Vlan. RS
over these classes is deferred to v225 (the v222→v223 pattern).
This tranche launches NO training, spends $0, and publishes nothing
to Hugging Face — its records land in later snapshots.

Baseline (counted on disk 2026-12-11, manifest accounting):
train 181,595 / dev 10,651 / holdouts 33,693; coverage strict
75,175 raw / 39,775 normalized (97.6% of the 77,026 goal).

## 1. Probe basis (reused from CORPUS_V216_PLAN.md §1, 2026-12-11, plus a v224 derivation confirmation)

The Vlan slice of the /native/interface tree held 341
transp-distinct candidates. Probe (v216, unqualified-`interface`
encoding): **285 GO / 56 NO-GO / 0 PRE_EXCLUDED**. GO by subtree
included **ipv6 11**; the 191 protocol-subtree GO classes
(ospfv3 103, isis 42, ip 35, ipv6 11) were DEFERRED, not NO-GO.
v216 built the 94 interface-native classes; v217 their RS
profiles; v218/v219 built ospfv3; v220/v221 built isis;
v222/v223 built ip.

**Scope of this tranche: the 11 ipv6-under-Vlan GO classes.**
No fresh yangson probe is run: the v216 probe results are reused
as the arbitration basis, exactly as v222 reused the v216 GO
supply for ip-under-Vlan and v214 reused the v206 GO supply for
ipv6-under-Virtual-Template. The class derivation in
gen_corpus_v224.py (same filter as the probe: range/enumeration,
no must/when, no union, leaf's defining module in the scoped
library, transp-distinct, minus NO_GO, subtree == ipv6) was run
pre-generation as a confirmation count on 2026-12-11
(derive_v224.py + derive_out.txt in hidden_files/v224probe/: an
in-memory transformation of the v216 generator — NO_GO replaced
by the 11 Vlan ipv6 entries, the deferred-subtree filter replaced
by the ipv6 scope filter) and derived **exactly 11 classes
(9 range / 2 enumeration), 0 PRE_EXCLUDED** — matching the
probe. SR/TE eligibility by the established rule (not key-target,
no choice/case ancestor, not a single-member enumeration):
**10 classes** (9 range plus the 3-member enumeration
nd/ra/specific-route/preference; ineligible: the single-member
choice-ancestor enumeration ospf/database-filter/all, which keeps
IV depth only). The generator asserts 11 / 10. The 11 ipv6 NO-GO
classes of the probe (ipv6/dhcp/relay/source-interface
CEM-ACR/Loopback/MFR, ipv6/flow/monitor-new direction and
subtraffic, ipv6/nd/ns-interval, ipv6/nd/reachable-time,
ipv6/nd/router-preference, ipv6/ospf/authentication/ipsec/spi,
ipv6/ospf/encryption-config/ipsec/spi, ipv6/ospf/process/id) stay
excluded; the generator's NO_GO set is exactly those 11 Vlan ipv6
entries of gen_corpus_v216.py (the scope filter keeps ipv6 only,
so no other NO_GO entry can bind — note the filter is
split("/")[4] == "ipv6", so ip classes, whose split element is
"ip", cannot bind). Scoped library UNMODIFIED (B1 stands).

The 11 classes (derive_out.txt): nd/ra/interval/interval_sec
(uint16 4..65535), nd/ra/specific-route/lifetime (uint32
0..4294967295), nd/ra/specific-route/preference (enum High/
Medium/Low), ospf/cost (uint16 1..65535), ospf/database-filter/all
(enum {out}, ineligible), ospf/dead-interval (uint16 1..65535),
ospf/hello-interval (uint32 1..65535), ospf/packet-size (uint32
576..10000), ospf/priority (uint8 0..255),
ospf/retransmit-interval (uint32 1..65535), ospf/transmit-delay
(uint32 1..65535).

## 2. Reservations (holdout first)

Interface list key is the interface name, whose schema type is
**uint16 range 1..4094** (v216 §2). Train contexts: Vlan names
**1, 2, 3** (VARIANT_CTXS rotation, the v216 pattern; pid/ip
dummy fields carried for non-name list keys). Holdout context:
name **24** ONLY — never in any train record (asserted
in-generator by the `"name": 24` marker check), with holdout IP
10.224.0.1 (new for v224; the v222 10.222.0.1 pool is not reused)
and the disjoint holdout value pools of the _values_for
derivation. The `_dummy_for` integer-name rule of v216 (context
integer name for the `name` list key) carries over unchanged.
Holdout is generated BEFORE the train parts; zero prompt overlap
with any prior file is gated in-generator and independently
verified. Reserved holdout pools (20,220 reserved-list interface
facts, 2,300 reserved-hash non-interface facts) stay holdout-only
and are NOT used here — reservations are fresh names/values only.
Note: the interface NAME values (1/2/3) coincide with the
v178–v223 tranches' names, but every prompt carries the Vlan list
key and full Vlan/ipv6 path, so no prompt can collide with a
v93–v223 record (gated by the dedupe check against every earlier
file, as always).

## 3. Generation (the v222 method, unchanged)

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
- Splits: per-part dev quota 26 (the v222 pattern). Prompt
  dedupe against every earlier split/part/holdout, gated
  in-generator; every batch independently verified by fresh
  checker code (verify_v224_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v224.py` (adapted from gen_corpus_v222.py;
disclosed adaptations: scope Vlan ip subtree → Vlan ipv6 subtree
only (SCOPE_SUBTREE value), NO_GO set replaced with the 11 Vlan
ipv6 entries of gen_corpus_v216.py, class-count assertions
35/27 → 11/10, part names iv_vlanip/srte_vlanip →
iv_vlanipv6/srte_vlanipv6, holdout IP 10.222.0.1 → 10.224.0.1,
finalize base-file set extended through v223, RS deferral
v223 → v225, tranche 219 → 221, coverage dir v222cov → v224cov).
The adapted generator is diffed against gen_corpus_v222.py
(normalizing the renamed tokens) before any generation; the
only differences are the intended version/scope/count changes
above. Verifiers: `verify_v224_common.py`,
`verify_v224_holdout.py`, `verify_v224_iv.py`,
`verify_v224_srte.py` (adapted from the v222 verifiers, same
token changes; part names updated).

Corpus v1–v223 files are FROZEN. All v224 work lands as new
files: `gen_corpus_v224.py`, `corpus/parts_v224/`,
`corpus/instances_v224/`, `corpus/train_v224_additions.jsonl`,
`corpus/dev_v224_additions.jsonl`, `corpus/holdout_v224.jsonl`,
`corpus/BUILD_V224_LOG.md`, `corpus/manifest_v224_addendum.json`,
`verify_v224_*.py`.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP PM-only. The 56 Vlan NO-GO classes of
  the v216 probe remain excluded (the 11 ipv6 ones via NO_GO
  here; the rest are outside this tranche's scope). Library
  unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train.

## 5. After v224

With v224 the ipv6-under-Vlan classes have IV/SR/TE depth over
the v216 probe map (11 GO classes). RS profiles over these
classes follow in v225. With v224 (+ v225 RS) the
ipv6-under-Vlan subtree deferred in v216 is built, completing all
four deferred Vlan protocol subtrees and the Vlan map. What
remains after that: the other non-reserved interface list types
(Port-channel-subinterface deferred in v216 for its nested
two-level list shape, same method where it fits), cross-family
compositions tranche 2+, or the held B1 library extension.
Training stays held until Avinash says run it in chat; v224
records land in later snapshots.
