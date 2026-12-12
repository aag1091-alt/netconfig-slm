# Corpus v240 plan — DEPTH tranche 237 (IV + SR/TE, /native/interface/VirtualPortGroup/ipv6 only)

Status: written 2026-12-12 BEFORE any v240 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v236 took the 57
interface-native VirtualPortGroup GO classes (IV/SR/TE) and v237
their RS profiles; v238 took ip under VirtualPortGroup (IV/SR/TE)
and v239 its RS profiles. This tranche takes the SECOND and LAST
of the protocol subtrees v236 deferred: **ipv6 under
VirtualPortGroup only**, mirroring v238's ip-under-VirtualPortGroup
tranche with the subtree changed, and v233's ipv6-under-Loopback
tranche in shape. RS over these classes is deferred to v241 (the
v238→v239 pattern) — noting the supply is very thin (2 range
leaves plus 1 enumeration), so v241 will need the small-supply pattern or a
disclosed alternative, the v233 §5 precedent.
This tranche launches NO training, spends $0, and publishes nothing
to Hugging Face — its records land in later snapshots.

Baseline (counted on disk 2026-12-12, manifest accounting):
train 186,939 / dev 11,250 / holdouts 35,363; coverage strict
75,189 raw / 39,775 normalized (97.6% of the 77,026 goal).

## 1. Probe basis (reused from CORPUS_V236_PLAN.md §1, 2026-12-12, plus a v240 derivation confirmation)

The VirtualPortGroup slice of the /native/interface tree held 91
transp-distinct candidates. Probe (v236, unqualified-`interface`
encoding): **78 GO / 13 NO-GO / 0 PRE_EXCLUDED**. GO by subtree
included **ipv6 3**; the 21 protocol-subtree GO classes
(ip 18, ipv6 3) were DEFERRED, not NO-GO.
v236 built the 57 interface-native classes; v237 their RS
profiles; v238/v239 built ip.

**Scope of this tranche: the 3 ipv6-under-VirtualPortGroup GO classes.**
No fresh yangson probe is run: the v236 probe results are reused
as the arbitration basis, exactly as v238 reused the v236 supply
for ip-under-VirtualPortGroup and v233 reused the v226 supply for
ipv6-under-Loopback. The class derivation in
gen_corpus_v240.py (same filter as the probe: range/enumeration,
no must/when, no union, leaf's defining module in the scoped
library, transp-distinct, minus NO_GO, subtree == ipv6) was run
pre-generation as a confirmation count on 2026-12-12
(derive_v240.py + derive_out.txt in hidden_files/v240probe/: an
in-memory transformation of the v236 generator — NO_GO replaced
by the three VirtualPortGroup ipv6 entries, the scope filter
replaced by the ipv6 scope) and derived **exactly 3 classes
(2 range / 1 enumeration), 3 SR/TE-eligible, 0 PRE_EXCLUDED** —
matching the probe. The 3 classes are:

- range, eligible: `ipv6/nd/ra/interval/interval_sec` uint16 4..65535
- range, eligible: `ipv6/nd/ra/specific-route/lifetime` uint32 0..4294967295
- enum, eligible: `ipv6/nd/ra/specific-route/preference` {High, Medium, Low}

CORRECTION (2026-12-12, before any v240 generation landed): the
initial plan commit d8ddac8e3 listed three ipv6/ospf classes
here in error — written from the Loopback/ipv6 pattern before
the derivation output was read. The derivation above is the
authoritative supply (the generator derives the same classes at
runtime and asserts 3 / 3). A first holdout attempt started
under the uncorrected plan was stopped before completion; no
v240 corpus records were generated or committed under it, its
partial instance files were deleted, and generation restarts
from this corrected plan. Note the enum GO leaf
`specific-route/preference` is a DIFFERENT leaf from the NO-GO
`ipv6/nd/router-preference` (same enum values, different path):
the probe arbitrated the former GO and the latter NO-GO.

SR/TE eligibility by the established rule (not key-target, no
choice/case ancestor, not a single-member enumeration): **3
classes** (all three; the enumeration has three members, so it
is not a single-member exclusion). The generator asserts 3 / 3. The three
ipv6 NO-GO classes of the probe (ipv6/nd/ns-interval,
ipv6/nd/reachable-time, ipv6/nd/router-preference) stay excluded;
the generator's NO_GO set is exactly those three VirtualPortGroup
ipv6 entries of gen_corpus_v236.py (the scope filter keeps ipv6
only, so no other NO_GO entry can bind — note the filter is
split("/")[4] == "ipv6", so ip classes, whose split element is
"ip", cannot bind). Scoped library UNMODIFIED (B1 stands).

## 2. Reservations (holdout first)

Interface list key is the interface name, whose schema type is
**uint16 range 0..31** (v236 §2). Train contexts: VirtualPortGroup
names **1, 2, 3** (VARIANT_CTXS rotation, the v236 pattern; pid/ip
dummy fields carried for non-name list keys). Holdout context:
name **24** ONLY — never in any train record (asserted
in-generator by the `"name": 24` marker check), with holdout IP
10.240.0.1 (new for v240; the v239 tranche was RS-only and carried
no IP reservation, the last IP pool was v238's 10.238.0.1) and
the disjoint holdout value pools of the _values_for
derivation. The `_dummy_for` integer-name rule of v236 (context
integer name for the `name` list key) carries over unchanged.
Holdout is generated BEFORE the train parts; zero prompt overlap
with any prior file is gated in-generator and independently
verified. Reserved holdout pools (20,220 reserved-list interface
facts, 2,300 reserved-hash non-interface facts) stay holdout-only
and are NOT used here — reservations are fresh names/values only.
Note: the interface NAME values (1/2/3) coincide with the
v178–v239 tranches' names, but every prompt carries the
VirtualPortGroup list key and full VirtualPortGroup/ipv6 path, so
no prompt can collide with a v93–v239 record (gated by the dedupe
check against every earlier file, as always). Small-tranche note:
with only 3 classes the IV and SR/TE parts may fall under the
per-part dev quota (26) and land wholly or mostly in dev by the
whole-group assign_splits discipline (the v230 precedent) —
reported as it lands, never hand-moved, never padded.

## 3. Generation (the v238 method, unchanged)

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
- Splits: per-part dev quota 26 (the v236 pattern). Prompt
  dedupe against every earlier split/part/holdout, gated
  in-generator; every batch independently verified by fresh
  checker code (verify_v240_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v240.py` (adapted from gen_corpus_v238.py;
disclosed adaptations: scope VirtualPortGroup ip subtree →
VirtualPortGroup ipv6 subtree only (SCOPE_SUBTREE value), NO_GO
set replaced with the three VirtualPortGroup ipv6 entries of
gen_corpus_v236.py, class-count assertions 18/12 → 3/3, part
names iv_vpgip/srte_vpgip → iv_vpgipv6/srte_vpgipv6,
holdout IP 10.238.0.1 → 10.240.0.1, finalize base-file set
extended through v239 (base loops cover through v234, v235 added
no files, then the v236, v237, v238 and v239 additions
explicitly — the v238 generator's own self-inclusion of its
additions in the before-coverage base set, a make_gen
version-bump artifact, is corrected here: v240's additions are
NOT in its before set), probe references stay v236 (whole-tree
VirtualPortGroup probe, reused as the arbitration basis), RS
deferral v239 → v241, tranche 235 → 237, coverage dir
v238cov → v240cov; residual provenance texts — the docstring's
ip scope description, the class-table and finalize blocker
texts' deferred-subtree counts — corrected in the adaptation, no
labels changed).
The adapted generator is diffed against gen_corpus_v238.py
(normalizing the renamed tokens) before any generation; the only
differences are the intended version/scope/count changes above.
Verifiers: `verify_v240_common.py`, `verify_v240_holdout.py`,
`verify_v240_iv.py`, `verify_v240_srte.py` (adapted from the
v238 verifiers, same token changes; part names updated).

Corpus v1–v239 files are FROZEN. All v240 work lands as new
files: `gen_corpus_v240.py`, `corpus/parts_v240/`,
`corpus/instances_v240/`, `corpus/train_v240_additions.jsonl`,
`corpus/dev_v240_additions.jsonl`, `corpus/holdout_v240.jsonl`,
`corpus/BUILD_V240_LOG.md`, `corpus/manifest_v240_addendum.json`,
`verify_v240_*.py`.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP PM-only. The 13 VirtualPortGroup NO-GO classes
  of the v236 probe remain excluded (the three ipv6 ones via NO_GO
  here; the rest are outside this tranche's scope). Library
  unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST** (v235): Port-channel-subinterface ground
  stays blocked under the chain-only method, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train.

## 5. After v240

With v240 the ipv6-under-VirtualPortGroup classes have IV/SR/TE
depth over the v236 probe map (3 GO classes), completing all
deferred VirtualPortGroup protocol subtrees and the
VirtualPortGroup map. RS profiles over these classes follow in
v241 — noting the RS supply is very thin here (only 2 range
leaves, the third class being an enumeration; the standard RS shape needs 24 leaf-disjoint train rules,
so v241 will need the small-supply pattern pushed further or a
disclosed alternative — that call belongs to the v241 plan, the
v233 §5 precedent). What remains after that: the other remaining
non-reserved single-level interface list types (ucse, Serial,
vmi, LISP, Multilink, Vif, overlay and smaller types),
cross-family compositions, or a planned companion-state
methodology extension for the Port-channel-subinterface ground.
Training stays held until Avinash says run it in chat; v240
records land in later snapshots.
