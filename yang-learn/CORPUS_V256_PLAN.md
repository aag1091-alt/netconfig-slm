# Corpus v256 plan — DEPTH tranche 253 (IV + SR/TE, /native/interface/LISP/ipv6 only)

Status: written 2026-12-13 BEFORE any v256 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v252 took the 11
interface-native LISP GO classes (IV/SR/TE) and v253 their RS
profiles, explicitly deferring the LISP isis subtree (42 GO
classes, built in v254/v255) and the ipv6 subtree (3 GO classes)
to their own later tranches (the v93 pattern). This tranche takes
the deferred ipv6 subtree, mirroring v254's isis-under-LISP
tranche with the list type unchanged (LISP, integer interface
key, §2) and the scope mechanism unchanged (SCOPE_SUBTREE =
"ipv6", the v250/v254 mechanism). RS over these classes is
deferred to v257 (the v252→v253 pattern). With v256 the LISP
tree is complete on the v252 probe map. This tranche launches
NO training, spends $0, and publishes nothing to Hugging Face —
its records land in later snapshots.

Baseline (counted on disk 2026-12-13, manifest accounting):
train 192,603 / dev 11,844 / holdouts 37,159; coverage strict
75,189 raw / 39,775 normalized (97.6% of the 77,026 goal).

## 1. Probe basis (reused from CORPUS_V252_PLAN.md §1, 2026-12-12, plus a v256 derivation confirmation)

The LISP slice of the /native/interface tree held 78
transp-distinct candidates. Probe (v252, unqualified-`interface`
encoding): **56 GO / 22 NO-GO / 0 PRE_EXCLUDED**. GO by subtree
included **ipv6 3**; those 3 protocol-subtree GO classes were
DEFERRED, not NO-GO. v252 built the 11 interface-native classes;
v253 their RS profiles; v254/v255 built the 42 isis classes.

**Scope of this tranche: the 3 ipv6-under-LISP GO classes:**

- `/native/interface/LISP/ipv6/nd/ra/interval/interval_sec` — uint16 range 4..65535
- `/native/interface/LISP/ipv6/nd/ra/specific-route/lifetime` — uint32 range 0..4294967295
- `/native/interface/LISP/ipv6/nd/ra/specific-route/preference` — enumeration {High, Medium, Low}

No fresh yangson probe is run: the v252 probe results are reused
as the arbitration basis, exactly as v254 reused the v252 GO
supply for isis-under-LISP and v250 reused the v248 GO supply
for ospfv3-under-vmi. The class derivation in
gen_corpus_v256.py (same filter as the probe: range/enumeration,
no must/when, no union, leaf's defining module in the scoped
library, transp-distinct, minus NO_GO, subtree == ipv6) was run
pre-generation as a confirmation count on 2026-12-13
(derive_v256.py + derive_out.txt in hidden_files/v256probe/)
and derived **exactly 3 classes (2 range / 1 enumeration),
0 PRE_EXCLUDED** — matching the probe. SR/TE eligibility by the
established rule (not key-target, no choice/case ancestor, not a
single-member enumeration): **3 classes** — all three eligible,
matching the probe's own eligibility flags. The generator
asserts 3 / 3.
The 22 NO-GO classes of the v252 probe (clns/mtu;
cts/role-based/sgt-cache; ipv6/nd/ns-interval,
ipv6/nd/reachable-time, ipv6/nd/router-preference; and 17 isis
classes — authentication-lan mode/levels + send-only, ipv6/metric
levels, lsp-interval, the 6 metric-fallback anomaly classes,
metric levels, password-lan encrypt + levels, prefix-attributes
levels, tag, te-metric levels + value) stay excluded; the full
22-class NO_GO set (taken from the v252/v254 generator) is kept
in the generator for provenance. Note the three ipv6 NO-GO
classes are direct `nd` leaves, distinct from the three in-scope
`nd/ra` leaves. Scoped library UNMODIFIED (B1 stands).

## 2. Reservations (holdout first)

Interface list key is the interface name, whose schema type is
**uint16 range 0..65520** (v252 §2). Train contexts: LISP
names **1, 2, 3** (VARIANT_CTXS rotation, the v252 pattern;
pid/ip dummy fields carried for non-name list keys). Holdout
context: name **24** ONLY — never in any train record (asserted
in-generator by the `"name": 24` marker check), with holdout IP
10.99.56.1 (new for v256; the version-based 10.<version>.0.1
pattern used through v254 cannot extend to v256 — 256 is not a
valid octet — so a fresh 10.99.56.1 pool is used; the v252
10.252.0.1 and v254 10.254.0.1 pools are not reused)
and the disjoint holdout value pools of the _values_for
derivation. Holdout is generated BEFORE the train parts; zero
prompt overlap with any prior file is gated in-generator and
independently verified. Reserved holdout pools (20,220
reserved-list interface facts, 2,300 reserved-hash non-interface
facts) stay holdout-only and are NOT used here — reservations
are fresh names/values only. Note: the interface NAME values
(1/2/3) coincide with the v252–v255 tranches' names, but every
prompt carries the LISP list key and full LISP/ipv6 path, so no
prompt can collide with a v93–v255 record (gated by the dedupe
check against every earlier file, as always). LISP is NOT one
of the twenty-nine reserved holdout lists (v252 §0, re-verified
there), so no reserved pool is touched.

## 3. Generation (the v252/v254 method, unchanged)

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
- Splits: per-part dev quota 26 (the v252 pattern; with only 3
  classes the whole-group quota can land whole groups in dev —
  the v244 disclosed outcome; carried unchanged).
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v256.py` (adapted from gen_corpus_v254.py;
disclosed adaptations: scope isis subtree only → ipv6 subtree
only (SCOPE_SUBTREE = "ipv6"), version v254 → v256 throughout,
class-count assertions 42/24 → 3/3 (derivation confirmed
pre-generation 2026-12-13: exactly 3 classes, 2 range /
1 enumeration, 0 PRE_EXCLUDED), part names
iv_lispisis/srte_lispisis → iv_lispipv6/srte_lispipv6, holdout
IP 10.254.0.1 → 10.99.56.1 (§2 — the version-based pattern
cannot extend past 255), finalize base-file set extended
with the v254–v255 additions, probe references stay v252 (the
whole-tree probe, reused as the arbitration basis), RS deferral
v255 → v257, tranche 251 → 253, coverage dir v254cov →
v256cov, denominator_normalized stays 68250).
The adapted generator is diffed against gen_corpus_v254.py
(normalizing the renamed tokens) before any generation; the
only differences are the intended version/scope changes above.
Verifiers: `verify_v256_common.py`, `verify_v256_holdout.py`,
`verify_v256_iv.py`, `verify_v256_srte.py` (adapted from the
v254 verifiers, same token changes; part names updated).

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

## 5. After v256

With v256 the LISP ipv6 ground has IV/SR/TE depth and the whole
LISP tree is complete on the v252 probe map (interface-native
v252/v253, isis v254/v255, ipv6 v256). RS profiles over the
in-scope range classes follow in v257 — with only 2 range
leaves in scope, that tranche follows the v179/v249 small-supply
pattern (leaves reused ACROSS profiles, each time with a
different predicate/threshold; within-profile leaf-disjointness
held). What remains after LISP: the other remaining
non-reserved single-level interface list types (Multilink, Vif,
overlay and smaller types, same method), cross-family
compositions, or a planned companion-state methodology
extension for the Port-channel-subinterface ground. This
tranche launches NO training; v256 records land in later
snapshots.
