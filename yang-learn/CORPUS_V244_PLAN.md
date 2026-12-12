# Corpus v244 plan — DEPTH tranche 241 (IV + SR/TE, /native/interface/ucse/ipv6 only)

Status: written 2026-12-12 BEFORE any v244 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v242 took the 68
interface-native ucse GO classes (IV/SR/TE) and v243 their RS
profiles, and explicitly deferred the ucse protocol subtree
(ipv6 — 3 GO classes) to its own later tranche. This tranche takes
that deferred subtree, mirroring v240's ipv6-under-VirtualPortGroup
tranche with the list type changed to ucse, and v238/v233 in shape.
RS over these classes is deferred to v245 (the v242→v243 /
v240→v241 pattern) — noting the supply is very thin (2 range
leaves plus 1 enumeration), so v245 will need the small-supply
pattern or a disclosed alternative, the v233/v240 §5 precedent.
This tranche launches NO training, spends $0, and publishes nothing
to Hugging Face — its records land in later snapshots.

Baseline (counted on disk 2026-12-12, manifest accounting):
train 188,375 / dev 11,404 / holdouts 35,825; coverage strict
75,189 raw / 39,775 normalized (97.6% of the 77,026 goal).

## 1. Probe basis (reused from CORPUS_V242_PLAN.md §1, 2026-12-12, plus a v244 derivation confirmation)

The ucse slice of the /native/interface tree held 82
transp-distinct candidates. Probe (v242, unqualified-`interface`
encoding): **71 GO / 11 NO-GO / 0 PRE_EXCLUDED**. GO by subtree
included **ipv6 3**; the 3 protocol-subtree GO classes were
DEFERRED, not NO-GO. v242 built the 68 interface-native classes;
v243 their RS profiles.

**Scope of this tranche: the 3 ipv6-under-ucse GO classes.**
No fresh yangson probe is run: the v242 probe results are reused
as the arbitration basis, exactly as v240 reused the v236 supply
for ipv6-under-VirtualPortGroup and v238 reused it for
ip-under-VirtualPortGroup. The class derivation in
gen_corpus_v244.py (same filter as the probe: range/enumeration,
no must/when, no union, leaf's defining module in the scoped
library, transp-distinct, minus NO_GO, subtree == ipv6) was run
pre-generation as a confirmation count on 2026-12-12
(derive_v244.py + derive_out.txt in hidden_files/v244probe/: an
in-memory transformation of the v242 generator — NO_GO replaced
by the three ucse ipv6 entries, the scope filter replaced by the
ipv6 scope) and derived **exactly 3 classes
(2 range / 1 enumeration), 3 SR/TE-eligible, 0 PRE_EXCLUDED** —
matching the probe. The 3 classes are:

- range, eligible: `ipv6/nd/ra/interval/interval_sec` uint16 4..65535
- range, eligible: `ipv6/nd/ra/specific-route/lifetime` uint32 0..4294967295
- enum, eligible: `ipv6/nd/ra/specific-route/preference` {High, Medium, Low}

SR/TE eligibility by the established rule (not key-target, no
choice/case ancestor, not a single-member enumeration): **3
classes** (all three; the enumeration has three members, so it
is not a single-member exclusion). The generator asserts 3 / 3.
The three ipv6 NO-GO classes of the probe (ipv6/nd/ns-interval,
ipv6/nd/reachable-time, ipv6/nd/router-preference) stay excluded;
the generator's NO_GO set is exactly those three ucse ipv6
entries of gen_corpus_v242.py (the scope filter keeps ipv6
only, so no other NO_GO entry can bind — note the filter is
split("/")[4] == "ipv6", so interface-native classes, whose split
element is their subtree name, cannot bind). Note the enum GO leaf
`specific-route/preference` is a DIFFERENT leaf from the NO-GO
`ipv6/nd/router-preference` (same enum values, different path):
the probe arbitrated the former GO and the latter NO-GO.
Scoped library UNMODIFIED (B1 stands).

## 2. Reservations (holdout first)

Interface list key is the interface name, whose schema type is a
**string pattern** (v242 §2). Train contexts: ucse names
**1/0/1, 1/0/2, 1/0/3** (VARIANT_CTXS rotation, the v242 pattern;
pid/ip dummy fields carried for non-name list keys). Holdout
context: name **1/0/24** ONLY — never in any train record
(asserted in-generator by the `1/0/24` marker check), with holdout
IP 10.244.0.1 (new for v244; the v243 tranche was RS-only and
carried no IP reservation, the last IP pool was v242's
10.242.0.1) and the disjoint holdout value pools of the
_values_for derivation. Holdout is generated BEFORE the train
parts; zero prompt overlap with any prior file is gated
in-generator and independently verified. Reserved holdout pools
(20,220 reserved-list interface facts, 2,300 reserved-hash
non-interface facts) stay holdout-only and are NOT used here —
reservations are fresh names/values only. Note: the interface
NAME values (1/0/1 etc.) coincide with the v93–v243 string-named
tranches' names, but every prompt carries the ucse list key and
full ucse/ipv6 path, so no prompt can collide with a v93–v243
record (gated by the dedupe check against every earlier file, as
always). Small-tranche note: with only 3 classes the IV and SR/TE
parts may fall under the per-part dev quota (26) and land wholly
or mostly in dev by the whole-group assign_splits discipline
(the v230/v240 precedent) — reported as it lands, never
hand-moved, never padded.

## 3. Generation (the v242 method, unchanged)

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
- Splits: per-part dev quota 26 (the v242 pattern). Prompt
  dedupe against every earlier split/part/holdout, gated
  in-generator; every batch independently verified by fresh
  checker code (verify_v244_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v244.py` (adapted from gen_corpus_v242.py;
disclosed adaptations: scope ucse interface-native subtrees →
ucse ipv6 subtree only (SCOPE_SUBTREE value, classes() filter
replaced from the DEFERRED_SUBTREES check to the != SCOPE_SUBTREE
check), NO_GO set replaced with the three ucse ipv6 entries of
gen_corpus_v242.py, class-count assertions 68/37 → 3/3, part
names iv_ucse/srte_ucse → iv_ucseipv6/srte_ucseipv6, holdout IP
10.242.0.1 → 10.244.0.1, finalize base-file set extended through
v243 (base loops cover through v234, v235 added no files, then
the v236–v243 additions explicitly), probe references stay v242
(whole-tree ucse probe, reused as the arbitration basis), RS
deferral v243 → v245, tranche 239 → 241, coverage dir
v242cov → v244cov; residual provenance texts — the docstring's
interface-native scope description, the class-table and finalize
blocker texts' deferred-subtree counts — corrected in the
adaptation, no labels changed).
The adapted generator is diffed against gen_corpus_v242.py
(normalizing the renamed tokens) before any generation; the only
differences are the intended version/scope/count changes above.
Verifiers: `verify_v244_common.py`, `verify_v244_holdout.py`,
`verify_v244_iv.py`, `verify_v244_srte.py` (adapted from the
v242 verifiers, same token changes; part names updated).

Corpus v1–v243 files are FROZEN. All v244 work lands as new
files: `gen_corpus_v244.py`, `corpus/parts_v244/`,
`corpus/instances_v244/`, `corpus/train_v244_additions.jsonl`,
`corpus/dev_v244_additions.jsonl`, `corpus/holdout_v244.jsonl`,
`corpus/BUILD_V244_LOG.md`, `corpus/manifest_v244_addendum.json`,
`verify_v244_*.py`.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP PM-only. The 11 ucse NO-GO classes
  of the v242 probe remain excluded (the three ipv6 ones via
  NO_GO here; the rest are outside this tranche's scope). Library
  unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST** (v235): Port-channel-subinterface ground
  stays blocked under the chain-only method, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train.

## 5. After v244

With v244 the ipv6-under-ucse classes have IV/SR/TE depth over
the v242 probe map (3 GO classes), completing all deferred ucse
subtrees and the ucse map. RS profiles over these classes follow
in v245 — noting the RS supply is very thin here (only 2 range
leaves, the third class being an enumeration; the standard RS
shape needs 24 leaf-disjoint train rules, so v245 will need the
small-supply pattern pushed further or a disclosed alternative —
that call belongs to the v245 plan, the v233/v240 §5 precedent).
What remains after that: the other remaining non-reserved
single-level interface list types (Serial, vmi, LISP, Multilink,
Vif, overlay and smaller types, same method; the subinterface
types carry the v235 PCS_PARENT_MUST risk), cross-family
compositions, or a planned companion-state methodology extension
for the Port-channel-subinterface ground. Training stays held
until Avinash says run it in chat; v244 records land in later
snapshots.
