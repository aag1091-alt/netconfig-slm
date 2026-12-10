# Corpus v204 plan — DEPTH tranche 201 (IV + SR/TE, /native/interface/Tunnel/ipv6 only)

Status: written 2026-12-10 BEFORE any v204 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v196 took the 40
interface-native Tunnel GO classes (IV/SR/TE) and v197 their RS
profiles; v198 took the first deferred protocol subtree (ospfv3,
103 classes) and v199 its RS profiles; v200 took isis (41 classes)
and v201 its RS profiles; v202 took ip (35 classes) and v203 its
RS profiles. This tranche takes the FOURTH and LAST of the
protocol subtrees v196 deferred: **ipv6 under Tunnel only**,
mirroring v202's ip-under-Tunnel tranche with the subtree changed
to ipv6. RS over these classes is deferred to v205 (the
v202→v203 pattern). This tranche launches NO training, spends $0,
and publishes nothing to Hugging Face — its records land in later
snapshots.

Baseline (counted on disk 2026-12-10, manifest accounting):
train 172,113 / dev 9,853 / holdouts 30,843; coverage strict
75,168 raw / 39,775 normalized (97.6% of the 77,026 goal).

## 1. Probe basis (reused from CORPUS_V196_PLAN.md §1, 2026-12-10, plus a v204 derivation confirmation)

The Tunnel slice of the /native/interface tree held 311
transp-distinct candidates. Probe (v196, unqualified-`interface`
encoding): **230 GO / 81 NO-GO / 0 PRE_EXCLUDED**. GO by subtree
included **ipv6 11**; the 190 protocol-subtree GO classes
(ospfv3 103, isis 41, ip 35, ipv6 11) were DEFERRED, not NO-GO.
v196 built the 40 interface-native classes; v197 their RS
profiles; v198/v199 built ospfv3; v200/v201 built isis;
v202/v203 built ip.

**Scope of this tranche: the 11 ipv6-under-Tunnel GO
classes.** No fresh yangson probe is run: the v196 probe results
are reused as the arbitration basis, exactly as v202 reused the
v196 GO supply for ip-under-Tunnel. The class derivation in
gen_corpus_v204.py (same filter as the probe: range/enumeration,
no must/when, no union, leaf's defining module in the scoped
library, transp-distinct, minus NO_GO, subtree == ipv6) was run
pre-generation as a confirmation count on 2026-12-10
(derive_v204.py + derive_out.txt in hidden_files/v204probe/: an
in-memory transformation of the v196 generator — NO_GO replaced
by the 14 Tunnel ipv6 entries, the deferred-subtree filter
replaced by the ipv6 scope filter) and derived **exactly 11
classes (9 range / 2 enumeration), 0 PRE_EXCLUDED** — matching
the probe. SR/TE eligibility by the established rule (not
key-target, no choice/case ancestor, not a single-member
enumeration): **10 classes** (ineligible: the 1 choice-ancestor
single-member enumeration ipv6/ospf/database-filter/all class).
The generator asserts 11 / 10. The 14 ipv6 NO-GO classes of the
probe (ipv6/dhcp/relay/source-interface/CEM-ACR, .../Loopback,
.../MFR, ipv6/flow/monitor-new/direction,
ipv6/flow/monitor-new/subtraffic, ipv6/nd/ns-interval,
ipv6/nd/reachable-time, ipv6/nd/router-preference,
ipv6/nhrp/responder/CEM-ACR, .../Loopback, .../MFR,
ipv6/ospf/authentication/ipsec/spi,
ipv6/ospf/encryption-config/ipsec/spi, ipv6/ospf/process/id)
stay excluded; the generator's NO_GO set is exactly those 14
Tunnel ipv6 entries of gen_corpus_v196.py (the scope filter
keeps ipv6 only, so no other NO_GO entry can bind — note the
filter is split("/")[4] == "ipv6"). Scoped library UNMODIFIED
(B1 stands).

The 11 classes (derive_out.txt): nd/ra/interval/interval_sec
(uint16 4..65535), nd/ra/specific-route/lifetime (uint32
0..4294967295), nd/ra/specific-route/preference (enum High/
Medium/Low), ospf/cost (uint16 1..65535), ospf/database-filter/
all (enum {out}, ineligible), ospf/dead-interval (uint16
1..65535), ospf/hello-interval (uint32 1..65535), ospf/
packet-size (uint32 576..10000), ospf/priority (uint8 0..255),
ospf/retransmit-interval (uint32 1..65535), ospf/transmit-delay
(uint32 1..65535).

## 2. Reservations (holdout first)

Interface list key is the interface name, whose schema type is
**uint32 range 0..2147483647** (v196 §2). Train contexts: Tunnel
names **1, 2, 3** (VARIANT_CTXS rotation, the v196 pattern;
pid/ip dummy fields carried for non-name list keys). Holdout
context: name **24** ONLY — never in any train record (asserted
in-generator by the `"name": 24` marker check), with holdout IP
10.204.0.1 (new for v204; the v202 10.202.0.1 pool is not
reused) and the disjoint holdout value pools of the
_values_for derivation. The `_dummy_for` integer-name rule of
v196 (context integer name for the `name` list key) carries over
unchanged. Holdout is generated BEFORE the train parts; zero
prompt overlap with any prior file is gated in-generator and
independently verified. Reserved holdout pools (20,220
reserved-list interface facts, 2,300 reserved-hash non-interface
facts) stay holdout-only and are NOT used here — reservations
are fresh names/values only.

## 3. Generation (the v202 method, unchanged)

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
- Splits: per-part dev quota 26 (the v202 pattern). Prompt
  dedupe against every earlier split/part/holdout, gated
  in-generator; every batch independently verified by fresh
  checker code (verify_v204_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v204.py` (adapted from gen_corpus_v202.py;
disclosed adaptations: scope subtree ip → ipv6, version
v202 → v204 throughout, NO_GO set replaced with the 14 ipv6
entries of the v196 generator's NO_GO, class-count assertions
35/27 → 11/10 (derivation confirmed pre-generation, §1), part
names iv_tunnelip/srte_tunnelip →
iv_tunnelipv6/srte_tunnelipv6, holdout IP 10.202.0.1 →
10.204.0.1, finalize base-file set extended with the v202–v203
additions, RS deferral v203 → v205, tranche 199 → 201, coverage
dir v202cov → v204cov). The adapted generator is diffed against
gen_corpus_v202.py (normalizing the renamed tokens) before any
generation; the only differences are the intended
version/scope/count changes above.
Verifiers: `verify_v204_common.py`, `verify_v204_holdout.py`,
`verify_v204_iv.py`, `verify_v204_srte.py` (adapted from the
v202 verifiers, same token changes; part names updated).

Corpus v1–v203 files are FROZEN. All v204 work lands as new
files: `gen_corpus_v204.py`, `corpus/parts_v204/`,
`corpus/instances_v204/`, `corpus/train_v204_additions.jsonl`,
`corpus/dev_v204_additions.jsonl`, `corpus/holdout_v204.jsonl`,
`corpus/BUILD_V204_LOG.md`, `corpus/manifest_v204_addendum.json`,
`verify_v204_*.py`.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP PM-only. The 81 Tunnel NO-GO classes
  of the v196 probe remain excluded (the 14 ipv6 ones via
  NO_GO here; the rest are outside this tranche's scope).
  Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train.

## 5. After v204

RS profiles over the 11 classes' range leaves (v205), then the
other non-reserved interface list types (same method),
cross-family compositions tranche 2+, or the held B1 library
extension. With v204 (+ v205 RS) the ipv6-under-Tunnel subtree
deferred in v196 is built, completing all four deferred Tunnel
protocol subtrees. Training stays held until Avinash says run
it in chat; v204 records land in later snapshots.
