# Corpus v233 plan — DEPTH tranche 230 (IV + SR/TE, /native/interface/Loopback/ipv6 only)

Status: written 2026-12-11 BEFORE any v233 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v226 took the 15
interface-native Loopback GO classes (IV/SR/TE) and v227 their RS
profiles; v228 took ospfv3 under Loopback (IV/SR/TE) and v229 its RS
profiles; v230 took isis under Loopback (IV/SR/TE, 4 classes); v231
took ip under Loopback (IV/SR/TE) and v232 its RS profiles. This
tranche takes the FOURTH and LAST of the protocol subtrees v226
deferred: **ipv6 under Loopback only**, mirroring v224's
ipv6-under-Vlan tranche (itself mirroring v214/v204) with the list
type changed. RS over these classes is deferred to v234 (the
v231→v232 pattern).
This tranche launches NO training, spends $0, and publishes nothing
to Hugging Face — its records land in later snapshots.

Baseline (counted on disk 2026-12-11, manifest accounting):
train 184,991 / dev 11,011 / holdouts 34,727; coverage strict
75,182 raw / 39,775 normalized (97.6% of the 77,026 goal).

## 1. Probe basis (reused from CORPUS_V226_PLAN.md §1, 2026-12-11, plus a v233 derivation confirmation)

The Loopback slice of the /native/interface tree held 201
transp-distinct candidates. Probe (v226, unqualified-`interface`
encoding): **168 GO / 33 NO-GO / 0 PRE_EXCLUDED**. GO by subtree
included **ipv6 11**; the 153 protocol-subtree GO classes
(ospfv3 103, isis 4, ip 35, ipv6 11) were DEFERRED, not NO-GO.
v226 built the 15 interface-native classes; v227 their RS
profiles; v228/v229 built ospfv3; v230 built isis; v231/v232 built ip.

**Scope of this tranche: the 11 ipv6-under-Loopback GO classes.**
No fresh yangson probe is run: the v226 probe results are reused
as the arbitration basis, exactly as v231 reused the v226 supply
for ip-under-Loopback and v224 reused the v216 supply for
ipv6-under-Vlan. The class derivation in
gen_corpus_v233.py (same filter as the probe: range/enumeration,
no must/when, no union, leaf's defining module in the scoped
library, transp-distinct, minus NO_GO, subtree == ipv6) was run
pre-generation as a confirmation count on 2026-12-11
(derive_v233.py + derive_out.txt in hidden_files/v233probe/: an
in-memory transformation of the v231 generator — NO_GO replaced
by the 11 Loopback ipv6 entries, the scope filter replaced by
the ipv6 scope) and derived **exactly 11 classes
(9 range / 2 enumeration), 10 SR/TE-eligible, 0 PRE_EXCLUDED** — matching
the probe. The 11 classes are:

- range, eligible: `ipv6/nd/ra/interval/interval_sec` uint16 4..65535
- range, eligible: `ipv6/nd/ra/specific-route/lifetime` uint32 0..4294967295
- enum, eligible: `ipv6/nd/ra/specific-route/preference` {High, Medium, Low}
- range, eligible: `ipv6/ospf/cost` uint16 1..65535
- enum, ineligible (choice, single-member): `ipv6/ospf/database-filter/all` {out}
- range, eligible: `ipv6/ospf/dead-interval` uint16 1..65535
- range, eligible: `ipv6/ospf/hello-interval` uint32 1..65535
- range, eligible: `ipv6/ospf/packet-size` uint32 576..10000
- range, eligible: `ipv6/ospf/priority` uint8 0..255
- range, eligible: `ipv6/ospf/retransmit-interval` uint32 1..65535
- range, eligible: `ipv6/ospf/transmit-delay` uint32 1..65535

SR/TE eligibility by the established rule (not key-target, no
choice/case ancestor, not a single-member enumeration): **10
classes** (all but the single-member choice-ancestor enumeration
ospf/database-filter/all, which keeps IV depth only). The
generator asserts 11 / 10. The 11 ipv6 NO-GO classes of the probe
(ipv6/dhcp/relay/source-interface CEM-ACR / Loopback / MFR,
ipv6/flow/monitor-new direction / subtraffic, ipv6/nd/ns-interval,
ipv6/nd/reachable-time, ipv6/nd/router-preference,
ipv6/ospf/authentication/ipsec/spi,
ipv6/ospf/encryption-config/ipsec/spi, ipv6/ospf/process/id) stay
excluded; the generator's NO_GO set is exactly those 11 Loopback ipv6
entries of gen_corpus_v226.py (the scope filter keeps ipv6 only, so
no other NO_GO entry can bind — note the filter is
split("/")[4] == "ipv6", so ip classes, whose split element is
"ip", cannot bind). Scoped library UNMODIFIED (B1 stands).

## 2. Reservations (holdout first)

Interface list key is the interface name, whose schema type is
**uint32 range 0..2147483647** (v226 §2). Train contexts: Loopback
names **1, 2, 3** (VARIANT_CTXS rotation, the v226 pattern; pid/ip
dummy fields carried for non-name list keys). Holdout context:
name **24** ONLY — never in any train record (asserted
in-generator by the `"name": 24` marker check), with holdout IP
10.233.0.1 (new for v233; the v232 10.232.0.1 pool is not reused —
v232 was RS-only and carried no IP reservation, the last IP pool
was v231's 10.231.0.1) and the disjoint holdout value pools of the
_values_for derivation. The `_dummy_for` integer-name rule of v226
(context integer name for the `name` list key) carries over
unchanged. Holdout is generated BEFORE the train parts; zero
prompt overlap with any prior file is gated in-generator and
independently verified. Reserved holdout pools (20,220
reserved-list interface facts, 2,300 reserved-hash non-interface
facts) stay holdout-only and are NOT used here — reservations are
fresh names/values only. Note: the interface NAME values (1/2/3)
coincide with the v178–v232 tranches' names, but every prompt
carries the Loopback list key and full Loopback/ipv6 path, so no
prompt can collide with a v93–v232 record (gated by the dedupe
check against every earlier file, as always).

## 3. Generation (the v231 method, unchanged)

- IV over all 11 classes (train: per class the _iv_cases_train
  rotation over 2 contexts; holdout: holdout pools, 1 bad +
  1 valid).
- SR/TE over the 10 eligible classes only: op rotation
  set/add/unset by class index, 4 variants per class; holdout 1
  scenario per class. SR/TE states use the corrected
  unqualified-interface encoding throughout (build_state _qkey).
- Verdicts ONLY from yangson against the scoped library; intended
  labels yangson disagrees with are DROPPED, never relabeled.
  SR/TE additionally apply-checked (v4 transparent applier).
- Splits: per-part dev quota 26 (the v231 pattern). Prompt
  dedupe against every earlier split/part/holdout, gated
  in-generator; every batch independently verified by fresh
  checker code (verify_v233_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v233.py` (adapted from gen_corpus_v231.py;
disclosed adaptations: scope Loopback ip subtree → Loopback ipv6
subtree only (SCOPE_SUBTREE value), NO_GO set replaced with the
11 Loopback ipv6 entries of gen_corpus_v226.py, class-count
assertions 35/27 → 11/10, part names
iv_loopbackip/srte_loopbackip → iv_loopbackipv6/srte_loopbackipv6,
holdout IP 10.231.0.1 → 10.233.0.1, finalize base-file set extended
through v232, probe references stay v226 (whole-tree Loopback
probe, reused as the arbitration basis), RS deferral v232 → v234,
tranche 228 → 230, coverage dir v231cov → v233cov; residual
provenance texts corrected in the adaptation, no labels changed).
The adapted generator is diffed against gen_corpus_v231.py
(normalizing the renamed tokens) before any generation; the only
differences are the intended version/scope/count changes above.
Verifiers: `verify_v233_common.py`, `verify_v233_holdout.py`,
`verify_v233_iv.py`, `verify_v233_srte.py` (adapted from the
v231 verifiers, same token changes; part names updated).

Corpus v1–v232 files are FROZEN. All v233 work lands as new
files: `gen_corpus_v233.py`, `corpus/parts_v233/`,
`corpus/instances_v233/`, `corpus/train_v233_additions.jsonl`,
`corpus/dev_v233_additions.jsonl`, `corpus/holdout_v233.jsonl`,
`corpus/BUILD_V233_LOG.md`, `corpus/manifest_v233_addendum.json`,
`verify_v233_*.py`.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP PM-only. The 33 Loopback NO-GO classes
  of the v226 probe remain excluded (the 11 ipv6 ones via NO_GO
  here; the rest are outside this tranche's scope). Library
  unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train.

## 5. After v233

With v233 the ipv6-under-Loopback classes have IV/SR/TE depth over
the v226 probe map (11 GO classes). RS profiles over these classes
follow in v234 — noting the RS supply is thin here (only 9 range
leaves; the standard RS shape needs 24 leaf-disjoint train rules,
so v234 may need a reduced profile shape or may fold ipv6 RS into
a later combined tranche — that call belongs to the v234 plan,
disclosed there, the v231 §0 precedent). With v233 (+ v234 RS or
its disclosed alternative) the ipv6-under-Loopback subtree deferred
in v226 is built, completing all four deferred Loopback protocol
subtrees and the Loopback map. What remains after that: the other
non-reserved interface list types (Port-channel-subinterface
deferred in v216/v226 for its nested two-level list shape, same
method where it fits), cross-family compositions tranche 2+, or
the held B1 library extension. Training stays held until Avinash
says run it in chat; v233 records land in later snapshots.
