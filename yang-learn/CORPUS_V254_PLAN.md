# Corpus v254 plan — DEPTH tranche 251 (IV + SR/TE, /native/interface/LISP/isis only)

Status: written 2026-12-12 BEFORE any v254 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v252 took the 11
interface-native LISP GO classes (IV/SR/TE) and v253 their RS
profiles, explicitly deferring the LISP isis subtree (42 GO
classes) and ipv6 subtree (3 GO classes) to their own later
tranches (the v93 pattern). This tranche takes the deferred isis
subtree, mirroring v250's ospfv3-under-vmi tranche with the list
type changed (LISP, integer interface key, §2) and the scope
mechanism changed (SCOPE_SUBTREE = "isis", the v250/v180
mechanism). RS over these classes is deferred to v255
(the v252→v253 pattern). The 3 ipv6 GO classes stay deferred to
their own later tranche. This tranche launches NO training,
spends $0, and publishes nothing to Hugging Face — its records
land in later snapshots.

Baseline (counted on disk 2026-12-12, manifest accounting):
train 191,846 / dev 11,762 / holdouts 36,907; coverage strict
75,189 raw / 39,775 normalized (97.6% of the 77,026 goal).

## 1. Probe basis (reused from CORPUS_V252_PLAN.md §1, 2026-12-12, plus a v254 derivation confirmation)

The LISP slice of the /native/interface tree held 78
transp-distinct candidates. Probe (v252, unqualified-`interface`
encoding): **56 GO / 22 NO-GO / 0 PRE_EXCLUDED**. GO by subtree
included **isis 42**; those 42 protocol-subtree GO classes were
DEFERRED, not NO-GO. v252 built the 11 interface-native classes;
v253 their RS profiles.

**Scope of this tranche: the 42 isis-under-LISP GO classes.**
No fresh yangson probe is run: the v252 probe results are reused
as the arbitration basis, exactly as v250 reused the v248 GO
supply for ospfv3-under-vmi and v180 reused the v178 GO supply
for ospfv3-under-Dialer. The class derivation in
gen_corpus_v254.py (same filter as the probe: range/enumeration,
no must/when, no union, leaf's defining module in the scoped
library, transp-distinct, minus NO_GO, subtree == isis) was run
pre-generation as a confirmation count on 2026-12-12
(derive_v254.py + derive_out.txt in hidden_files/v254probe/)
and derived **exactly 42 classes (24 range / 18 enumeration),
0 PRE_EXCLUDED** — matching the probe. SR/TE eligibility by the
established rule (not key-target, no choice/case ancestor, not a
single-member enumeration): **24 classes** — matching the probe's
own eligibility count exactly. The generator asserts 42 / 24.
The 22 NO-GO classes of the v252 probe (clns/mtu;
cts/role-based/sgt-cache; ipv6/nd/ns-interval,
ipv6/nd/reachable-time, ipv6/nd/router-preference; and 17 isis
classes — authentication-lan mode/levels + send-only, ipv6/metric
levels, lsp-interval, the 6 metric-fallback anomaly classes,
metric levels, password-lan encrypt + levels, prefix-attributes
levels, tag, te-metric levels + value) stay excluded; the full
22-class NO_GO set (taken from the v252 generator) is kept in
the generator for provenance. Scoped library UNMODIFIED
(B1 stands).

## 2. Reservations (holdout first)

Interface list key is the interface name, whose schema type is
**uint16 range 0..65520** (v252 §2). Train contexts: LISP
names **1, 2, 3** (VARIANT_CTXS rotation, the v252 pattern;
pid/ip dummy fields carried for non-name list keys). Holdout
context: name **24** ONLY — never in any train record (asserted
in-generator by the `"name": 24` marker check), with holdout IP
10.254.0.1 (new for v254; the v252 10.252.0.1 pool is not reused)
and the disjoint holdout value pools of the _values_for
derivation. Holdout is generated BEFORE the train parts; zero
prompt overlap with any prior file is gated in-generator and
independently verified. Reserved holdout pools (20,220
reserved-list interface facts, 2,300 reserved-hash non-interface
facts) stay holdout-only and are NOT used here — reservations
are fresh names/values only. Note: the interface NAME values
(1/2/3) coincide with the v252/v253 tranches' names, but every
prompt carries the LISP list key and full LISP/isis path, so no
prompt can collide with a v93–v253 record (gated by the dedupe
check against every earlier file, as always). LISP is NOT one
of the twenty-nine reserved holdout lists (v252 §0, re-verified
there), so no reserved pool is touched.

## 3. Generation (the v252 method, unchanged)

- IV over all 42 classes (train: per class the _iv_cases_train
  rotation over 2 contexts; holdout: holdout pools, 1 bad +
  1 valid).
- SR/TE over the 24 eligible classes only: op rotation
  set/add/unset by class index, 4 variants per class; holdout 1
  scenario per class. SR/TE states use the corrected
  unqualified-interface encoding throughout (build_state _qkey).
- Verdicts ONLY from yangson against the scoped library; intended
  labels yangson disagrees with are DROPPED, never relabeled.
  SR/TE additionally apply-checked (v4 transparent applier).
- Splits: per-part dev quota 26 (the v252 pattern). Prompt
  dedupe against every earlier split/part/holdout, gated
  in-generator; every batch independently verified by fresh
  checker code (verify_v254_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v254.py` (adapted from gen_corpus_v252.py;
disclosed adaptations: scope interface-native subtrees → isis
subtree only (SCOPE_SUBTREE = "isis", the DEFERRED_SUBTREES
filter replaced by the scope filter, the v250 mechanism),
class-count assertions 11/4 → 42/24 (derivation confirmed
pre-generation 2026-12-12: exactly 42 classes, 24 range /
18 enumeration, 0 PRE_EXCLUDED), part names
iv_lisp/srte_lisp → iv_lispisis/srte_lispisis, holdout
IP 10.252.0.1 → 10.254.0.1, finalize base-file set extended
with the v252–v253 additions, probe references stay v252 (the
whole-tree probe, reused as the arbitration basis), RS deferral
v253 → v255, tranche 249 → 251, coverage dir v252cov →
v254cov, denominator_normalized stays 68250).
The adapted generator is diffed against gen_corpus_v252.py
(normalizing the renamed tokens) before any generation; the
only differences are the intended version/scope changes above.
Verifiers: `verify_v254_common.py`, `verify_v254_holdout.py`,
`verify_v254_iv.py`, `verify_v254_srte.py` (adapted from the
v252 verifiers, same token changes; part names updated).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson
  library → PM-only. The same absence holds for the
  modules/classes documented in v61/v65/v72/v76/v78/v80/v84/
  v86/v88/v90/v92/v93 and the 22 NO-GO classes of the v252
  probe. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST** (v235): Port-channel-subinterface ground
  stays blocked under the chain-only method, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).

## 5. After v254

With v254 the LISP isis ground has IV/SR/TE depth; RS profiles
over the in-scope range classes follow in v255, then the
deferred LISP ipv6 subtree (3 GO classes) gets its own
IV/SR/TE + RS tranches. What remains after LISP: the other
remaining non-reserved single-level interface list types
(Multilink, Vif, overlay and smaller types, same method),
cross-family compositions, or a planned companion-state
methodology extension for the Port-channel-subinterface
ground. This tranche launches NO training; v254 records land
in later snapshots.
