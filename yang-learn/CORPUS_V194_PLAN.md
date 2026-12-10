# Corpus v194 plan — DEPTH tranche 191 (IV + SR/TE, /native/interface/Port-channel/ipv6 only)

Status: written 2026-12-10 BEFORE any v194 generation, by the hourly
self-check (netconfig-dataset-hourly-progress) under Avinash's
standing direction as clarified 2026-12-02: dataset generation runs
freely (the ONLY thing held is model TRAINING — $0 spend, no paid
jobs, no Hugging Face publishing); when path-meaning breadth is
exhausted, proceed into IV/SR/TE/RS DEPTH tranches by the established
method. Codex acts as coordinator/reviewer on the Muse Board;
generation never waits on the board. v186 took the 106
interface-native Port-channel GO classes (IV/SR/TE) and v187 their
RS profiles; v188/v189 built ospfv3, v190/v191 built isis,
v192/v193 built ip. This tranche takes the FOURTH and LAST of the
protocol subtrees v186 deferred: **ipv6 under Port-channel only**,
mirroring v192's ip-under-Port-channel tranche with the subtree
changed to ipv6. RS over these classes is deferred to v195 (the
v188→v189 / v190→v191 / v192→v193 pattern). This tranche launches
NO training, spends $0, and publishes nothing to Hugging Face — its
records land in later snapshots.

Baseline (counted on disk 2026-12-10, manifest accounting):
train 167,673 / dev 9,451 / holdouts 29,503; coverage strict
75,161 raw / 39,775 normalized (97.6% of the 77,026 goal).

## 1. Probe basis (reused from CORPUS_V186_PLAN.md §1, 2026-12-09, plus a v194 derivation confirmation)

The Port-channel slice of the /native/interface tree held 364
transp-distinct candidates. Probe (v186, unqualified-`interface`
encoding): **297 GO / 67 NO-GO / 1 PRE_EXCLUDED**. GO by subtree
included **ipv6 11**; the 191 protocol-subtree GO classes
(ospfv3 103, isis 42, ip 35, ipv6 11) were DEFERRED, not NO-GO.
v186 built the 106 interface-native classes; v187 their RS
profiles; v188/v189 ospfv3; v190/v191 isis; v192/v193 ip.

**Scope of this tranche: the 11 ipv6-under-Port-channel GO
classes.** No fresh yangson probe is run: the v186 probe results
are reused as the arbitration basis, exactly as v188 reused the
v186 GO supply for ospfv3-under-Port-channel, v190 reused it
for isis-under-Port-channel and v192 reused it for
ip-under-Port-channel. The class derivation in
gen_corpus_v194.py (same filter as the probe: range/enumeration,
no must/when, no union, leaf's defining module in the scoped
library, transp-distinct, minus NO_GO, subtree == ipv6) was run
pre-generation as a confirmation count on 2026-12-10
(derive_v194.py + derive_out.txt in hidden_files/v194probe/)
and derived **exactly 11 classes (9 range / 2 enumeration),
0 PRE_EXCLUDED** — matching the probe. SR/TE eligibility by the
established rule (not key-target, no choice/case ancestor, not a
single-member enumeration): **10 classes** (ineligible: the 1
choice-ancestor ospf database-filter/all class, a single-member
enumeration, which keeps IV depth only). The generator asserts
11 / 10. The classes are:

- `/native/interface/Port-channel/ipv6/nd/ra/interval/interval_sec` — uint16 range 4..65535, ELIG
- `/native/interface/Port-channel/ipv6/nd/ra/specific-route/lifetime` — uint32 range 0..4294967295, ELIG
- `/native/interface/Port-channel/ipv6/nd/ra/specific-route/preference` — enumeration {High, Medium, Low}, ELIG
- `/native/interface/Port-channel/ipv6/ospf/cost` — uint16 range 1..65535, ELIG
- `/native/interface/Port-channel/ipv6/ospf/database-filter/all` — enumeration {out}, choice, IV-only
- `/native/interface/Port-channel/ipv6/ospf/dead-interval` — uint16 range 1..65535, ELIG
- `/native/interface/Port-channel/ipv6/ospf/hello-interval` — uint32 range 1..65535, ELIG
- `/native/interface/Port-channel/ipv6/ospf/packet-size` — uint32 range 576..10000, ELIG
- `/native/interface/Port-channel/ipv6/ospf/priority` — uint8 range 0..255, ELIG
- `/native/interface/Port-channel/ipv6/ospf/retransmit-interval` — uint32 range 1..65535, ELIG
- `/native/interface/Port-channel/ipv6/ospf/transmit-delay` — uint32 range 1..65535, ELIG

The 11 ipv6 NO-GO classes of the probe
(ipv6/dhcp/relay/source-interface/CEM-ACR, .../Loopback,
.../MFR, ipv6/flow/monitor-new/direction,
ipv6/flow/monitor-new/subtraffic, ipv6/nd/ns-interval,
ipv6/nd/reachable-time, ipv6/nd/router-preference,
ipv6/ospf/authentication/ipsec/spi,
ipv6/ospf/encryption-config/ipsec/spi, ipv6/ospf/process/id)
stay excluded; the generator's NO_GO set is exactly those 11
Port-channel ipv6 entries of gen_corpus_v186.py (the scope
filter keeps ipv6 only, so no other NO_GO entry can bind — note
the filter is split("/")[4] == "ipv6", so ip classes, whose split
element is "ip", cannot bind). Scoped library UNMODIFIED (B1
stands).

## 2. Reservations (holdout first)

Interface list key is the interface name, whose schema type is
**uint32 range 1..512** (v186 §2). Train contexts: Port-channel
names **1, 2, 3** (VARIANT_CTXS rotation, the v186 pattern;
pid/ip dummy fields carried for non-name list keys). Holdout
context: name **24** ONLY — never in any train record (asserted
in-generator by the `"name": 24` marker check), with holdout IP
10.194.0.1 (new for v194; the v192 10.192.0.1 pool is not
reused) and the disjoint holdout value pools of the
_values_for derivation. The `_dummy_for` integer-name rule of
v178 (context integer name for the `name` list key) carries over
unchanged. Holdout is generated BEFORE the train parts; zero
prompt overlap with any prior file is gated in-generator and
independently verified. Reserved holdout pools (20,220
reserved-list interface facts, 2,300 reserved-hash non-interface
facts) stay holdout-only and are NOT used here — reservations
are fresh names/values only. Note: the interface NAME values
(1/2/3) coincide with the v178–v193 tranches' names, but every
prompt carries the Port-channel list key and full
Port-channel/ipv6 path, so no prompt can collide with a
v93–v193 record (gated by the dedupe check against every earlier
file, as always).

## 3. Generation (the v192 method, unchanged)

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
- Splits: per-part dev quota 26 (the v192 pattern). Prompt
  dedupe against every earlier split/part/holdout, gated
  in-generator; every batch independently verified by fresh
  checker code (verify_v194_*.py) before finalize.
- Batch order: holdout (batch 1, with generator + verifiers),
  IV (batch 2), SR/TE (batch 3), finalize (batch 4).
- Direct-to-main commits, NEVER a Co-Authored-By trailer; $0
  spend; no training; no Hugging Face publishing.

Generator: `gen_corpus_v194.py` (adapted from gen_corpus_v192.py;
disclosed adaptations: scope subtree ip → ipv6, version
v192 → v194 throughout, NO_GO set replaced with the 11 ipv6
entries of the v186 generator's NO_GO, class-count assertions
35/27 → 11/10 (derivation confirmed pre-generation, §1), part
names iv_portchannelip/srte_portchannelip →
iv_portchannelipv6/srte_portchannelipv6, holdout IP 10.192.0.1 →
10.194.0.1, finalize base-file set extended with the v192–v193
additions, RS deferral v193 → v195, tranche 189 → 191, coverage
dir v192cov → v194cov). The adapted generator is diffed against
gen_corpus_v192.py (normalizing the renamed tokens) before any
generation; the only differences are the intended
version/scope/count changes above.
Verifiers: `verify_v194_common.py`, `verify_v194_holdout.py`,
`verify_v194_iv.py`, `verify_v194_srte.py` (adapted from the
v192 verifiers, same token changes; part names updated).

Corpus v1–v193 files are FROZEN. All v194 work lands as new
files: `gen_corpus_v194.py`, `corpus/parts_v194/`,
`corpus/instances_v194/`, `corpus/train_v194_additions.jsonl`,
`corpus/dev_v194_additions.jsonl`, `corpus/holdout_v194.jsonl`,
`corpus/BUILD_V194_LOG.md`, `corpus/manifest_v194_addendum.json`,
`verify_v194_*.py`.

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP PM-only. The 67 Port-channel NO-GO
  classes of the v186 probe remain excluded (the 11 ipv6 ones via
  NO_GO here; the rest are outside this tranche's scope). Library
  unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train.

## 5. After v194

RS profiles over the 11 classes' range leaves (v195), then the
other non-reserved interface list types (same method),
cross-family compositions tranche 2+, or the held B1 library
extension. With v194 (+ v195 RS) the
ipv6-under-Port-channel subtree deferred in v186 is built, and
with it ALL FOUR deferred Port-channel protocol subtrees
(ospfv3, isis, ip, ipv6) are complete. No new training is
launched by this tranche; v194 records land in later snapshots.
