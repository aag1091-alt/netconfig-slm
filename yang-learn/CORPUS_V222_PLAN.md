# Corpus v222 plan — DEPTH tranche 219 (IV + SR/TE, /native/interface/Vlan/ip only)

Status: written 2026-12-11 BEFORE any v222 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v218 took the ospfv3-under-Vlan
classes (IV/SR/TE) and v219 their RS profiles; v220 took the
isis-under-Vlan classes (IV/SR/TE) and v221 their RS profiles. This
tranche takes the THIRD of the protocol subtrees v216 deferred:
**ip under Vlan only**, mirroring v212's ip-under-Virtual-Template
tranche (itself mirroring v202's ip-under-Tunnel tranche) with the
list type changed. RS over these classes is deferred to v223 (the
v220→v221 pattern). This tranche launches NO training, spends $0,
and publishes nothing to Hugging Face — its records land in later
snapshots.

Baseline (counted on disk 2026-12-11, manifest accounting):
train 180,791 / dev 10,566 / holdouts 33,449; coverage strict
75,175 raw / 39,775 normalized (97.6% of the 77,026 goal).

## 1. Probe basis (reused from CORPUS_V216_PLAN.md §1, 2026-12-11, plus a v222 derivation confirmation)

The Vlan slice of the /native/interface tree held 341
transp-distinct candidates. Probe (v216, unqualified-`interface`
encoding): **285 GO / 56 NO-GO / 0 PRE_EXCLUDED**. GO by subtree
included **ip 35**; the 191 protocol-subtree GO classes
(ospfv3 103, isis 42, ip 35, ipv6 11) were DEFERRED, not NO-GO.
v216 built the 94 interface-native classes; v217 their RS
profiles; v218/v219 built ospfv3; v220/v221 built isis.

**Scope of this tranche: the 35 ip-under-Vlan GO classes.**
No fresh yangson probe is run: the v216 probe results are reused
as the arbitration basis, exactly as v212 reused the v206 GO
supply for ip-under-Virtual-Template and v220 reused the v216
supply for isis-under-Vlan. The class derivation in
gen_corpus_v222.py (same filter as the probe: range/enumeration,
no must/when, no union, leaf's defining module in the scoped
library, transp-distinct, minus NO_GO, subtree == ip) was run
pre-generation as a confirmation count on 2026-12-11
(derive_v222.py + derive_out.txt in hidden_files/v222probe/: an
in-memory transformation of the v216 generator — NO_GO replaced
by the 7 Vlan ip entries, the deferred-subtree filter replaced
by the ip scope filter) and derived **exactly 35 classes
(35 range / 0 enumeration), 0 PRE_EXCLUDED** — matching the
probe and the v212 ip set's shape (all-range). SR/TE eligibility
by the established rule (not key-target, no choice/case ancestor,
not a single-member enumeration): **27 classes** (all range;
ineligible: the 6 choice-ancestor igmp classes —
helper-address/udl and mroute-proxy, CEM-ACR/Loopback/MFR under
each — the 1 key-target class router-ospf
message-digest-key/id, and the 1 choice-ancestor class
router-ospf ttl-security/hops, per the derivation). The
generator asserts 35 / 27. The 7 ip NO-GO classes of the probe
(ip/dhcp/client/client-id/int-config CEM-ACR/Loopback/MFR,
ip/flow/monitor-new direction and subtraffic, ip/igmp/filter,
ip/igmp/max-groups/count) stay excluded; the generator's NO_GO
set is exactly those 7 Vlan ip entries of gen_corpus_v216.py
(the scope filter keeps ip only, so no other NO_GO entry can
bind — note the filter is split("/")[4] == "ip", so ipv6
classes, whose split element is "ipv6", cannot bind). The ipv6
protocol-subtree GO classes (11) stay deferred. Scoped library
UNMODIFIED (B1 stands).

## 2. Reservations (holdout first)

Interface list key is the interface name, whose schema type is
**uint16 range 1..4094** (v216 §2). Train contexts: Vlan names
**1, 2, 3** (VARIANT_CTXS rotation, the v216 pattern; pid/ip
dummy fields carried for non-name list keys). Holdout context:
name **24** ONLY — never in any train record (asserted
in-generator by the `"name": 24` marker check), with holdout IP
10.222.0.1 (new for v222; the v220 10.220.0.1 pool is not reused)
and the disjoint holdout value pools of the _values_for
derivation. The `_dummy_for` integer-name rule of v216 (context
integer name for the `name` list key) carries over unchanged.
Holdout is generated BEFORE the train parts; zero prompt overlap
with any prior file is gated in-generator and independently
verified. Reserved holdout pools (20,220 reserved-list interface
facts, 2,300 reserved-hash non-interface facts) stay holdout-only
and are NOT used here — reservations are fresh names/values only.
Note: the interface NAME values (1/2/3) coincide with the
v178–v221 tranches' names, but every prompt carries the Vlan list
key and full Vlan/ip path, so no prompt can collide with a
v93–v221 record (gated by the dedupe check against every earlier
file, as always).

## 3. Generation (the v220 method, unchanged)

- IV over all 35 classes (train: per class the _iv_cases_train
  rotation over 2 contexts; holdout: holdout pools, 1 bad +
  1 valid).
- SR/TE over the 27 eligible classes only: op rotation
  set/add/unset by class index, 4 variants per class; holdout 1
  scenario per class. SR/TE states use the corrected
  unqualified-interface encoding throughout (build_state _qkey).
- Verdicts ONLY from yangson against the scoped library; intended
  labels yangson disagrees with are DROPPED, never relabeled.
  SR/TE additionally apply-checked (v4 transparent applier).
- Splits: per-part dev quota 26 (the v220 pattern). Prompt
  dedupe against every earlier split/part/holdout, gated
  in-generator; every batch independently verified by fresh
  checker code (verify_v222_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v222.py` (adapted from gen_corpus_v220.py;
disclosed adaptations: scope Vlan isis subtree → Vlan ip subtree
only (SCOPE_SUBTREE value), NO_GO set replaced with the 7 Vlan ip
entries of gen_corpus_v216.py, class-count assertions 42/24 →
35/27, part names iv_vlanisis/srte_vlanisis →
iv_vlanip/srte_vlanip, holdout IP 10.220.0.1 → 10.222.0.1,
finalize base-file set extended through v221, RS deferral
v221 → v223, tranche 217 → 219, coverage dir v220cov → v222cov;
two residual v220-era comment strings the token transform missed
— the class-table and scope comments describing ip/ipv6 as
deferred — were corrected in-place before any generation, no
labels changed). The adapted generator is diffed against
gen_corpus_v220.py (normalizing the renamed tokens) before any
generation; the only differences are the intended
version/scope/count changes above. Verifiers:
`verify_v222_common.py`, `verify_v222_holdout.py`,
`verify_v222_iv.py`, `verify_v222_srte.py` (adapted from the
v220 verifiers, same token changes; part names updated).

Corpus v1–v221 files are FROZEN. All v222 work lands as new
files: `gen_corpus_v222.py`, `corpus/parts_v222/`,
`corpus/instances_v222/`, `corpus/train_v222_additions.jsonl`,
`corpus/dev_v222_additions.jsonl`, `corpus/holdout_v222.jsonl`,
`corpus/BUILD_V222_LOG.md`, `corpus/manifest_v222_addendum.json`,
`verify_v222_*.py`.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP PM-only. The 56 Vlan NO-GO classes of
  the v216 probe remain excluded (the 7 ip ones via NO_GO here;
  the rest are outside this tranche's scope). Library
  unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train.

## 5. After v222

With v222 the ip-under-Vlan classes have IV/SR/TE depth over
the v216 probe map (35 GO classes). RS profiles over these
classes follow in v223. What remains after that: the last
deferred Vlan protocol subtree (ipv6 — 11 GO classes), the
other non-reserved interface list types
(Port-channel-subinterface deferred in v216 for its nested
two-level list shape, same method where it fits), cross-family
compositions tranche 2+, or the held B1 library extension.
Training stays held until Avinash says run it in chat; v222
records land in later snapshots.
