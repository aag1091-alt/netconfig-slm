# Corpus v266 plan — DEPTH tranche 263 (IV + SR/TE, /native/interface/Vif/ip only)

Status: written 2026-12-13 BEFORE any v266 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v264 took the 6
interface-native Vif GO classes (IV; SR/TE empty by construction)
and v265 their RS profiles, explicitly deferring the Vif ip subtree
(18 GO classes, 12 SR/TE-eligible) and ipv6 subtree (3 GO classes)
to their own later tranches (the v93 pattern); the v265 build log
names this tranche verbatim as the next frontier ("the deferred Vif
ip subtree (18 GO classes, 12 SR/TE-eligible) and ipv6 subtree
(3 GO classes) in their own IV/SR/TE + RS tranches"). This tranche
takes the deferred ip subtree, mirroring v260's ip-under-Multilink
tranche with the list type changed (Vif, integer interface key, §2)
and the scope mechanism unchanged (SCOPE_SUBTREE = "ip", the
v250/v254/v260 mechanism). RS over these classes is deferred to
v267 (the v260→v261 pattern). The ipv6 subtree stays deferred to
its own later tranches. This tranche launches NO training, spends
$0, and publishes nothing to Hugging Face — its records land in
later snapshots.

Baseline (counted on disk 2026-12-13, manifest accounting):
train 194,535 / dev 12,170 / holdouts 37,867; coverage strict
75,189 raw / 39,775 normalized (97.6% of the 77,026 goal).

## 1. Probe basis (reused from CORPUS_V264_PLAN.md §1, 2026-12-13, plus a v266 derivation confirmation)

The Vif slice of the /native/interface tree held 32
transp-distinct candidates. Probe (v264, unqualified-`interface`
encoding, `probe_v264.py` in hidden_files/v264probe/): **27 GO /
5 NO-GO / 0 PRE_EXCLUDED** (64 instances). GO by subtree: backup 3,
ip 18, ipv6 3, uplink-extension 3; those 18 ip-subtree GO classes
were DEFERRED, not NO-GO. v264 built the 6 interface-native
classes; v265 their RS profiles.

**Scope of this tranche: the 18 ip-under-Vif GO classes**
(12 SR/TE-eligible):

- `/native/interface/Vif/ip/igmp/helper-address/udl/CEM-ACR` — uint8 range 0..255
- `/native/interface/Vif/ip/igmp/helper-address/udl/Loopback` — uint32 range 0..2147483647
- `/native/interface/Vif/ip/igmp/helper-address/udl/MFR` — uint32 range 0..2147483647
- `/native/interface/Vif/ip/igmp/last-member-query-count` — uint8 range 1..7 (SR/TE-eligible)
- `/native/interface/Vif/ip/igmp/last-member-query-interval` — uint16 range 100..25500 (SR/TE-eligible)
- `/native/interface/Vif/ip/igmp/limit-container/limit` — uint16 range 1..64000 (SR/TE-eligible)
- `/native/interface/Vif/ip/igmp/mroute-proxy/CEM-ACR` — uint8 range 0..255
- `/native/interface/Vif/ip/igmp/mroute-proxy/Loopback` — uint32 range 0..2147483647
- `/native/interface/Vif/ip/igmp/mroute-proxy/MFR` — uint32 range 0..2147483647
- `/native/interface/Vif/ip/igmp/proxy-report-interval` — uint16 range 1..18000 (SR/TE-eligible)
- `/native/interface/Vif/ip/igmp/querier-timeout` — uint16 range 60..300 (SR/TE-eligible)
- `/native/interface/Vif/ip/igmp/query-interval` — uint16 range 1..18000 (SR/TE-eligible)
- `/native/interface/Vif/ip/igmp/query-max-response-time` — uint16 range 1..25 (SR/TE-eligible)
- `/native/interface/Vif/ip/igmp/robustness-variable` — uint8 range 1..7 (SR/TE-eligible)
- `/native/interface/Vif/ip/igmp/tcn/query/count` — uint16 range 1..10 (SR/TE-eligible)
- `/native/interface/Vif/ip/igmp/tcn/query/interval` — uint16 range 1..255 (SR/TE-eligible)
- `/native/interface/Vif/ip/igmp/v3-query-max-response-time` — uint16 range 1..3175 (SR/TE-eligible)
- `/native/interface/Vif/ip/igmp/version` — uint8 range 1..3 (SR/TE-eligible)

No fresh yangson probe is run: the v264 probe results are reused
as the arbitration basis, exactly as v260 reused the v258 GO
supply for ip-under-Multilink, v262 reused the v258 GO supply for
ipv6-under-Multilink and v256 reused the v252 GO supply for
ipv6-under-LISP. The class derivation in gen_corpus_v266.py
(same filter as the probe: range/enumeration, no must/when, no
union, leaf's defining module in the scoped library,
transp-distinct, minus NO_GO, subtree == ip) was run
pre-generation as a confirmation count on 2026-12-13
(derive_v266.py + derive_out.txt in hidden_files/v266probe/)
and derived **exactly 18 classes (18 range / 0 enumeration),
12 SR/TE-eligible, 0 PRE_EXCLUDED** — matching the probe; the
derived transp set is exactly the probe's tree=="ip" GO set
and every class's value pools (train_bad / train_valid /
holdout_bad / holdout_valid) and eligibility flag are identical
to the probe's. The generator asserts 18 / 12.
The 5 NO-GO classes of the v264 probe stay excluded — in the
ip subtree: ip/igmp/filter, ip/igmp/max-groups/count (the other
3 are ipv6-subtree classes); the full 5-class NO_GO set (taken
from the v264 generator) is kept in the generator for
provenance. Scoped library UNMODIFIED (B1 stands).

## 2. Reservations (holdout first)

Interface list key is the interface name, whose schema type is
**uint32 range 1..2147483647** (v264 §2). Train contexts:
Vif names **1, 2, 3** (VARIANT_CTXS rotation, the v264
pattern; pid/ip dummy fields carried for non-name list keys).
Holdout context: name **24** ONLY — never in any train record
(asserted in-generator by the `"name": 24` marker check), with
holdout IP 10.99.66.1 (new for v266, following the 10.99.x
pattern of v258's 10.99.58.1 / v260's 10.99.60.1 / v262's
10.99.62.1 / v264's 10.99.58.1 — the version-based
10.<version>.0.1 pattern cannot extend past 255) and the
disjoint holdout value pools of the _values_for derivation.
Holdout is generated BEFORE the train parts; zero prompt
overlap with any prior file is gated in-generator and
independently verified.
Reserved holdout pools (20,220 reserved-list interface facts,
2,300 reserved-hash non-interface facts) stay holdout-only and
are NOT used here — reservations are fresh names/values only.
Note: the interface NAME values (1/2/3) coincide with the
v258–v265 tranches' names, but every prompt carries the
Vif list key and full Vif/ip path, so no prompt can
collide with a v93–v265 record (gated by the dedupe check
against every earlier file, as always). Vif is NOT one
of the twenty-nine reserved holdout lists (v264 §0, re-verified
there), so no reserved pool is touched.

## 3. Generation (the v260 method, unchanged)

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
- Splits: per-part dev quota 26 (the v260 pattern; carried
  unchanged).
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v266.py` (adapted from
gen_corpus_v260.py; disclosed adaptations: scope
Multilink ip subtree only → Vif ip subtree only —
list type Multilink → Vif throughout (SCOPE_SUBTREE = "ip"
unchanged), version v260 → v266 throughout, NO_GO replaced
with the 5 v264-probe Vif NO-GO classes, class-count
assertions 18/12 unchanged (derivation confirmed pre-generation
2026-12-13: exactly 18 classes, 18 range / 0 enumeration, 0
PRE_EXCLUDED), part names iv_multilinkip/srte_multilinkip →
iv_vifip/srte_vifip, holdout IP 10.99.60.1 → 10.99.66.1 (§2),
finalize base-file set extended through v265, coverage dir
v260cov → v266cov, tranche 257 → 263, RS deferral v261 → v267,
and the finalize corpus/blocker texts updated for the Vif ip
scope (18 ip GO in scope; the 6 interface-native GO classes
were built in v264/v265; 3 ipv6 GO deferred; the v264 probe
32 candidates, 27 GO / 5 NO-GO)).
The adapted generator is diffed against gen_corpus_v260.py
(normalizing the renamed tokens) before any generation; the
only differences are the intended version/scope changes above.
Verifiers: `verify_v266_common.py`, `verify_v266_holdout.py`,
`verify_v266_iv.py`, `verify_v266_srte.py` (adapted from the
v260 verifiers, same token changes; part names updated).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson
  library → PM-only. The same absence holds for the
  modules/classes documented in v61/v65/v72/v76/v78/v80/v84/
  v86/v88/v90/v92/v93 and the 5 NO-GO classes of the v264
  probe. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST** (v235): Port-channel-subinterface ground
  stays blocked under the chain-only method, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v266

With v266 the Vif ip ground has IV/SR/TE depth. RS
profiles over the in-scope range classes follow in v267,
then the deferred Vif ipv6 subtree (3 GO classes) gets its
own IV/SR/TE + RS tranches, completing Vif on the v264 probe
map. What remains after Vif: the other remaining non-reserved
single-level interface list types (overlay and smaller types,
same method), cross-family compositions, or a planned
companion-state methodology extension for the
Port-channel-subinterface ground. This tranche launches NO
training; v266 records land in later snapshots.
