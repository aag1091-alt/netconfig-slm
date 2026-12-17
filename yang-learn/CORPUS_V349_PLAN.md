# Corpus v349 plan — LANE D staging (RS, router OSPFv3 v55 ground residue, FULL pass under the CURRENT selection rule)

Status: written 2026-12-16 BEFORE any v349 generation, lane D
parallel-lane STAGING mode: all outputs land in the staging dir
`hidden_files/continuous-gen/staging/lane-d/v349/`; nothing is
written to `yang-learn/corpus/` and no git commit/push is made —
the coordinator copies the staged files in, re-runs the overlap
checker against the full on-disk corpus, and commits in version
order. Method: pyang facts only; yangson 1.7.9 verdicts only vs
the scoped library UNMODIFIED (RS records carry
`validation: {tool: none}` per v23–v345 RS precedent — no yangson
arbitration applies to profile rules; base ranges are pyang
facts); fresh reserved holdout generated FIRST with zero prompt
overlap vs every earlier split/holdout/benchmark and vs the
v349 RS records, gated in-generator AND by an independent fresh
checker on the staged files; independent verification per
batch, 0 errors required; drops reported honestly, never
relabeled/padded. $0 spend. NO training, NO Hugging Face
publishing, NO dashboard/coverage refresh in this tranche.

WHY THIS SUPPLY (machine-checked 2026-12-16, derive_v349.py +
derive_out.txt + selected_v349.json in hidden_files/v349probe/,
one supply probed per process; the derivation replicates the
gen_corpus_v55.classes() filter over the pyang wide-facts cache
— the wide-facts-cache fallback of the v345 derivation, since
the chain flags are not needed under the current rule): the v55
ground generator's classes() table holds exactly 222 classes —
168 range / 54 enumeration — matching the v55 plan §1 derivation
(589 candidates minus the 367 NO-GO classes and the 4 v5 classes).
The era RS pass (v56) covered 34 distinct range paths (parsed
machine-checked from the gen_corpus_v56.py P_* path constants;
all 34 present in the v55 table). Under the CURRENT selection
rule — single (non-union) ranges with width at least 6, not
previously RS-covered, with key-target and choice-case range
classes COUNTING as eligible (the v46/v48 precedent and the
v337–v345 derivations; the v55-era plain-only convention is NOT
applied) — 132 of the remaining 134 range classes are eligible
and 2 are excluded (the two `default-information/originate/
metric-type` classes, whose type text carries two range clauses
— `ios-types:ospf-metric-type range 1..2 -> uint32 range 1..2` —
so they are not single ranges; their width 1 would also fail).
Each of the 132 was re-verified present in the cached wide facts
with type identical to the classes() table and must/when-free.
132 rules x 15 questions = 1,980 RS records, under the
~2,000-record single-tranche bound, so the pass is NOT split.
After this tranche the eligible RS supply of the v55 OSPFv3
ground is EXHAUSTED under the current rule (34 v56 + 132 here =
166 of 168 range classes RS-covered; the 2 metric-type classes
stay rule-excluded and the 54 enumeration classes keep their
v55 IV depth only).

Baseline (verified 2026-12-16): corpus v345 complete; train
223,259 / dev 14,380 / holdouts 47,297; coverage 75,194 raw /
39,780 normalized (97.6%). This is a DEPTH tranche over leaves
already evidenced in v55, so coverage is expected to stay
flat — the gain is RS depth, reported as such (the coordinator
confirms coverage at integration; no refresh is run here).

## 1. Source paths (pyang facts, re-verified 2026-12-16)

132 range classes selected from the v55 classes() table, in
table order (the derivation's sorted-facts order is the
classes() order). All paths are under `/native/router/ospfv3`.

- `/native/router/ospfv3/address-family/ipv4/unicast/area-config/range/cost` — uint32 range 0..16777214
- `/native/router/ospfv3/address-family/ipv4/unicast/auto-cost/reference-bandwidth` — uint32 range 1..4294967
- `/native/router/ospfv3/address-family/ipv4/unicast/default-information/originate/metric` — uint32 range 1..16777214
- `/native/router/ospfv3/address-family/ipv4/unicast/distance-ipv4/ospf/inter-area` — uint32 range 1..254
- `/native/router/ospfv3/address-family/ipv4/unicast/distance-ipv4/ospf/intra-area` — uint32 range 1..254
- `/native/router/ospfv3/address-family/ipv4/unicast/event-log/size` — uint32 range 1..65534
- `/native/router/ospfv3/address-family/ipv4/unicast/graceful-restart/restart-interval` — uint16 range 1..1800
- `/native/router/ospfv3/address-family/ipv4/unicast/manet/peering/selective/redundancy` — uint8 range 0..10
- `/native/router/ospfv3/address-family/ipv4/unicast/manet/willingness` — uint8 range 0..255
- `/native/router/ospfv3/address-family/ipv4/unicast/max-metric/router-lsa-config/external-lsa/metric` — uint32 range 1..16777215
- `/native/router/ospfv3/address-family/ipv4/unicast/max-metric/router-lsa-config/inter-area-lsas/metric` — uint32 range 1..16777215
- `/native/router/ospfv3/address-family/ipv4/unicast/max-metric/router-lsa-config/on-startup/time` — uint32 range 5..86400
- `/native/router/ospfv3/address-family/ipv4/unicast/maximum-paths-config/max-paths` — uint32 range 1..32
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/application/redist-options/metric` — uint32 range 0..16777214
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/application/redist-options/tag` — uint32 range 0..4294967295
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/bgp/redist-options/metric` — uint32 range 0..16777214
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/connected/redist-options/metric` — uint32 range 0..16777214
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/connected/redist-options/tag` — uint32 range 0..4294967295
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/eigrp-config/as-number` — uint32 range 1..65535
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/eigrp-config/redist-options/metric` — uint32 range 0..16777214
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/eigrp-config/redist-options/tag` — uint32 range 0..4294967295
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/isis/isis-area/redist-options/metric` — uint32 range 0..16777214
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/isis/isis-area/redist-options/tag` — uint32 range 0..4294967295
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/isis/redist-options/metric` — uint32 range 0..16777214
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/isis/redist-options/tag` — uint32 range 0..4294967295
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/iso-igrp/iso-igrp-container/metric` — uint32 range 0..16777214
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/iso-igrp/iso-igrp-container/tag` — uint32 range 0..4294967295
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/lisp-config/redist-options/metric` — uint32 range 0..16777214
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/lisp-config/redist-options/tag` — uint32 range 0..4294967295
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/maximum-prefix/threshold-warning-only-container/threshold` — uint32 range 1..100
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/mobile/redist-options/metric` — uint32 range 0..16777214
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/mobile/redist-options/tag` — uint32 range 0..4294967295
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/odr/redist-options/metric` — uint32 range 0..16777214
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/odr/redist-options/tag` — uint32 range 0..4294967295
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/omp/redist-options/metric` — uint32 range 0..16777214
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/omp/redist-options/tag` — uint32 range 0..4294967295
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/ospf/id` — uint32 range 1..65535
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/ospf/match/external/metric` — uint32 range 0..16777214
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/ospf/match/external/tag` — uint32 range 0..4294967295
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/ospf/match/internal/metric` — uint32 range 0..16777214
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/ospf/match/internal/tag` — uint32 range 0..4294967295
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/ospf/match/nssa-external/metric` — uint32 range 0..16777214
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/ospf/match/nssa-external/tag` — uint32 range 0..4294967295
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/ospf/metric` — uint32 range 0..16777214
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/ospf/tag` — uint32 range 0..4294967295
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/ospfv3/id` — uint32 range 1..65535
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/ospfv3/match/external/metric` — uint32 range 0..16777214
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/ospfv3/match/external/tag` — uint32 range 0..4294967295
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/ospfv3/match/internal/metric` — uint32 range 0..16777214
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/ospfv3/match/internal/tag` — uint32 range 0..4294967295
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/ospfv3/match/nssa-external/metric` — uint32 range 0..16777214
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/ospfv3/match/nssa-external/tag` — uint32 range 0..4294967295
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/ospfv3/metric` — uint32 range 0..16777214
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/ospfv3/tag` — uint32 range 0..4294967295
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/rip-config/redist-options/metric` — uint32 range 0..16777214
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/rip-config/redist-options/tag` — uint32 range 0..4294967295
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/static/redist-options/metric` — uint32 range 0..16777214
- `/native/router/ospfv3/address-family/ipv4/unicast/redistribute/static/redist-options/tag` — uint32 range 0..4294967295
- `/native/router/ospfv3/address-family/ipv4/unicast/summary-prefix/tag` — uint32 range 1..4294967295
- `/native/router/ospfv3/address-family/ipv4/unicast/timers/lsa/arrival` — uint32 range 0..600000
- `/native/router/ospfv3/address-family/ipv4/unicast/timers/manet/ackwait` — uint32 range 0..10000
- `/native/router/ospfv3/address-family/ipv4/unicast/timers/manet/peering` — uint32 range 0..10000
- `/native/router/ospfv3/address-family/ipv4/unicast/timers/manet/pushback` — uint32 range 0..60000
- `/native/router/ospfv3/address-family/ipv4/unicast/timers/pacing/flood` — uint32 range 5..100
- `/native/router/ospfv3/address-family/ipv4/unicast/timers/pacing/lsa-group` — uint32 range 10..1800
- `/native/router/ospfv3/address-family/ipv4/unicast/timers/pacing/retransmission` — uint32 range 5..200
- `/native/router/ospfv3/address-family/ipv4/unicast/timers/throttle/lsa/all/delay` — uint32 range 0..600000
- `/native/router/ospfv3/address-family/ipv4/unicast/timers/throttle/lsa/all/max-delay` — uint32 range 1..600000
- `/native/router/ospfv3/address-family/ipv4/unicast/timers/throttle/spf/delay` — uint32 range 1..600000
- `/native/router/ospfv3/address-family/ipv4/unicast/timers/throttle/spf/max-delay` — uint32 range 1..600000
- `/native/router/ospfv3/address-family/ipv4/unicast/timers/throttle/spf/min-delay` — uint32 range 1..600000
- `/native/router/ospfv3/address-family/ipv6/unicast/area-config/packet-size` — uint32 range 576..10000
- `/native/router/ospfv3/address-family/ipv6/unicast/default-information/originate/metric` — uint32 range 1..16777214
- `/native/router/ospfv3/address-family/ipv6/unicast/default-metric` — uint32 range 1..16777214
- `/native/router/ospfv3/address-family/ipv6/unicast/distance-ipv6/ospf/external` — uint32 range 1..254
- `/native/router/ospfv3/address-family/ipv6/unicast/distance-ipv6/ospf/inter-area` — uint32 range 1..254
- `/native/router/ospfv3/address-family/ipv6/unicast/distance-ipv6/ospf/intra-area` — uint32 range 1..254
- `/native/router/ospfv3/address-family/ipv6/unicast/graceful-restart/restart-interval` — uint16 range 1..1800
- `/native/router/ospfv3/address-family/ipv6/unicast/manet/peering/selective/redundancy` — uint8 range 0..10
- `/native/router/ospfv3/address-family/ipv6/unicast/manet/willingness` — uint8 range 0..255
- `/native/router/ospfv3/address-family/ipv6/unicast/max-metric/router-lsa-config/external-lsa/metric` — uint32 range 1..16777215
- `/native/router/ospfv3/address-family/ipv6/unicast/max-metric/router-lsa-config/inter-area-lsas/metric` — uint32 range 1..16777215
- `/native/router/ospfv3/address-family/ipv6/unicast/max-metric/router-lsa-config/on-startup/time` — uint32 range 5..86400
- `/native/router/ospfv3/address-family/ipv6/unicast/maximum-paths-config/max-paths` — uint32 range 1..32
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/application-config/redist-options/metric` — uint32 range 0..16777214
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/application-config/redist-options/tag` — uint32 range 0..4294967295
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/bgp/redist-options/metric` — uint32 range 0..16777214
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/bgp/redist-options/tag` — uint32 range 0..4294967295
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/connected/redist-options/metric` — uint32 range 0..16777214
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/connected/redist-options/tag` — uint32 range 0..4294967295
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/eigrp-config/as-number` — uint32 range 1..65535
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/eigrp-config/redist-options/metric` — uint32 range 0..16777214
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/eigrp-config/redist-options/tag` — uint32 range 0..4294967295
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/isis/isis-area/redist-options/metric` — uint32 range 0..16777214
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/isis/isis-area/redist-options/tag` — uint32 range 0..4294967295
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/isis/redist-options/metric` — uint32 range 0..16777214
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/isis/redist-options/tag` — uint32 range 0..4294967295
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/lisp-config/redist-options/metric` — uint32 range 0..16777214
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/lisp-config/redist-options/tag` — uint32 range 0..4294967295
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/maximum-prefix/threshold-warning-only-container/threshold` — uint32 range 1..100
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/nd/redist-options/metric` — uint32 range 0..16777214
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/nd/redist-options/tag` — uint32 range 0..4294967295
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/omp/redist-options/metric` — uint32 range 0..16777214
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/omp/redist-options/tag` — uint32 range 0..4294967295
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/ospf/id` — uint32 range 1..65535
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/ospf/match/external/metric` — uint32 range 0..16777214
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/ospf/match/external/tag` — uint32 range 0..4294967295
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/ospf/match/internal/metric` — uint32 range 0..16777214
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/ospf/match/internal/tag` — uint32 range 0..4294967295
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/ospf/match/nssa-external/metric` — uint32 range 0..16777214
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/ospf/match/nssa-external/tag` — uint32 range 0..4294967295
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/ospf/metric` — uint32 range 0..16777214
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/ospf/tag` — uint32 range 0..4294967295
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/rip/redist-options/metric` — uint32 range 0..16777214
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/rip/redist-options/tag` — uint32 range 0..4294967295
- `/native/router/ospfv3/address-family/ipv6/unicast/redistribute/static/redist-options/tag` — uint32 range 0..4294967295
- `/native/router/ospfv3/address-family/ipv6/unicast/summary-prefix/tag` — uint32 range 1..4294967295
- `/native/router/ospfv3/address-family/ipv6/unicast/timers/lsa/arrival` — uint32 range 0..600000
- `/native/router/ospfv3/address-family/ipv6/unicast/timers/manet/ackwait` — uint32 range 0..10000
- `/native/router/ospfv3/address-family/ipv6/unicast/timers/manet/pushback` — uint32 range 0..60000
- `/native/router/ospfv3/address-family/ipv6/unicast/timers/pacing/lsa-group` — uint32 range 10..1800
- `/native/router/ospfv3/address-family/ipv6/unicast/timers/pacing/retransmission` — uint32 range 5..200
- `/native/router/ospfv3/address-family/ipv6/unicast/timers/throttle/lsa/all/delay` — uint32 range 0..600000
- `/native/router/ospfv3/address-family/ipv6/unicast/timers/throttle/lsa/all/max-delay` — uint32 range 1..600000
- `/native/router/ospfv3/address-family/ipv6/unicast/timers/throttle/lsa/all/min-delay` — uint32 range 1..600000
- `/native/router/ospfv3/address-family/ipv6/unicast/timers/throttle/spf/delay` — uint32 range 1..600000
- `/native/router/ospfv3/address-family/ipv6/unicast/timers/throttle/spf/max-delay` — uint32 range 1..600000
- `/native/router/ospfv3/address-family/ipv6/unicast/timers/throttle/spf/min-delay` — uint32 range 1..600000
- `/native/router/ospfv3/max-metric/router-lsa-config/on-startup/time` — uint32 range 5..86400
- `/native/router/ospfv3/timers/manet/peering` — uint32 range 0..10000
- `/native/router/ospfv3/timers/throttle/lsa/all/min-delay` — uint32 range 1..600000
- `/native/router/ospfv3/timers/throttle/spf/max-delay` — uint32 range 1..600000

Excluded (2): `/native/router/ospfv3/address-family/ipv4/unicast/default-information/originate/metric-type` — ios-types:ospf-metric-type range 1..2 -> uint32 range 1..2; `/native/router/ospfv3/address-family/ipv6/unicast/default-information/originate/metric-type` — ios-types:ospf-metric-type range 1..2 -> uint32 range 1..2.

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
into gen_corpus_v349.py (threshold, threshold-1, threshold+1,
bounds, quartiles and midpoints; multiples/non-multiples
spread for multiple rules). Every tested value lies inside
the leaf's base schema range — the profile is always the
stricter constraint. No pair rules in this tranche (the v271
precedent). Every profile targets DISTINCT leaves within
itself (the v23 guard).

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (highest committed
on disk = P1550). v349 train = **P1613–P1614** (33 profiles of
4 rules = 132 rules, in §1 table order); v349 holdout =
**P1615/P1616** (reserved — never in any train/dev record; the
generator asserts this). Shape follows the supply (the v341
final-pass precedent): no leaf is reused to pad the tranche
and no ineligible leaf is admitted to fill it.

Holdout profiles (2 x 4 rules x 15 = 120 total; generated
FIRST; every rule re-predicates one of the first 8 train
leaves (§1 items 1–8) with the NEXT predicate type in the
rotation from its train rule, a different threshold and
different question values — the v23 precedent — so holdout
prompts are disjoint from train prompts by construction as
well as by the zero-overlap gate).

## 3. Batch order

0. This plan (written before generating).
1. **Holdout-v349** — RS from P1615/P1616 only, split
   `held_out_v349`, zero prompt overlap against every v1–v345
   file, gated in-generator.
2. **RS OSPFv3 v55 residue** — profiles P1613–P1614 (part
   `rs_ospfv3_residue`), prompt-deduped against ALL prior files
   + holdout-v349.
3. **Finalize (staging)** — additions assembly into the staging
   dir, manifest_v349_addendum.json, BUILD_V349_LOG.md
   completion. NO corpus write, NO git commit/push, NO
   coverage refresh.

Split quota: the v318/v341 precedent sets the RS split quota
to the rule count (132 rules -> quota 132), so the realized
split is expected to be about train 1,848 / dev 132
(scenario groups are 5-question blocks; the first groups in
hash order fill the dev quota).

Generator: `gen_corpus_v349.py` in hidden_files/v349probe/
(adapted from the v345 generator template — same RS method —
with output paths redirected to the staging dir,
version/profile/part tokens updated, the 132 residue paths
and fixed rule specs of §1/§2 baked in as explicit literals,
split quota 132, and finalize rewritten to stage the
additions + manifest without corpus writes or coverage runs).
Verifiers: `verify_v349_common.py`, `verify_v349_rs.py`,
`verify_v349_holdout.py` in hidden_files/v349probe/
(adapted from the v345 verifiers, re-pointed at the staged
files; the RS verifier's profile set is {P1613..P1614} and
the holdout verifier's is {P1615, P1616}).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson
  library -> PM-only. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST**: remains in force for
  L2LISP-subinterface and MFR-subinterface — never touched.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).
