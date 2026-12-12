# Corpus v238 plan — DEPTH tranche 235 (IV + SR/TE, /native/interface/VirtualPortGroup/ip only)

Status: written 2026-12-12 BEFORE any v238 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v236 took the 57
interface-native VirtualPortGroup GO classes (IV/SR/TE) and v237
their RS profiles. This tranche takes the FIRST of the protocol
subtrees v236 deferred: **ip under VirtualPortGroup only**,
mirroring v231's ip-under-Loopback tranche with the list type
changed. RS over these classes is deferred to v239 (the
v231→v232 pattern).
This tranche launches NO training, spends $0, and publishes nothing
to Hugging Face — its records land in later snapshots.

Baseline (counted on disk 2026-12-12, manifest accounting):
train 186,401 / dev 11,172 / holdouts 35,183; coverage strict
75,189 raw / 39,775 normalized (97.6% of the 77,026 goal).

## 1. Probe basis (reused from CORPUS_V236_PLAN.md §1, 2026-12-12, plus a v238 derivation confirmation)

The VirtualPortGroup slice of the /native/interface tree held 91
transp-distinct candidates. Probe (v236, unqualified-`interface`
encoding): **78 GO / 13 NO-GO / 0 PRE_EXCLUDED**. GO by subtree
included **ip 18**; the 21 protocol-subtree GO classes
(ip 18, ipv6 3) were DEFERRED, not NO-GO.
v236 built the 57 interface-native classes; v237 their RS
profiles.

**Scope of this tranche: the 18 ip-under-VirtualPortGroup GO classes.**
No fresh yangson probe is run: the v236 probe results are reused
as the arbitration basis, exactly as v231 reused the v226 supply
for ip-under-Loopback and v233 reused it for
ipv6-under-Loopback. The class derivation in
gen_corpus_v238.py (same filter as the probe: range/enumeration,
no must/when, no union, leaf's defining module in the scoped
library, transp-distinct, minus NO_GO, subtree == ip) was run
pre-generation as a confirmation count on 2026-12-12
(derive_v238.py + derive_out.txt in hidden_files/v238probe/: an
in-memory transformation of the v236 generator — NO_GO replaced
by the two VirtualPortGroup ip entries, the scope filter replaced
by the ip scope) and derived **exactly 18 classes
(18 range / 0 enumeration), 12 SR/TE-eligible, 0 PRE_EXCLUDED** — matching
the probe. The 18 classes are:

- range, ineligible (choice): `ip/igmp/helper-address/udl/CEM-ACR` uint8 0..255
- range, ineligible (choice): `ip/igmp/helper-address/udl/Loopback` uint32 0..2147483647
- range, ineligible (choice): `ip/igmp/helper-address/udl/MFR` uint32 0..2147483647
- range, eligible: `ip/igmp/last-member-query-count` uint8 1..7
- range, eligible: `ip/igmp/last-member-query-interval` uint16 100..25500
- range, eligible: `ip/igmp/limit-container/limit` uint16 1..64000
- range, ineligible (choice): `ip/igmp/mroute-proxy/CEM-ACR` uint8 0..255
- range, ineligible (choice): `ip/igmp/mroute-proxy/Loopback` uint32 0..2147483647
- range, ineligible (choice): `ip/igmp/mroute-proxy/MFR` uint32 0..2147483647
- range, eligible: `ip/igmp/proxy-report-interval` uint16 1..18000
- range, eligible: `ip/igmp/querier-timeout` uint16 60..300
- range, eligible: `ip/igmp/query-interval` uint16 1..18000
- range, eligible: `ip/igmp/query-max-response-time` uint16 1..25
- range, eligible: `ip/igmp/robustness-variable` uint8 1..7
- range, eligible: `ip/igmp/tcn/query/count` uint16 1..10
- range, eligible: `ip/igmp/tcn/query/interval` uint16 1..255
- range, eligible: `ip/igmp/v3-query-max-response-time` uint16 1..3175
- range, eligible: `ip/igmp/version` uint8 1..3

SR/TE eligibility by the established rule (not key-target, no
choice/case ancestor, not a single-member enumeration): **12
classes** (all but the 6 choice-ancestor helper-address /
mroute-proxy interface-name leaves, which keep IV depth only).
The generator asserts 18 / 12. The two ip NO-GO classes of the
probe (igmp filter, igmp max-groups count — both uint64 classes,
the v226-precedent NO-GO pair) stay excluded; the generator's
NO_GO set is exactly those two VirtualPortGroup ip entries of
gen_corpus_v236.py (the scope filter keeps ip only, so no other
NO_GO entry can bind). The ipv6 protocol-subtree GO classes (3)
stay deferred. Scoped library UNMODIFIED (B1 stands).

## 2. Reservations (holdout first)

Interface list key is the interface name, whose schema type is
**uint16 range 0..31** (v236 §2). Train contexts: VirtualPortGroup
names **1, 2, 3** (VARIANT_CTXS rotation, the v236 pattern; pid/ip
dummy fields carried for non-name list keys). Holdout context:
name **24** ONLY — never in any train record (asserted
in-generator by the `"name": 24` marker check), with holdout IP
10.238.0.1 (new for v238; the v237 tranche was RS-only and carried
no IP reservation, the last IP pool was v236's 10.236.0.1) and
the disjoint holdout value pools of the _values_for
derivation. The `_dummy_for` integer-name rule of v236 (context
integer name for the `name` list key) carries over unchanged.
Holdout is generated BEFORE the train parts; zero prompt overlap
with any prior file is gated in-generator and independently
verified. Reserved holdout pools (20,220 reserved-list interface
facts, 2,300 reserved-hash non-interface facts) stay holdout-only
and are NOT used here — reservations are fresh names/values only.
Note: the interface NAME values (1/2/3) coincide with the
v178–v237 tranches' names, but every prompt carries the
VirtualPortGroup list key and full VirtualPortGroup/ip path, so no
prompt can collide with a v93–v237 record (gated by the dedupe
check against every earlier file, as always).

## 3. Generation (the v236 method, unchanged)

- IV over all 18 classes (train: per class the _iv_cases_train
  rotation over 2 contexts; holdout: holdout pools, 1 bad +
  1 valid).
- SR/TE over the 12 eligible classes only: op rotation
  set/add/unset by class index, 4 variants per class; holdout 1
  scenario per class. SR/TE states use the corrected
  unqualified-interface encoding throughout (build_state _qkey).
- Verdicts ONLY from yangson against the scoped library; intended
  labels yangson disagrees with are DROPPED, never relabeled.
  SR/TE additionally apply-checked (v4 transparent applier).
- Splits: per-part dev quota 26 (the v236 pattern). Prompt
  dedupe against every earlier split/part/holdout, gated
  in-generator; every batch independently verified by fresh
  checker code (verify_v238_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v238.py` (adapted from gen_corpus_v236.py;
disclosed adaptations: scope VirtualPortGroup interface-native
subtrees → VirtualPortGroup ip subtree only (SCOPE_SUBTREE value,
the DEFERRED_SUBTREES exclusion replaced by the != SCOPE_SUBTREE
filter, the v231 pattern), NO_GO set replaced with the two
VirtualPortGroup ip entries of gen_corpus_v236.py, class-count
assertions 57/30 → 18/12, part names
iv_vpg/srte_vpg → iv_vpgip/srte_vpgip,
holdout IP 10.236.0.1 → 10.238.0.1, finalize base-file set extended
through v237 (base loops cover through v234, v235 added no files,
then the v236 and v237 additions explicitly), probe references
stay v236 (whole-tree VirtualPortGroup probe, reused as the
arbitration basis), RS deferral v237 → v239,
tranche 233 → 235, coverage dir v236cov → v238cov; residual
provenance texts — the docstring's interface-native scope
description, the class-table and finalize blocker texts'
deferred-subtree counts — corrected in the adaptation, no labels
changed).
The adapted generator is diffed against gen_corpus_v236.py
(normalizing the renamed tokens) before any generation; the only
differences are the intended version/scope/count changes above.
Verifiers: `verify_v238_common.py`, `verify_v238_holdout.py`,
`verify_v238_iv.py`, `verify_v238_srte.py` (adapted from the
v236 verifiers, same token changes; part names updated).

Corpus v1–v237 files are FROZEN. All v238 work lands as new
files: `gen_corpus_v238.py`, `corpus/parts_v238/`,
`corpus/instances_v238/`, `corpus/train_v238_additions.jsonl`,
`corpus/dev_v238_additions.jsonl`, `corpus/holdout_v238.jsonl`,
`corpus/BUILD_V238_LOG.md`, `corpus/manifest_v238_addendum.json`,
`verify_v238_*.py`.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP PM-only. The 13 VirtualPortGroup NO-GO classes
  of the v236 probe remain excluded (the two ip ones via NO_GO
  here; the rest are outside this tranche's scope). Library
  unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST** (v235): Port-channel-subinterface ground
  stays blocked under the chain-only method, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train.

## 5. After v238

With v238 the ip-under-VirtualPortGroup classes have IV/SR/TE depth over
the v236 probe map (18 GO classes). RS profiles over these
classes follow in v239 (18 range leaves — the supply is below the
standard 24-rule shape, so v239 may need the small-supply pattern
of v234 or a disclosed alternative, the v233 §5 precedent). What
remains after that: the deferred VirtualPortGroup protocol subtree
ipv6 (3 GO classes), the other remaining
non-reserved single-level interface list types (ucse, Serial,
vmi, LISP, Multilink, Vif, overlay and smaller types),
cross-family compositions, or a planned companion-state
methodology extension for the Port-channel-subinterface ground.
Training stays held until Avinash
says run it in chat; v238 records land in later snapshots.
