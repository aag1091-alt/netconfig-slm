# Corpus v262 plan — DEPTH tranche 259 (IV + SR/TE, /native/interface/Multilink/ipv6 only)

Status: written 2026-12-13 BEFORE any v262 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v258 took the 6
interface-native Multilink GO classes (IV; SR/TE empty by
construction) and v259 their RS profiles; v260 took the deferred
Multilink ip subtree (18 GO classes, IV/SR/TE) and v261 their RS
profiles, explicitly deferring the Multilink ipv6 subtree (3 GO
classes) to its own later tranches (the v93 pattern); the v261
build log names this tranche verbatim as the next frontier ("the
deferred Multilink ipv6 subtree (3 GO classes) in its own IV/SR/TE
+ RS tranches"). This tranche takes the deferred ipv6 subtree,
mirroring v256's ipv6-under-LISP tranche with the list type
changed (Multilink, integer interface key, §2) and the scope
mechanism unchanged (SCOPE_SUBTREE = "ipv6", the v250/v254/v256
mechanism). RS over these classes is deferred to v263 (the
v260→v261 pattern). With v263, Multilink is complete on the v258
probe map. This tranche launches NO training, spends $0, and
publishes nothing to Hugging Face — its records land in later
snapshots.

Baseline (counted on disk 2026-12-13, manifest accounting):
train 193,838 / dev 12,046 / holdouts 37,603; coverage strict
75,189 raw / 39,775 normalized (97.6% of the 77,026 goal).

## 1. Probe basis (reused from CORPUS_V258_PLAN.md §1, 2026-12-13, plus a v262 derivation confirmation)

The Multilink slice of the /native/interface tree held 36
transp-distinct candidates. Probe (v258, unqualified-`interface`
encoding, `probe_v258.py` in hidden_files/v258probe/): **27 GO /
9 NO-GO / 0 PRE_EXCLUDED** (72 instances). GO by subtree: ip 18,
backup 3, ipv6 3, uplink-extension 3; those 3 ipv6-subtree GO
classes were DEFERRED, not NO-GO. v258 built the 6
interface-native classes; v259 their RS profiles; v260/v261
built the 18 ip classes (IV/SR/TE + RS).

**Scope of this tranche: the 3 ipv6-under-Multilink GO classes**
(all SR/TE-eligible):

- `/native/interface/Multilink/ipv6/nd/ra/interval/interval_sec` — uint16 range 4..65535 (SR/TE-eligible)
- `/native/interface/Multilink/ipv6/nd/ra/specific-route/lifetime` — uint32 range 0..4294967295 (SR/TE-eligible)
- `/native/interface/Multilink/ipv6/nd/ra/specific-route/preference` — enumeration {High, Medium, Low} (SR/TE-eligible)

No fresh yangson probe is run: the v258 probe results are reused
as the arbitration basis, exactly as v260 reused the v258 GO
supply for ip-under-Multilink, v256 reused the v252 GO supply for
ipv6-under-LISP and v250 reused the v248 GO supply for
ospfv3-under-vmi. The class derivation in gen_corpus_v262.py
(same filter as the probe: range/enumeration, no must/when, no
union, leaf's defining module in the scoped library,
transp-distinct, minus NO_GO, subtree == ipv6) was run
pre-generation as a confirmation count on 2026-12-13
(derive_v262.py + derive_out.txt in hidden_files/v262probe/)
and derived **exactly 3 classes (2 range / 1 enumeration),
3 SR/TE-eligible, 0 PRE_EXCLUDED** — matching the probe; the
derived transp set is exactly the probe's tree=="ipv6" GO set
and every class's value pools (train_bad / train_valid /
holdout_bad / holdout_valid) and eligibility flag are identical
to the probe's. The generator asserts 3 / 3.
The 9 NO-GO classes of the v258 probe stay excluded — in the
ipv6 subtree: ipv6/flow/monitor-new/direction,
ipv6/flow/monitor-new/subtraffic, ipv6/nd/ns-interval,
ipv6/nd/reachable-time, ipv6/nd/router-preference (the other 4
are ip-subtree classes); the full 9-class NO_GO set (taken from
the v258 generator) is kept in the generator for provenance.
Scoped library UNMODIFIED (B1 stands).

## 2. Reservations (holdout first)

Interface list key is the interface name, whose schema type is
**uint32 range 1..2147483647** (v258 §2). Train contexts:
Multilink names **1, 2, 3** (VARIANT_CTXS rotation, the v258
pattern; pid/ip dummy fields carried for non-name list keys).
Holdout context: name **24** ONLY — never in any train record
(asserted in-generator by the `"name": 24` marker check), with
holdout IP 10.99.62.1 (new for v262, following the 10.99.x
pattern of v258's 10.99.58.1 / v260's 10.99.60.1 — the
version-based 10.<version>.0.1 pattern cannot extend past 255;
the v260 10.99.60.1 pool is not reused) and the disjoint
holdout value pools of the _values_for derivation. Holdout is
generated BEFORE the train parts; zero prompt overlap with any
prior file is gated in-generator and independently verified.
Reserved holdout pools (20,220 reserved-list interface facts,
2,300 reserved-hash non-interface facts) stay holdout-only and
are NOT used here — reservations are fresh names/values only.
Note: the interface NAME values (1/2/3) coincide with the
v258–v261 tranches' names, but every prompt carries the
Multilink list key and full Multilink/ipv6 path, so no prompt can
collide with a v93–v261 record (gated by the dedupe check
against every earlier file, as always). Multilink is NOT one
of the twenty-nine reserved holdout lists (v258 §0, re-verified
there), so no reserved pool is touched.

## 3. Generation (the v260/v256 method, unchanged)

- IV over all 3 classes (train: per class the _iv_cases_train
  rotation over 2 contexts; holdout: holdout pools, 1 bad +
  1 valid).
- SR/TE over the 3 eligible classes only: op rotation
  set/add/unset by class index, 4 variants per class; holdout 1
  scenario per class. SR/TE states use the corrected
  unqualified-interface encoding throughout (build_state _qkey).
- Verdicts ONLY from yangson against the scoped library; intended
  labels yangson disagrees with are DROPPED, never relabeled.
  SR/TE additionally apply-checked (v4 transparent applier).
- Splits: per-part dev quota 26 (the v260 pattern; with only 3
  classes the whole-group quota can land whole groups in dev —
  the v256 disclosed outcome, where the same 3-class tranche
  landed train +0 / dev +47; carried unchanged).
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v262.py` (adapted from
gen_corpus_v260.py; disclosed adaptations: scope
Multilink ip subtree only → Multilink ipv6 subtree only —
SCOPE_SUBTREE = "ipv6" replaces "ip" (the v250/v254/v256
mechanism), version v260 → v262 throughout, class-count
assertions 18/12 → 3/3 (derivation confirmed pre-generation
2026-12-13: exactly 3 classes, 2 range / 1 enumeration, 0
PRE_EXCLUDED), part names iv_multilinkip/srte_multilinkip →
iv_multilinkipv6/srte_multilinkipv6 (the v256 iv_lispipv6
naming pattern), holdout IP 10.99.60.1 → 10.99.62.1 (§2),
finalize base-file set extended through v261, coverage dir
v260cov → v262cov, tranche 257 → 259, RS deferral v261 → v263,
and the finalize corpus/blocker texts updated for the ipv6
scope (3 ipv6 GO in scope; the 6 interface-native and 18 ip GO
classes were built in v258–v261; 9 NO-GO)).
The adapted generator is diffed against gen_corpus_v260.py
(normalizing the renamed tokens) before any generation; the
only differences are the intended version/scope changes above.
Verifiers: `verify_v262_common.py`, `verify_v262_holdout.py`,
`verify_v262_iv.py`, `verify_v262_srte.py` (adapted from the
v260 verifiers, same token changes; part names updated).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson
  library → PM-only. The same absence holds for the
  modules/classes documented in v61/v65/v72/v76/v78/v80/v84/
  v86/v88/v90/v92/v93 and the 9 NO-GO classes of the v258
  probe. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST** (v235): Port-channel-subinterface ground
  stays blocked under the chain-only method, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v262

With v262 the Multilink ipv6 ground has IV/SR/TE depth. RS
profiles over the in-scope range classes follow in v263,
completing Multilink on the v258 probe map. What remains after
Multilink: the other remaining non-reserved single-level
interface list types (Vif, overlay and smaller types, same
method), cross-family compositions, or a planned
companion-state methodology extension for the
Port-channel-subinterface ground. This tranche launches NO
training; v262 records land in later snapshots.
