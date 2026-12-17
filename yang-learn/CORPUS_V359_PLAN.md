# Corpus v359 plan — LANE B staging (RS, TWO supplies: ip-under-Vlan v222 ground residue + router l2vpn v63 ground residue, FULL pass under the CURRENT selection rule)

Status: written 2026-12-16 BEFORE any v359 generation, lane B
parallel-lane STAGING mode: all outputs land in the staging dir
`hidden_files/continuous-gen/staging/lane-b/v359/`; nothing is
written to `yang-learn/corpus/` and no git commit/push is made —
the coordinator copies the staged files in, re-runs the overlap
checker against the full on-disk corpus, and commits in version
order. Method: pyang facts only; yangson verdicts only vs the
scoped library UNMODIFIED (RS records carry
`validation: {tool: none}` per v23–v357 RS precedent — no yangson
arbitration applies to profile rules; base ranges are pyang
facts); fresh reserved holdout generated FIRST with zero prompt
overlap vs every earlier split/holdout/benchmark and vs the
v359 RS records, gated in-generator AND by an independent fresh
checker on the staged files; independent verification per
batch, 0 errors required; drops reported honestly, never
relabeled/padded. $0 spend. NO training, NO Hugging Face
publishing, NO dashboard/coverage refresh in this tranche.

WHY THESE SUPPLIES (machine-checked 2026-12-16, one supply per
probe process, hidden_files/v359probe/):

Supply A — ip-under-Vlan (ground v222): derive_v359a.py runs
the v222 derivation itself (the derive_v222.py in-memory
transformation of gen_corpus_v216.py: NO_GO replaced by the 7
Vlan ip entries, deferred-subtree filter replaced by the ip
scope filter), so the classes() table is the real pyang
chain-loaded table — NO wide-facts-cache fallback was needed
for this supply. It derives exactly 35 classes (35 range / 0
enumeration), matching the v222 plan. Era RS coverage parsed
machine-checked from gen_corpus_v223.py P_* constants (BASE-
relative): 24 distinct paths, all 24 present in the v222
table. Remaining range classes: 11. Eligible under the
CURRENT rule (single non-union range, width >= 6, not
previously RS-covered; key-target and choice-case classes
COUNT as eligible): all 11; excluded: 0. NOTE — brief
discrepancy, disclosed: the tranche brief stated 10 remaining
eligible / 1 width<6 excluded; the machine-checked derivation
finds NO width<6 class among the 11 remaining — the sole
width<6 class in the whole v222 ground is igmp version
(uint8 range 1..3), which v223 already RS-covered. Per the
brief's overriding FULL-SUPPLY + machine-checked-derivation
instructions, all 11 are taken; the coordinator may drop the
extra rule's 15 records at integration if its count stands.
After this tranche the ip-under-Vlan eligible RS supply is
EXHAUSTED under the current rule (24 v223 + 11 here = 35 of
35 range classes).

Supply B — router l2vpn (ground v63): derive_v359b.py
replicates the gen_corpus_v63.classes() filter over the pyang
wide-facts cache (the v345/v349/v353/v357 wide-facts-cache
fallback, disclosed; chain flags are not needed under the
current rule): exactly 120 classes — 65 range / 55
enumeration — matching the v63 plan §1 derivation (120 GO).
Era RS coverage parsed machine-checked from
gen_corpus_v64.py P_* constants: 34 distinct paths, all 34
present in the v63 table. Remaining range classes: 31.
Eligible under the CURRENT rule (range, single non-union
range, width >= 6, not previously RS-covered; key-target and
choice-case classes COUNT as eligible per the v46/v48
precedent): all 31; excluded: 0. After this tranche the
l2vpn eligible RS supply is EXHAUSTED under the current rule
(34 v64 + 31 here = 65 of 65 range classes; the 55
enumeration classes keep their v63 IV depth only).

Combined: 42 rules x 15 questions = 630 RS records, under
the ~2,000-record single-tranche bound, so the pass is NOT
split.

Baseline (verified 2026-12-16): corpus v357 complete; train
234,869 / dev 15,235 / holdouts 48,737; coverage 75,194 raw /
39,780 normalized (97.6%). This is a DEPTH tranche over leaves
already evidenced in v222/v63, so coverage is expected to
stay flat — the gain is RS depth, reported as such (the
coordinator confirms coverage at integration; no refresh is
run here).

## 1. Source paths (pyang facts, re-verified 2026-12-16)

Supply A — 11 range classes from the v222 classes() table, in
table order:

- `/native/interface/Vlan/ip/igmp/helper-address/udl/CEM-ACR` — uint8 range 0..255
- `/native/interface/Vlan/ip/igmp/helper-address/udl/Loopback` — uint32 range 0..2147483647
- `/native/interface/Vlan/ip/igmp/helper-address/udl/MFR` — uint32 range 0..2147483647
- `/native/interface/Vlan/ip/igmp/mroute-proxy/CEM-ACR` — uint8 range 0..255
- `/native/interface/Vlan/ip/igmp/mroute-proxy/Loopback` — uint32 range 0..2147483647
- `/native/interface/Vlan/ip/igmp/mroute-proxy/MFR` — uint32 range 0..2147483647
- `/native/interface/Vlan/ip/router-ospf/ospf/authentication-key/auth-type` — uint8 range 0..7
- `/native/interface/Vlan/ip/router-ospf/ospf/message-digest-key/id` — uint8 range 1..255
- `/native/interface/Vlan/ip/router-ospf/ospf/message-digest-key/md5/auth-type` — uint8 range 0..7
- `/native/interface/Vlan/ip/router-ospf/ospf/resync-timeout` — uint32 range 1..65535
- `/native/interface/Vlan/ip/router-ospf/ospf/ttl-security/hops` — uint8 range 1..254

Supply B — 31 range classes from the v63 classes() table, in
table order:

- `/native/l2vpn/evpn_cont/evpn-ethernet-segment/evpn/ethernet-segment/es-value` — uint16 range 1..65535
- `/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/evpn-instance-num` — uint16 range 1..65535
- `/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/point-to-point/vpws/context/service/source` — uint32 range 1..16777215
- `/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/point-to-point/vpws/context/service/target` — uint32 range 1..16777215
- `/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/vlan-aware/vpws/context/service/source` — uint32 range 1..16777215
- `/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/vlan-aware/vpws/context/service/target` — uint32 range 1..16777215
- `/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/vlan-based/vpws/context/service/source` — uint32 range 1..16777215
- `/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/vlan-based/vpws/context/service/target` — uint32 range 1..16777215
- `/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/vlan-bundle/vpws/context/service/source` — uint32 range 1..16777215
- `/native/l2vpn/evpn_cont/evpn-instance/evpn/instance/instance/vlan-bundle/vpws/context/service/target` — uint32 range 1..16777215
- `/native/l2vpn/evpn_cont/evpn/router-id/interface/CEM-ACR` — uint8 range 0..255
- `/native/l2vpn/evpn_cont/evpn/router-id/interface/Loopback` — uint32 range 0..2147483647
- `/native/l2vpn/evpn_cont/evpn/router-id/interface/MFR` — uint32 range 0..2147483647
- `/native/l2vpn/evpn_cont/l2-profile-service-type/evpn/profile/profile-name-list/vlan-aware/evi-base` — uint16 range 0..65535
- `/native/l2vpn/evpn_cont/l2-profile-service-type/evpn/profile/profile-name-list/vlan-aware/evi-id` — uint16 range 0..65535
- `/native/l2vpn/evpn_cont/l2-profile-service-type/evpn/profile/profile-name-list/vlan-aware/l2vni-base` — uint32 range 4096..16777215
- `/native/l2vpn/evpn_cont/l2-profile/evpn/profile/profile-name-list/evi-base` — uint16 range 0..65535
- `/native/l2vpn/evpn_cont/l2-profile/evpn/profile/profile-name-list/evi-id` — uint16 range 0..65535
- `/native/l2vpn/evpn_cont/l2-profile/evpn/profile/profile-name-list/l2vni-base` — uint32 range 4096..16777215
- `/native/l2vpn/vfi/context/member/ipv4/config-mem-vcid/mem-vcid` — uint32 range 1..4294967295
- `/native/l2vpn/vfi/context/member/pseudowire/pseudowire-number` — uint32 range 1..100000
- `/native/l2vpn/vfi/context/vpn/id` — uint32 range 1..4294967295
- `/native/l2vpn/xconnect/context/xc-Mode-config-xconnect/member/interface/priority` — uint8 range 0..16
- `/native/l2vpn/xconnect/context/xc-Mode-config-xconnect/member/interface/service-instance-config/circuit-type/priority` — uint8 range 0..16
- `/native/l2vpn/xconnect/context/xc-Mode-config-xconnect/member/interface/service-instance-config/priority` — uint8 range 0..16
- `/native/l2vpn/xconnect/context/xc-Mode-config-xconnect/member/interface/service-instance-config/service-instance-id` — uint16 range 1..8000
- `/native/l2vpn/xconnect/context/xc-Mode-config-xconnect/member/ipv4/config-ipv4/mem-vcid` — uint32 range 1..4294967295
- `/native/l2vpn/xconnect/context/xc-Mode-config-xconnect/member/pseudowire/pseudowire-group-priority/priority` — uint8 range 0..16
- `/native/l2vpn/xconnect/context/xc-Mode-config-xconnect/member/pseudowire/ipv4/mem-vcid` — uint32 range 1..4294967295
- `/native/l2vpn/xconnect/context/xc-Mode-config-xconnect/member/pseudowire/ipv4/priority` — uint8 range 0..16
- `/native/l2vpn/xconnect/context/xc-Mode-config-xconnect/member/pseudowire/pseudowire-number` — uint32 range 1..100000

Excluded (0 across both supplies): every remaining range
class in both grounds is a single non-union range with
width >= 6 (see the supply-A discrepancy note above).

Predicate vocabulary (v271 style): cap, floor, multiple,
exactly. Rule design (fixed BEFORE generation, deterministic):
predicate type rotates cap -> floor -> multiple -> exactly by
combined class index (supply A indices 0–10, supply B indices
11–41, each in table order); cap threshold = lo +
max(1, 3*span/5), floor threshold = lo + max(1, 2*span/5),
multiple = first multiplier of [1000, 500, 100, 50, 25, 10, 5,
4, 3, 2] with >=3 multiples and >=3 non-multiples in range
(fallback to cap when none qualifies — count disclosed in the
build log), exactly target = lo + span/2; the 15 question
values per rule follow the fixed in-range patterns emitted
into gen_corpus_v359.py (threshold, threshold-1, threshold+1,
bounds, quartiles and midpoints; multiples/non-multiples
spread for multiple rules). Every tested value lies inside
the leaf's base schema range — the profile is always the
stricter constraint. No pair rules in this tranche (the v271
precedent). Every profile targets DISTINCT leaves within
itself (the v23 guard).

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (highest committed
on disk = P1786, verified by a corpus-wide scan). v359 train
= **P1805–P1815** (11 profiles: supply A P1805–P1807 = 4+4+3
rules = 11 rules; supply B P1808–P1815 = 7 profiles of 4
rules + 1 profile of 3 rules = 31 rules; 42 rules total, in
§1 table order within each supply); v359 holdout =
**P1816/P1817** (reserved — never in any train/dev record;
the generator asserts this). Shape follows the supply (the
v341 final-pass precedent): no leaf is reused to pad the
tranche and no ineligible leaf is admitted to fill it.

Holdout profiles (2 x 4 rules x 15 = 120 total across both
supplies; generated FIRST; P1816 re-predicates the first 4
supply-A leaves and P1817 the first 4 supply-B leaves, each
with the NEXT predicate type in the rotation from its train
rule, a different threshold and different question values —
the v23 precedent — so holdout prompts are disjoint from
train prompts by construction as well as by the zero-overlap
gate).

## 3. Batch order

0. This plan (written before generating).
1. **Holdout-v359** — RS from P1816/P1817 only, split
   `held_out_v359`, zero prompt overlap against every v1–v357
   file, gated in-generator.
2. **RS v359 residue (both supplies)** — profiles
   P1805–P1815 (part `rs_v359_residue`), prompt-deduped
   against ALL prior files + holdout-v359.
3. **Finalize (staging)** — additions assembly into the staging
   dir, manifest_v359_addendum.json, BUILD_V359_LOG.md
   completion. NO corpus write, NO git commit/push, NO
   coverage refresh.

Split quota: the v318/v341 precedent sets the RS split quota
to the rule count (42 rules -> quota 42), so the realized
split is expected to be about train 588 / dev 42 (scenario
groups are 5-question blocks; the first groups in hash order
fill the dev quota).

Generator: `gen_corpus_v359.py` in hidden_files/v359probe/
(adapted from the v345 generator template — same RS method —
with output paths redirected to the staging dir,
version/profile/part tokens updated, the 42 residue paths
and fixed rule specs of §1/§2 baked in as explicit literals,
split quota 42, and finalize rewritten to stage the
additions + manifest without corpus writes or coverage runs).
Verifiers: `verify_v359_common.py`, `verify_v359_rs.py`,
`verify_v359_holdout.py` in hidden_files/v359probe/
(adapted from the v345 verifiers, re-pointed at the staged
files; the RS verifier's profile set is {P1805..P1815} and
the holdout verifier's is {P1816, P1817}).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson
  library -> PM-only. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST**: remains in force for
  L2LISP-subinterface and MFR-subinterface — never touched.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).
