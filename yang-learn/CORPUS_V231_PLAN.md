# Corpus v231 plan — DEPTH tranche 228 (IV + SR/TE, /native/interface/Loopback/ip only)

Status: written 2026-12-11 BEFORE any v231 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v226 took the 15
interface-native Loopback GO classes (IV/SR/TE) and v227 their RS
profiles; v228 took ospfv3 under Loopback (IV/SR/TE) and v229 its RS
profiles; v230 took isis under Loopback (IV/SR/TE, 4 classes). This
tranche takes the THIRD of the protocol subtrees v226 deferred:
**ip under Loopback only**, mirroring v230's isis-under-Loopback
tranche with the subtree changed. RS over these classes is
deferred to v232 (the v228→v229 pattern).
This tranche launches NO training, spends $0, and publishes nothing
to Hugging Face — its records land in later snapshots.

Baseline (counted on disk 2026-12-11, manifest accounting):
train 184,180 / dev 10,933 / holdouts 34,483; coverage strict
75,182 raw / 39,775 normalized (97.6% of the 77,026 goal).

## 0. The v231 RS question (methodology call, disclosed)

The v230 plan §5 deferred RS profiles over the isis-under-Loopback
classes to v231, flagging the thin supply. That call is now made:
the isis-under-Loopback supply is exactly **1 range leaf**
(`isis/ipv6/tag`); the established RS shape predicates over range
leaves with four DISTINCT leaves per profile (the v23 P32
collision lesson) and 24 leaf-disjoint train rules in the standard
tranche. One leaf cannot fill even one profile under that guard
without re-predicating the same leaf in every rule — near-duplicate
prompts, not depth. A standalone isis RS tranche is therefore NOT
built; the single range leaf keeps its v230 IV/SR/TE depth, and
this tranche proceeds to the next frontier in the v230 §5 order:
the deferred Loopback protocol subtrees (ip, then ipv6). This is
the loop's delegated methodology judgment, disclosed here and in
the build log — not a blocker for Avinash.

## 1. Probe basis (reused from CORPUS_V226_PLAN.md §1, 2026-12-11, plus a v231 derivation confirmation)

The Loopback slice of the /native/interface tree held 201
transp-distinct candidates. Probe (v226, unqualified-`interface`
encoding): **168 GO / 33 NO-GO / 0 PRE_EXCLUDED**. GO by subtree
included **ip 35**; the 153 protocol-subtree GO classes
(ospfv3 103, isis 4, ip 35, ipv6 11) were DEFERRED, not NO-GO.
v226 built the 15 interface-native classes; v227 their RS
profiles; v228/v229 built ospfv3; v230 built isis.

**Scope of this tranche: the 35 ip-under-Loopback GO classes.**
No fresh yangson probe is run: the v226 probe results are reused
as the arbitration basis, exactly as v230 reused the v226 supply
for isis-under-Loopback and v228 reused it for
ospfv3-under-Loopback. The class derivation in
gen_corpus_v231.py (same filter as the probe: range/enumeration,
no must/when, no union, leaf's defining module in the scoped
library, transp-distinct, minus NO_GO, subtree == ip) was run
pre-generation as a confirmation count on 2026-12-11
(derive_v231.py + derive_out.txt in hidden_files/v231probe/: an
in-memory transformation of the v230 generator — NO_GO replaced
by the seven Loopback ip entries, the scope filter replaced by
the ip scope) and derived **exactly 35 classes (35 range /
0 enumeration), 27 SR/TE-eligible, 0 PRE_EXCLUDED** — matching
the probe. The 8 ineligible classes are the 6 choice-ancestor
igmp helper-address/mroute-proxy interface-name leaves, the
key-target message-digest-key id leaf, and the choice-ancestor
ttl-security hops leaf (all keep IV depth only, the established
precedent).

SR/TE eligibility by the established rule (not key-target, no
choice/case ancestor, not a single-member enumeration): **27
classes**. The generator asserts 35 / 27. The seven ip NO-GO
classes of the probe (dhcp client-id int-config CEM-ACR /
Loopback / MFR, flow monitor-new direction / subtraffic, igmp
filter, igmp max-groups count) stay excluded; the generator's
NO_GO set is exactly those seven Loopback ip entries of
gen_corpus_v226.py (the scope filter keeps ip only, so no other
NO_GO entry can bind). The ipv6 protocol-subtree GO classes (11)
stay deferred. Scoped library UNMODIFIED (B1 stands).

## 2. Reservations (holdout first)

Interface list key is the interface name, whose schema type is
**uint32 range 0..2147483647** (v226 §2). Train contexts: Loopback
names **1, 2, 3** (VARIANT_CTXS rotation, the v226 pattern; pid/ip
dummy fields carried for non-name list keys). Holdout context:
name **24** ONLY — never in any train record (asserted
in-generator by the `"name": 24` marker check), with holdout IP
10.231.0.1 (new for v231; the v230 10.230.0.1 pool is not reused)
and the disjoint holdout value pools of the _values_for
derivation. The `_dummy_for` integer-name rule of v226 (context
integer name for the `name` list key) carries over unchanged.
Holdout is generated BEFORE the train parts; zero prompt overlap
with any prior file is gated in-generator and independently
verified. Reserved holdout pools (20,220 reserved-list interface
facts, 2,300 reserved-hash non-interface facts) stay holdout-only
and are NOT used here — reservations are fresh names/values only.
Note: the interface NAME values (1/2/3) coincide with the
v178–v230 tranches' names, but every prompt carries the Loopback
list key and full Loopback/ip path, so no prompt can collide
with a v93–v230 record (gated by the dedupe check against every
earlier file, as always).

## 3. Generation (the v228 method, unchanged)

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
- Splits: per-part dev quota 26 (the v228 pattern). Prompt
  dedupe against every earlier split/part/holdout, gated
  in-generator; every batch independently verified by fresh
  checker code (verify_v231_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v231.py` (adapted from gen_corpus_v230.py;
disclosed adaptations: scope Loopback isis subtree → Loopback
ip subtree only (SCOPE_SUBTREE value), NO_GO set replaced with
the seven Loopback ip entries of gen_corpus_v226.py, class-count
assertions 4/3 → 35/27, part names
iv_loopbackisis/srte_loopbackisis → iv_loopbackip/srte_loopbackip,
holdout IP 10.230.0.1 → 10.231.0.1, finalize base-file set extended
through v230, probe references stay v226 (whole-tree Loopback
probe, reused as the arbitration basis), RS deferral v231 → v232,
tranche 227 → 228, coverage dir v230cov → v231cov; residual
provenance texts — the docstring's isis scope description, the
class-table and finalize blocker texts' deferred-subtree counts —
corrected in the adaptation, no labels changed).
The adapted generator is diffed against gen_corpus_v230.py
(normalizing the renamed tokens) before any generation; the only
differences are the intended version/scope/count changes above.
Verifiers: `verify_v231_common.py`, `verify_v231_holdout.py`,
`verify_v231_iv.py`, `verify_v231_srte.py` (adapted from the
v230 verifiers, same token changes; part names updated).

Corpus v1–v230 files are FROZEN. All v231 work lands as new
files: `gen_corpus_v231.py`, `corpus/parts_v231/`,
`corpus/instances_v231/`, `corpus/train_v231_additions.jsonl`,
`corpus/dev_v231_additions.jsonl`, `corpus/holdout_v231.jsonl`,
`corpus/BUILD_V231_LOG.md`, `corpus/manifest_v231_addendum.json`,
`verify_v231_*.py`.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP PM-only. The 33 Loopback NO-GO classes
  of the v226 probe remain excluded (the seven ip ones via NO_GO
  here; the rest are outside this tranche's scope). Library
  unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train.

## 5. After v231

With v231 the ip-under-Loopback classes have IV/SR/TE depth over
the v226 probe map (35 GO classes). RS profiles over these
classes follow in v232 (35 range leaves — ample supply for the
standard 24-rule shape). What remains after that: the deferred
Loopback protocol subtree ipv6 (11 GO classes), the other
non-reserved interface list types (Port-channel-subinterface
deferred in v216/v226 for its nested two-level list shape, same
method where it fits), cross-family compositions tranche 2+, or
the held B1 library extension. Training stays held until Avinash
says run it in chat; v231 records land in later snapshots.
