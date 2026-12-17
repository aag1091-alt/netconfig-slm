# Corpus v353 plan — LANE D staging (RS, router OSPF v57 ground residue, FULL pass under the CURRENT selection rule)

Status: written 2026-12-16 BEFORE any v353 generation, lane D
parallel-lane STAGING mode: all outputs land in the staging dir
`hidden_files/continuous-gen/staging/lane-d/v353/`; nothing is
written to `yang-learn/corpus/` and no git commit/push is made —
the coordinator copies the staged files in, re-runs the overlap
checker against the full on-disk corpus, and commits in version
order. Method: pyang facts only; yangson 1.7.9 verdicts only vs
the scoped library UNMODIFIED (RS records carry
`validation: {tool: none}` per v23–v349 RS precedent — no yangson
arbitration applies to profile rules; base ranges are pyang
facts); fresh reserved holdout generated FIRST with zero prompt
overlap vs every earlier split/holdout/benchmark and vs the
v353 RS records, gated in-generator AND by an independent fresh
checker on the staged files; independent verification per
batch, 0 errors required; drops reported honestly, never
relabeled/padded. $0 spend. NO training, NO Hugging Face
publishing, NO dashboard/coverage refresh in this tranche.

WHY THIS SUPPLY (machine-checked 2026-12-16, derive_v353.py +
derive_out.txt + selected_v353.json in hidden_files/v353probe/,
one supply probed per process; the derivation replicates the
gen_corpus_v57.classes() filter over the pyang wide-facts cache
— the wide-facts-cache fallback of the v345/v349 derivations,
since the chain flags are not needed under the current rule):
the v57 ground generator's classes() table holds exactly 165
classes — 114 range / 51 enumeration — matching the v57 plan §1
derivation (338 candidates minus the 172 NO-GO classes and the
1 v4 class). The era RS pass (v58) covered 34 distinct range
paths (parsed machine-checked from the gen_corpus_v58.py P_*
path constants; all 34 present in the v57 table). Under the
CURRENT selection rule — single (non-union) ranges with width
at least 6, not previously RS-covered, with key-target and
choice-case range classes COUNTING as eligible (the v46/v48
precedent and the v337–v349 derivations; the v57-era plain-only
convention is NOT applied) — 79 of the remaining 80 range
classes are eligible and 1 is excluded (the
`default-information/originate/metric-type` class, whose type
text carries two range clauses — `ios-types:ospf-metric-type
range 1..2 -> uint32 range 1..2` — so it is not a single range;
its width 1 would also fail). Each of the 79 was re-verified
present in the cached wide facts with type identical to the
classes() table and must/when-free. 79 rules x 15 questions =
1,185 RS records, under the ~2,000-record single-tranche
bound, so the pass is NOT split. After this tranche the
eligible RS supply of the v57 router-OSPF ground is EXHAUSTED
under the current rule (34 v58 + 79 here = 113 of 114 range
classes RS-covered; the 1 metric-type class stays
rule-excluded and the 51 enumeration classes keep their v57
IV depth only).

Baseline (verified 2026-12-16): corpus v349 complete; train
226,454 / dev 14,620 / holdouts 47,777; coverage 75,194 raw /
39,780 normalized (97.6%). This is a DEPTH tranche over leaves
already evidenced in v57, so coverage is expected to stay
flat — the gain is RS depth, reported as such (the coordinator
confirms coverage at integration; no refresh is run here).

## 1. Source paths (pyang facts, re-verified 2026-12-16)

79 range classes selected from the v57 classes() table, in
table order (the derivation's sorted-facts order is the
classes() order). All paths are under
`/native/router/router-ospf`.

- `/native/router/router-ospf/ospf/process-id/area/virtual-link/authentication-key/auth-type` — uint8 range 0..7
- `/native/router/router-ospf/ospf/process-id/area/virtual-link/message-digest-key/id` — uint8 range 1..255
- `/native/router/router-ospf/ospf/process-id/area/virtual-link/message-digest-key/md5/auth-type` — uint8 range 0..7
- `/native/router/router-ospf/ospf/process-id/area/virtual-link/ttl-security/hops` — uint8 range 1..254
- `/native/router/router-ospf/ospf/process-id/default-information/originate/metric` — uint32 range 1..16777214
- `/native/router/router-ospf/ospf/process-id/distance/distance-ip-wildcard/distance` — uint32 range 1..255
- `/native/router/router-ospf/ospf/process-id/distribute-list/access-list/access-list-out-protocols/ospf/process-id` — uint16 range 1..65535
- `/native/router/router-ospf/ospf/process-id/distribute-list/prefix-list/prefix-list-out-protocols/ospf/process-id` — uint16 range 1..65535
- `/native/router/router-ospf/ospf/process-id/fast-reroute/per-prefix/remote-lfa/area/maximum-cost` — uint32 range 1..16777214
- `/native/router/router-ospf/ospf/process-id/fast-reroute/per-prefix/remote-lfa/maximum-cost` — uint32 range 1..16777214
- `/native/router/router-ospf/ospf/process-id/fast-reroute/per-prefix/tie-break/broadcast-interface-disjoint/index` — uint8 range 1..255
- `/native/router/router-ospf/ospf/process-id/fast-reroute/per-prefix/tie-break/downstream/index` — uint8 range 1..255
- `/native/router/router-ospf/ospf/process-id/fast-reroute/per-prefix/tie-break/interface-disjoint/index` — uint8 range 1..255
- `/native/router/router-ospf/ospf/process-id/fast-reroute/per-prefix/tie-break/linecard-disjoint/index` — uint8 range 1..255
- `/native/router/router-ospf/ospf/process-id/fast-reroute/per-prefix/tie-break/lowest-metric/index` — uint8 range 1..255
- `/native/router/router-ospf/ospf/process-id/fast-reroute/per-prefix/tie-break/node-protecting/index` — uint8 range 1..255
- `/native/router/router-ospf/ospf/process-id/fast-reroute/per-prefix/tie-break/primary-path/index` — uint8 range 1..255
- `/native/router/router-ospf/ospf/process-id/fast-reroute/per-prefix/tie-break/secondary-path/index` — uint8 range 1..255
- `/native/router/router-ospf/ospf/process-id/fast-reroute/per-prefix/tie-break/srlg/index` — uint8 range 1..255
- `/native/router/router-ospf/ospf/process-id/flex-algo/number` — uint32 range 128..255
- `/native/router/router-ospf/ospf/process-id/max-lsa/max-lsa-options/ignore-count` — uint32 range 1..65534
- `/native/router/router-ospf/ospf/process-id/max-lsa/max-lsa-options/ignore-time` — uint32 range 1..17895
- `/native/router/router-ospf/ospf/process-id/max-lsa/max-lsa-options/reset-time` — uint32 range 2..35791
- `/native/router/router-ospf/ospf/process-id/max-metric/router-lsa/external-lsa/metric` — uint32 range 1..16777214
- `/native/router/router-ospf/ospf/process-id/max-metric/router-lsa/on-startup/time` — uint32 range 5..86400
- `/native/router/router-ospf/ospf/process-id/max-metric/router-lsa/summary-lsa/metric` — uint32 range 1..16777214
- `/native/router/router-ospf/ospf/process-id/mpls/traffic-eng/mesh-group/id` — uint32 range 0..4294967295
- `/native/router/router-ospf/ospf/process-id/neighbor/priority` — uint32 range 0..255
- `/native/router/router-ospf/ospf/process-id/nsf/nsf-ietf/restart-interval` — uint16 range 1..1800
- `/native/router/router-ospf/ospf/process-id/priority` — uint8 range 0..127
- `/native/router/router-ospf/ospf/process-id/redistribute/application/metric` — uint32 range 0..16777214
- `/native/router/router-ospf/ospf/process-id/redistribute/application/tag` — uint32 range 0..4294967295
- `/native/router/router-ospf/ospf/process-id/redistribute/bgp/metric` — uint32 range 0..16777214
- `/native/router/router-ospf/ospf/process-id/redistribute/bgp/tag` — uint32 range 0..4294967295
- `/native/router/router-ospf/ospf/process-id/redistribute/connected/metric` — uint32 range 0..16777214
- `/native/router/router-ospf/ospf/process-id/redistribute/connected/tag` — uint32 range 0..4294967295
- `/native/router/router-ospf/ospf/process-id/redistribute/eigrp/as` — uint16 range 1..65535
- `/native/router/router-ospf/ospf/process-id/redistribute/eigrp/metric` — uint32 range 0..16777214
- `/native/router/router-ospf/ospf/process-id/redistribute/eigrp/tag` — uint32 range 0..4294967295
- `/native/router/router-ospf/ospf/process-id/redistribute/lisp/metric` — uint32 range 0..16777214
- `/native/router/router-ospf/ospf/process-id/redistribute/lisp/tag` — uint32 range 0..4294967295
- `/native/router/router-ospf/ospf/process-id/redistribute/maximum-prefix/maximum-prefix-count` — uint32 range 1..4294967295
- `/native/router/router-ospf/ospf/process-id/redistribute/maximum-prefix/threshold` — uint8 range 1..100
- `/native/router/router-ospf/ospf/process-id/redistribute/mobile/metric` — uint32 range 0..16777214
- `/native/router/router-ospf/ospf/process-id/redistribute/mobile/tag` — uint32 range 0..4294967295
- `/native/router/router-ospf/ospf/process-id/redistribute/nhrp/metric` — uint32 range 0..16777214
- `/native/router/router-ospf/ospf/process-id/redistribute/nhrp/process-id` — uint16 range 1..65535
- `/native/router/router-ospf/ospf/process-id/redistribute/nhrp/tag` — uint32 range 0..4294967295
- `/native/router/router-ospf/ospf/process-id/redistribute/odr/metric` — uint32 range 0..16777214
- `/native/router/router-ospf/ospf/process-id/redistribute/odr/tag` — uint32 range 0..4294967295
- `/native/router/router-ospf/ospf/process-id/redistribute/ospf/metric` — uint32 range 0..16777214
- `/native/router/router-ospf/ospf/process-id/redistribute/ospf/process-id` — uint16 range 1..65535
- `/native/router/router-ospf/ospf/process-id/redistribute/ospf/tag` — uint32 range 0..4294967295
- `/native/router/router-ospf/ospf/process-id/redistribute/ospfv3/metric` — uint32 range 0..16777214
- `/native/router/router-ospf/ospf/process-id/redistribute/ospfv3/process-id` — uint16 range 1..65535
- `/native/router/router-ospf/ospf/process-id/redistribute/ospfv3/tag` — uint32 range 0..4294967295
- `/native/router/router-ospf/ospf/process-id/redistribute/rip/metric` — uint32 range 0..16777214
- `/native/router/router-ospf/ospf/process-id/redistribute/rip/tag` — uint32 range 0..4294967295
- `/native/router/router-ospf/ospf/process-id/redistribute/static/metric` — uint32 range 0..16777214
- `/native/router/router-ospf/ospf/process-id/redistribute/static/tag` — uint32 range 0..4294967295
- `/native/router/router-ospf/ospf/process-id/redistribute/vrf/application/metric` — uint32 range 0..16777214
- `/native/router/router-ospf/ospf/process-id/redistribute/vrf/application/tag` — uint32 range 0..4294967295
- `/native/router/router-ospf/ospf/process-id/redistribute/vrf/bgp/metric` — uint32 range 0..16777214
- `/native/router/router-ospf/ospf/process-id/redistribute/vrf/bgp/tag` — uint32 range 0..4294967295
- `/native/router/router-ospf/ospf/process-id/redistribute/vrf/connected/metric` — uint32 range 0..16777214
- `/native/router/router-ospf/ospf/process-id/redistribute/vrf/connected/tag` — uint32 range 0..4294967295
- `/native/router/router-ospf/ospf/process-id/redistribute/vrf/eigrp/as` — uint16 range 1..65535
- `/native/router/router-ospf/ospf/process-id/redistribute/vrf/eigrp/metric` — uint32 range 0..16777214
- `/native/router/router-ospf/ospf/process-id/redistribute/vrf/eigrp/tag` — uint32 range 0..4294967295
- `/native/router/router-ospf/ospf/process-id/redistribute/vrf/ospf/metric` — uint32 range 0..16777214
- `/native/router/router-ospf/ospf/process-id/redistribute/vrf/ospf/process-id` — uint16 range 1..65535
- `/native/router/router-ospf/ospf/process-id/redistribute/vrf/ospf/tag` — uint32 range 0..4294967295
- `/native/router/router-ospf/ospf/process-id/redistribute/vrf/ospfv3/metric` — uint32 range 0..16777214
- `/native/router/router-ospf/ospf/process-id/redistribute/vrf/ospfv3/process-id` — uint16 range 1..65535
- `/native/router/router-ospf/ospf/process-id/redistribute/vrf/ospfv3/tag` — uint32 range 0..4294967295
- `/native/router/router-ospf/ospf/process-id/redistribute/vrf/static/metric` — uint32 range 0..16777214
- `/native/router/router-ospf/ospf/process-id/redistribute/vrf/static/tag` — uint32 range 0..4294967295
- `/native/router/router-ospf/ospf/process-id/summary-address/nssa-only-tag/tag` — uint32 range 1..4294967295
- `/native/router/router-ospf/ospf/process-id/timers/pacing/retransmission` — uint32 range 5..200

Excluded (1): `/native/router/router-ospf/ospf/process-id/default-information/originate/metric-type` — ios-types:ospf-metric-type range 1..2 -> uint32 range 1..2.

Predicate vocabulary (v271 style): cap, floor, multiple,
exactly. Rule design (fixed BEFORE generation, deterministic):
predicate type rotates cap -> floor -> multiple -> exactly by
class index in table order; cap threshold = lo +
max(1, 3*span/5), floor threshold = lo + max(1, 2*span/5),
multiple = first multiplier of [1000, 500, 100, 50, 25, 10, 5,
4, 3, 2] with >=3 multiples and >=3 non-multiples in range
(fallback to cap when none qualifies — count disclosed in the
build log), exactly target = lo + span/2; the 15 question
values per rule follow the fixed in-range patterns emitted
into gen_corpus_v353.py (threshold, threshold-1, threshold+1,
bounds, quartiles and midpoints; multiples/non-multiples
spread for multiple rules). Every tested value lies inside
the leaf's base schema range — the profile is always the
stricter constraint. No pair rules in this tranche (the v271
precedent). Every profile targets DISTINCT leaves within
itself (the v23 guard).

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (highest committed
on disk = P1616). v353 train = **P1659–P1678** (20 profiles:
19 profiles of 4 rules + 1 profile of 3 rules = 79 rules, in
§1 table order); v353 holdout = **P1679/P1680** (reserved —
never in any train/dev record; the generator asserts this).
Shape follows the supply (the v341 final-pass precedent): no
leaf is reused to pad the tranche and no ineligible leaf is
admitted to fill it.

Holdout profiles (2 x 4 rules x 15 = 120 total; generated
FIRST; every rule re-predicates one of the first 8 train
leaves (§1 items 1–8) with the NEXT predicate type in the
rotation from its train rule, a different threshold and
different question values — the v23 precedent — so holdout
prompts are disjoint from train prompts by construction as
well as by the zero-overlap gate).

## 3. Batch order

0. This plan (written before generating).
1. **Holdout-v353** — RS from P1679/P1680 only, split
   `held_out_v353`, zero prompt overlap against every v1–v349
   file, gated in-generator.
2. **RS OSPF v57 residue** — profiles P1659–P1678 (part
   `rs_ospf_residue`), prompt-deduped against ALL prior files
   + holdout-v353.
3. **Finalize (staging)** — additions assembly into the staging
   dir, manifest_v353_addendum.json, BUILD_V353_LOG.md
   completion. NO corpus write, NO git commit/push, NO
   coverage refresh.

Split quota: the v318/v341 precedent sets the RS split quota
to the rule count (79 rules -> quota 79), so the realized
split is expected to be about train 1,106 / dev 79
(scenario groups are 5-question blocks; the first groups in
hash order fill the dev quota).

Generator: `gen_corpus_v353.py` in hidden_files/v353probe/
(adapted from the v345 generator template — same RS method —
with output paths redirected to the staging dir,
version/profile/part tokens updated, the 79 residue paths
and fixed rule specs of §1/§2 baked in as explicit literals,
split quota 79, and finalize rewritten to stage the
additions + manifest without corpus writes or coverage runs).
Verifiers: `verify_v353_common.py`, `verify_v353_rs.py`,
`verify_v353_holdout.py` in hidden_files/v353probe/
(adapted from the v345 verifiers, re-pointed at the staged
files; the RS verifier's profile set is {P1659..P1678} and
the holdout verifier's is {P1679, P1680}).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson
  library -> PM-only. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST**: remains in force for
  L2LISP-subinterface and MFR-subinterface — never touched.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).
