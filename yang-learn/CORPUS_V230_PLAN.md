# Corpus v230 plan — DEPTH tranche 227 (IV + SR/TE, /native/interface/Loopback/isis only)

Status: written 2026-12-11 BEFORE any v230 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v226 took the 15
interface-native Loopback GO classes (IV/SR/TE) and v227 their RS
profiles; v228 took ospfv3 under Loopback (IV/SR/TE) and v229 its RS
profiles. This tranche takes the SECOND of the protocol subtrees
v226 deferred: **isis under Loopback only**, mirroring v220's
isis-under-Vlan tranche (itself mirroring v210/v200/v190) with the
list type changed — except that the Loopback isis slice is far
smaller than Vlan's (4 GO classes, not 42; most Loopback isis leaves
never arbitrated because their defining modules are absent from the
scoped library, the B1-class limitation disclosed in the v226 plan).
RS over these classes is deferred to v231 (the v228→v229 pattern).
This tranche launches NO training, spends $0, and publishes nothing
to Hugging Face — its records land in later snapshots.

Baseline (counted on disk 2026-12-11, manifest accounting):
train 184,180 / dev 10,889 / holdouts 34,469; coverage strict
75,182 raw / 39,775 normalized (97.6% of the 77,026 goal).

## 1. Probe basis (reused from CORPUS_V226_PLAN.md §1, 2026-12-11, plus a v230 derivation confirmation)

The Loopback slice of the /native/interface tree held 201
transp-distinct candidates. Probe (v226, unqualified-`interface`
encoding): **168 GO / 33 NO-GO / 0 PRE_EXCLUDED**. GO by subtree
included **isis 4**; the 153 protocol-subtree GO classes
(ospfv3 103, isis 4, ip 35, ipv6 11) were DEFERRED, not NO-GO.
v226 built the 15 interface-native classes; v227 their RS
profiles; v228/v229 built ospfv3.

**Scope of this tranche: the 4 isis-under-Loopback GO classes.**
No fresh yangson probe is run: the v226 probe results are reused
as the arbitration basis, exactly as v220 reused the v216 GO
supply for isis-under-Vlan and v228 reused the v226 supply for
ospfv3-under-Loopback. The class derivation in
gen_corpus_v230.py (same filter as the probe: range/enumeration,
no must/when, no union, leaf's defining module in the scoped
library, transp-distinct, minus NO_GO, subtree == isis) was run
pre-generation as a confirmation count on 2026-12-11
(derive_v230.py + derive_out.txt in hidden_files/v230probe/: an
in-memory transformation of the v226 generator — NO_GO replaced
by the six Loopback isis entries, the deferred-subtree filter
replaced by the isis scope filter) and derived **exactly 4
classes (1 range / 3 enumeration), 0 PRE_EXCLUDED** — matching
the probe. The four classes are:

- enum, key-target (IV only): `isis/authentication-lan/authentication/key-chain/levels` {level-1, level-2}
- enum, eligible: `isis/authentication-lan/authentication/mode/options` {md5, text}
- enum, eligible: `isis/circuit-type/levels` {level-1, level-1-2, level-2-only}
- range, eligible: `isis/ipv6/tag` uint32 1..4294967295

SR/TE eligibility by the established rule (not key-target, no
choice/case ancestor, not a single-member enumeration): **3
classes** (all but the key-target key-chain levels class). The
generator asserts 4 / 3. The six isis NO-GO classes of the probe
(authentication-lan mode/levels and send-only, ipv6 metric
levels, metric levels, prefix-attributes levels, and isis/tag)
stay excluded; the generator's NO_GO set is exactly those six
Loopback isis entries of gen_corpus_v226.py (the scope filter
keeps isis only, so no other NO_GO entry can bind). The ip / ipv6
protocol-subtree GO classes (46) stay deferred. Scoped library
UNMODIFIED (B1 stands).

## 2. Reservations (holdout first)

Interface list key is the interface name, whose schema type is
**uint32 range 0..2147483647** (v226 §2). Train contexts: Loopback
names **1, 2, 3** (VARIANT_CTXS rotation, the v226 pattern; pid/ip
dummy fields carried for non-name list keys). Holdout context:
name **24** ONLY — never in any train record (asserted
in-generator by the `"name": 24` marker check), with holdout IP
10.230.0.1 (new for v230; the v228 10.228.0.1 pool is not reused)
and the disjoint holdout value pools of the _values_for
derivation. The `_dummy_for` integer-name rule of v226 (context
integer name for the `name` list key) carries over unchanged.
Holdout is generated BEFORE the train parts; zero prompt overlap
with any prior file is gated in-generator and independently
verified. Reserved holdout pools (20,220 reserved-list interface
facts, 2,300 reserved-hash non-interface facts) stay holdout-only
and are NOT used here — reservations are fresh names/values only.
Note: the interface NAME values (1/2/3) coincide with the
v178–v229 tranches' names, but every prompt carries the Loopback
list key and full Loopback/isis path, so no prompt can collide
with a v93–v229 record (gated by the dedupe check against every
earlier file, as always).

## 3. Generation (the v228 method, unchanged)

- IV over all 4 classes (train: per class the _iv_cases_train
  rotation over 2 contexts; holdout: holdout pools, 1 bad +
  1 valid).
- SR/TE over the 3 eligible classes only: op rotation
  set/add/unset by class index, 4 variants per class; holdout 1
  scenario per class. SR/TE states use the corrected
  unqualified-interface encoding throughout (build_state _qkey).
- Verdicts ONLY from yangson against the scoped library; intended
  labels yangson disagrees with are DROPPED, never relabeled.
  SR/TE additionally apply-checked (v4 transparent applier).
- Splits: per-part dev quota 26 (the v228 pattern). Prompt
  dedupe against every earlier split/part/holdout, gated
  in-generator; every batch independently verified by fresh
  checker code (verify_v230_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v230.py` (adapted from gen_corpus_v228.py;
disclosed adaptations: scope Loopback ospfv3 subtree → Loopback
isis subtree only (SCOPE_SUBTREE value), NO_GO set replaced with
the six Loopback isis entries of gen_corpus_v226.py, class-count
assertions 103/67 → 4/3, part names
iv_loopbackospf/srte_loopbackospf → iv_loopbackisis/srte_loopbackisis,
holdout IP 10.228.0.1 → 10.230.0.1, finalize base-file set extended
through v229, probe references stay v226 (whole-tree Loopback
probe, reused as the arbitration basis), RS deferral v229 → v231,
tranche 225 → 227, coverage dir v228cov → v230cov; residual
provenance texts — the docstring's ospfv3 scope description, the
class-table and finalize blocker texts' deferred-subtree counts —
corrected in the adaptation, no labels changed).
The adapted generator is diffed against gen_corpus_v228.py
(normalizing the renamed tokens) before any generation; the only
differences are the intended version/scope/count changes above.
Verifiers: `verify_v230_common.py`, `verify_v230_holdout.py`,
`verify_v230_iv.py`, `verify_v230_srte.py` (adapted from the
v228 verifiers, same token changes; part names updated).

Corpus v1–v229 files are FROZEN. All v230 work lands as new
files: `gen_corpus_v230.py`, `corpus/parts_v230/`,
`corpus/instances_v230/`, `corpus/train_v230_additions.jsonl`,
`corpus/dev_v230_additions.jsonl`, `corpus/holdout_v230.jsonl`,
`corpus/BUILD_V230_LOG.md`, `corpus/manifest_v230_addendum.json`,
`verify_v230_*.py`.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP PM-only. The 33 Loopback NO-GO classes
  of the v226 probe remain excluded (the six isis ones via NO_GO
  here; the rest are outside this tranche's scope). Library
  unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train.

## 5. After v230

With v230 the isis-under-Loopback classes have IV/SR/TE depth over
the v226 probe map (4 GO classes). RS profiles over these classes
follow in v231 — noting the RS supply is thin here (only 1 range
leaf; the standard RS shape predicates over range leaves, so v231
may need a reduced profile shape or may fold isis RS into a later
combined tranche — that call belongs to the v231 plan, disclosed
there). What remains after that: the deferred Loopback protocol
subtrees (ip, then ipv6 — 46 GO classes), the other non-reserved
interface list types (Port-channel-subinterface deferred in
v216/v226 for its nested two-level list shape, same method where
it fits), cross-family compositions tranche 2+, or the held B1
library extension. Training stays held until Avinash says run it
in chat; v230 records land in later snapshots.
