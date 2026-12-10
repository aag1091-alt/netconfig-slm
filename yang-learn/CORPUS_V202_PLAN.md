# Corpus v202 plan — DEPTH tranche 199 (IV + SR/TE, /native/interface/Tunnel/ip only)

Status: written 2026-12-10 BEFORE any v202 generation, by the hourly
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
and v201 its RS profiles. This tranche takes the THIRD of the
protocol subtrees v196 deferred: **ip under Tunnel only**,
mirroring v192's ip-under-Port-channel tranche and v200's
isis-under-Tunnel tranche with the subtree changed to ip.
RS over these classes is deferred to v203 (the v198→v199 /
v200→v201 pattern). This tranche launches NO training, spends $0,
and publishes nothing to Hugging Face — its records land in later
snapshots.

Baseline (counted on disk 2026-12-10, manifest accounting):
train 171,302 / dev 9,775 / holdouts 30,599; coverage strict
75,168 raw / 39,775 normalized (97.6% of the 77,026 goal).

## 1. Probe basis (reused from CORPUS_V196_PLAN.md §1, 2026-12-10, plus a v202 derivation confirmation)

The Tunnel slice of the /native/interface tree held 311
transp-distinct candidates. Probe (v196, unqualified-`interface`
encoding): **230 GO / 81 NO-GO / 0 PRE_EXCLUDED**. GO by subtree
included **ip 35**; the 190 protocol-subtree GO classes
(ospfv3 103, isis 41, ip 35, ipv6 11) were DEFERRED, not NO-GO.
v196 built the 40 interface-native classes; v197 their RS
profiles; v198/v199 built ospfv3; v200/v201 built isis.

**Scope of this tranche: the 35 ip-under-Tunnel GO
classes.** No fresh yangson probe is run: the v196 probe results
are reused as the arbitration basis, exactly as v198 reused the
v196 GO supply for ospfv3-under-Tunnel, v200 reused it for
isis-under-Tunnel and v192 reused the v186 GO supply for
ip-under-Port-channel. The class derivation in gen_corpus_v202.py
(same filter as the probe: range/enumeration, no must/when, no
union, leaf's defining module in the scoped library,
transp-distinct, minus NO_GO, subtree == ip) was run
pre-generation as a confirmation count on 2026-12-10
(derive_v202.py + derive_out.txt in hidden_files/v202probe/: an
in-memory transformation of the v196 generator — NO_GO replaced
by the 10 Tunnel ip entries, the deferred-subtree filter replaced
by the ip scope filter) and derived **exactly 35 classes
(35 range / 0 enumeration), 0 PRE_EXCLUDED** — matching the
probe and the v192 ip set's counts. SR/TE eligibility by the
established rule (not key-target, no choice/case ancestor, not a
single-member enumeration): **27 classes** (all range; ineligible:
the 6 choice-ancestor igmp helper-address/mroute-proxy classes,
the 1 key-target router-ospf message-digest-key/id class, and the
1 choice-ancestor router-ospf ttl-security/hops class — the v192
eligibility pattern). The generator asserts 35 / 27. The 10 ip
NO-GO classes of the probe (ip/dhcp/client/client-id/int-config/
CEM-ACR, .../Loopback, .../MFR, ip/flow/monitor-new/direction,
ip/flow/monitor-new/subtraffic, ip/igmp/filter,
ip/igmp/max-groups/count, ip/nhrp-v4/nhrp/responder/CEM-ACR,
.../Loopback, .../MFR) stay excluded; the generator's NO_GO set
is exactly those 10 Tunnel ip entries of gen_corpus_v196.py (the
scope filter keeps ip only, so no other NO_GO entry can bind —
note the filter is split("/")[4] == "ip", so ipv6 classes, whose
split element is "ipv6", cannot bind). The ipv6 protocol-subtree
GO classes (11) stay deferred. Scoped library UNMODIFIED
(B1 stands).

## 2. Reservations (holdout first)

Interface list key is the interface name, whose schema type is
**uint32 range 0..2147483647** (v196 §2). Train contexts: Tunnel
names **1, 2, 3** (VARIANT_CTXS rotation, the v196 pattern;
pid/ip dummy fields carried for non-name list keys). Holdout
context: name **24** ONLY — never in any train record (asserted
in-generator by the `"name": 24` marker check), with holdout IP
10.202.0.1 (new for v202; the v200 10.200.0.1 pool is not
reused) and the disjoint holdout value pools of the
_values_for derivation. The `_dummy_for` integer-name rule of
v196 (context integer name for the `name` list key) carries over
unchanged. Holdout is generated BEFORE the train parts; zero
prompt overlap with any prior file is gated in-generator and
independently verified. Reserved holdout pools (20,220
reserved-list interface facts, 2,300 reserved-hash non-interface
facts) stay holdout-only and are NOT used here — reservations
are fresh names/values only. Note: the interface NAME values
(1/2/3) coincide with the v178–v201 tranches' names, but every
prompt carries the Tunnel list key and full Tunnel/ip path,
so no prompt can collide with a v93–v201 record (gated by the
dedupe check against every earlier file, as always).

## 3. Generation (the v200 method, unchanged)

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
- Splits: per-part dev quota 26 (the v200 pattern). Prompt
  dedupe against every earlier split/part/holdout, gated
  in-generator; every batch independently verified by fresh
  checker code (verify_v202_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v202.py` (adapted from gen_corpus_v200.py;
disclosed adaptations: scope subtree isis → ip, version
v200 → v202 throughout, NO_GO set replaced with the 10 ip
entries of the v196 generator's NO_GO, class-count assertions
41/26 → 35/27 (derivation confirmed pre-generation, §1), part
names iv_tunnelisis/srte_tunnelisis →
iv_tunnelip/srte_tunnelip, holdout IP 10.200.0.1 →
10.202.0.1, finalize base-file set extended with the v200–v201
additions, RS deferral v201 → v203, tranche 197 → 199, coverage
dir v200cov → v202cov). The adapted generator is diffed against
gen_corpus_v200.py (normalizing the renamed tokens) before any
generation; the only differences are the intended
version/scope/count changes above.
Verifiers: `verify_v202_common.py`, `verify_v202_holdout.py`,
`verify_v202_iv.py`, `verify_v202_srte.py` (adapted from the
v200 verifiers, same token changes; part names updated).

Corpus v1–v201 files are FROZEN. All v202 work lands as new
files: `gen_corpus_v202.py`, `corpus/parts_v202/`,
`corpus/instances_v202/`, `corpus/train_v202_additions.jsonl`,
`corpus/dev_v202_additions.jsonl`, `corpus/holdout_v202.jsonl`,
`corpus/BUILD_V202_LOG.md`, `corpus/manifest_v202_addendum.json`,
`verify_v202_*.py`.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP PM-only. The 81 Tunnel NO-GO classes
  of the v196 probe remain excluded (the 10 ip ones via
  NO_GO here; the rest are outside this tranche's scope).
  Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train.

## 5. After v202

RS profiles over the 35 classes' range leaves (v203), then the
remaining deferred Tunnel protocol subtree (ipv6 — 11 GO
classes), the other non-reserved interface list types
(same method), cross-family compositions tranche 2+, or the
held B1 library extension. With v202 (+ v203 RS) the
ip-under-Tunnel subtree deferred in v196 is built. Training
stays held until Avinash says run it in chat; v202 records land
in later snapshots.
