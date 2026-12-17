# Corpus v354 plan — LANE A staging (RS, ospfv3-under-Port-channel v188 ground residue, FULL pass under the CURRENT selection rule)

Status: written 2026-12-16 BEFORE any v354 generation, lane A
parallel-lane STAGING mode: all outputs land in the staging dir
`hidden_files/continuous-gen/staging/lane-a/v354/`; nothing is
written to `yang-learn/corpus/` and no git commit/push is made —
the coordinator copies the staged files in, re-runs the overlap
checker against the full on-disk corpus, and commits in version
order. Method: pyang facts only; yangson verdicts only vs the
scoped library UNMODIFIED (RS records carry
`validation: {tool: none}` per v23–v353 RS precedent — no yangson
arbitration applies to profile rules; base ranges are pyang
facts); fresh reserved holdout generated FIRST with zero prompt
overlap vs every earlier split/holdout/benchmark and vs the
v354 RS records, gated in-generator AND by an independent fresh
checker on the staged files; independent verification per
batch, 0 errors required; drops reported honestly, never
relabeled/padded. $0 spend. NO training, NO Hugging Face
publishing, NO dashboard/coverage refresh in this tranche.

WHY THIS SUPPLY (machine-checked 2026-12-16, derive_v354.py +
derive_out.txt + selected_v354.json in hidden_files/v354probe/,
one supply probed per process; the derivation takes the v188
classes() table from probe_v186_result.json — the GO list of
the v186 yangson arbitration probe, reused as the v188 ground
per the v188 plan — filtered to the ospfv3 subtree, each class
re-verified present in the pyang wide-facts cache with type
identical to the probe table and must/when-free, 0 mismatches
— the wide-facts-cache fallback of the v345/v349 derivations,
since the chain flags are not needed under the current rule):
103 classes = 99 range / 4 enumeration, matching the v188 plan
§1 / v189 derivation counts and the frontier inventory exactly.
The era RS pass (v189) covered 24 distinct range paths (parsed
machine-checked from the gen_corpus_v189.py P_[A-Z] path
constants; all 24 present in the v188 table). Under the
CURRENT selection rule — single (non-union) ranges with width
at least 6, not previously RS-covered, with key-target and
choice-case range classes COUNTING as eligible (the v46/v48
precedent and the v337–v353 derivations; the era subset
convention is NOT applied) — all 75 of the remaining 75 range
classes are eligible and 0 are excluded: every remaining type
text is a single range clause and the narrowest remaining
range (the 0..100 / 1..100 weight and percent leaves) has
width 99, well above the >= 6 bound. 75 rules x 15 questions
= 1,125 RS records, under the ~2,000-record single-tranche
bound, so the pass is NOT split. After this tranche the
eligible RS supply of the v188 ospfv3-under-Port-channel
ground is EXHAUSTED under the current rule (24 v189 + 75 here
= 99 of 99 range classes RS-covered; the 4 enumeration
classes keep their v188 IV/SR/TE depth only). The ip-under-
Port-channel fallback supply (v192 ground) is therefore NOT
taken in this tranche — the ospfv3 supply was not exhausted
before this pass, and this pass exhausts it.

Baseline (verified 2026-12-16): corpus v353 complete; train
229,484 / dev 14,845 / holdouts 48,257; coverage 75,194 raw /
39,780 normalized (97.6%). This is a DEPTH tranche over leaves
already evidenced in v188, so coverage is expected to stay
flat — the gain is RS depth, reported as such (the coordinator
confirms coverage at integration; no refresh is run here).

## 1. Source paths (pyang facts, re-verified 2026-12-16)

75 range classes selected from the v188 classes() table, in
probe-table order. All paths are under
`/native/interface/Port-channel/ospfv3`.

- `/native/interface/Port-channel/ospfv3/cost-config/dynamic/hysteresis/threshold` — uint32 range 0..65535
- `/native/interface/Port-channel/ospfv3/cost-config/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `/native/interface/Port-channel/ospfv3/cost-config/dynamic/weight/latency/value` — uint8 range 0..100
- `/native/interface/Port-channel/ospfv3/cost-config/dynamic/weight/resources/value` — uint8 range 0..100
- `/native/interface/Port-channel/ospfv3/cost-config/dynamic/weight/throughput/value` — uint8 range 0..100
- `/native/interface/Port-channel/ospfv3/cost/dynamic/default` — uint32 range 0..65535
- `/native/interface/Port-channel/ospfv3/cost/dynamic/hysteresis/percent` — uint8 range 1..100
- `/native/interface/Port-channel/ospfv3/cost/dynamic/hysteresis/threshold` — uint32 range 0..65535
- `/native/interface/Port-channel/ospfv3/cost/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `/native/interface/Port-channel/ospfv3/cost/dynamic/weight/latency/value` — uint8 range 0..100
- `/native/interface/Port-channel/ospfv3/cost/dynamic/weight/resources/value` — uint8 range 0..100
- `/native/interface/Port-channel/ospfv3/cost/dynamic/weight/throughput/value` — uint8 range 0..100
- `/native/interface/Port-channel/ospfv3/manet/peering/link-metrics-config/link-metrics-value` — uint32 range 0..65535
- `/native/interface/Port-channel/ospfv3/multi-area-config/multi-area-id-cost/cost` — uint32 range 1..65535
- `/native/interface/Port-channel/ospfv3/multi-area/cost` — uint32 range 1..65535
- `/native/interface/Port-channel/ospfv3/process-id/cost-config/dynamic/default` — uint32 range 0..65535
- `/native/interface/Port-channel/ospfv3/process-id/cost-config/dynamic/hysteresis/percent` — uint8 range 1..100
- `/native/interface/Port-channel/ospfv3/process-id/cost-config/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `/native/interface/Port-channel/ospfv3/process-id/cost-config/dynamic/weight/latency/value` — uint8 range 0..100
- `/native/interface/Port-channel/ospfv3/process-id/cost-config/dynamic/weight/resources/value` — uint8 range 0..100
- `/native/interface/Port-channel/ospfv3/process-id/cost-config/dynamic/weight/throughput/value` — uint8 range 0..100
- `/native/interface/Port-channel/ospfv3/process-id/cost/dynamic/default` — uint32 range 0..65535
- `/native/interface/Port-channel/ospfv3/process-id/cost/dynamic/hysteresis/percent` — uint8 range 1..100
- `/native/interface/Port-channel/ospfv3/process-id/cost/dynamic/hysteresis/threshold` — uint32 range 0..65535
- `/native/interface/Port-channel/ospfv3/process-id/cost/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `/native/interface/Port-channel/ospfv3/process-id/cost/dynamic/weight/resources/value` — uint8 range 0..100
- `/native/interface/Port-channel/ospfv3/process-id/cost/dynamic/weight/throughput/value` — uint8 range 0..100
- `/native/interface/Port-channel/ospfv3/process-id/cost/value` — uint32 range 1..65535
- `/native/interface/Port-channel/ospfv3/process-id/hello-interval` — uint32 range 1..65535
- `/native/interface/Port-channel/ospfv3/process-id/ipv4/cost-config/dynamic/default` — uint32 range 0..65535
- `/native/interface/Port-channel/ospfv3/process-id/ipv4/cost-config/dynamic/hysteresis/percent` — uint8 range 1..100
- `/native/interface/Port-channel/ospfv3/process-id/ipv4/cost-config/dynamic/hysteresis/threshold` — uint32 range 0..65535
- `/native/interface/Port-channel/ospfv3/process-id/ipv4/cost-config/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `/native/interface/Port-channel/ospfv3/process-id/ipv4/cost-config/dynamic/weight/latency/value` — uint8 range 0..100
- `/native/interface/Port-channel/ospfv3/process-id/ipv4/cost-config/dynamic/weight/resources/value` — uint8 range 0..100
- `/native/interface/Port-channel/ospfv3/process-id/ipv4/cost-config/dynamic/weight/throughput/value` — uint8 range 0..100
- `/native/interface/Port-channel/ospfv3/process-id/ipv4/cost-config/value` — uint32 range 1..65535
- `/native/interface/Port-channel/ospfv3/process-id/ipv4/cost/dynamic/default` — uint32 range 0..65535
- `/native/interface/Port-channel/ospfv3/process-id/ipv4/cost/dynamic/hysteresis/percent` — uint8 range 1..100
- `/native/interface/Port-channel/ospfv3/process-id/ipv4/cost/dynamic/hysteresis/threshold` — uint32 range 0..65535
- `/native/interface/Port-channel/ospfv3/process-id/ipv4/cost/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `/native/interface/Port-channel/ospfv3/process-id/ipv4/cost/dynamic/weight/latency/value` — uint8 range 0..100
- `/native/interface/Port-channel/ospfv3/process-id/ipv4/cost/dynamic/weight/resources/value` — uint8 range 0..100
- `/native/interface/Port-channel/ospfv3/process-id/ipv4/cost/dynamic/weight/throughput/value` — uint8 range 0..100
- `/native/interface/Port-channel/ospfv3/process-id/ipv4/dead-interval` — uint16 range 1..65535
- `/native/interface/Port-channel/ospfv3/process-id/ipv4/manet/peering/link-metrics-config/link-metrics-value` — uint32 range 0..65535
- `/native/interface/Port-channel/ospfv3/process-id/ipv4/multi-area-config/multi-area-id-cost/cost` — uint32 range 1..65535
- `/native/interface/Port-channel/ospfv3/process-id/ipv4/multi-area/cost` — uint32 range 1..65535
- `/native/interface/Port-channel/ospfv3/process-id/ipv4/retransmit-interval` — uint32 range 1..65535
- `/native/interface/Port-channel/ospfv3/process-id/ipv4/transmit-delay` — uint32 range 1..65535
- `/native/interface/Port-channel/ospfv3/process-id/ipv6/cost-config/dynamic/hysteresis/percent` — uint8 range 1..100
- `/native/interface/Port-channel/ospfv3/process-id/ipv6/cost-config/dynamic/hysteresis/threshold` — uint32 range 0..65535
- `/native/interface/Port-channel/ospfv3/process-id/ipv6/cost-config/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `/native/interface/Port-channel/ospfv3/process-id/ipv6/cost-config/dynamic/weight/latency/value` — uint8 range 0..100
- `/native/interface/Port-channel/ospfv3/process-id/ipv6/cost-config/dynamic/weight/resources/value` — uint8 range 0..100
- `/native/interface/Port-channel/ospfv3/process-id/ipv6/cost-config/dynamic/weight/throughput/value` — uint8 range 0..100
- `/native/interface/Port-channel/ospfv3/process-id/ipv6/cost-config/value` — uint32 range 1..65535
- `/native/interface/Port-channel/ospfv3/process-id/ipv6/cost/dynamic/default` — uint32 range 0..65535
- `/native/interface/Port-channel/ospfv3/process-id/ipv6/cost/dynamic/hysteresis/percent` — uint8 range 1..100
- `/native/interface/Port-channel/ospfv3/process-id/ipv6/cost/dynamic/hysteresis/threshold` — uint32 range 0..65535
- `/native/interface/Port-channel/ospfv3/process-id/ipv6/cost/dynamic/weight/L2-factor/value` — uint8 range 0..100
- `/native/interface/Port-channel/ospfv3/process-id/ipv6/cost/dynamic/weight/latency/value` — uint8 range 0..100
- `/native/interface/Port-channel/ospfv3/process-id/ipv6/cost/dynamic/weight/resources/value` — uint8 range 0..100
- `/native/interface/Port-channel/ospfv3/process-id/ipv6/cost/dynamic/weight/throughput/value` — uint8 range 0..100
- `/native/interface/Port-channel/ospfv3/process-id/ipv6/cost/value` — uint32 range 1..65535
- `/native/interface/Port-channel/ospfv3/process-id/ipv6/dead-interval` — uint16 range 1..65535
- `/native/interface/Port-channel/ospfv3/process-id/ipv6/hello-interval` — uint32 range 1..65535
- `/native/interface/Port-channel/ospfv3/process-id/ipv6/manet/peering/link-metrics-config/link-metrics-value` — uint32 range 0..65535
- `/native/interface/Port-channel/ospfv3/process-id/ipv6/multi-area-config/multi-area-id-cost/cost` — uint32 range 1..65535
- `/native/interface/Port-channel/ospfv3/process-id/ipv6/priority` — uint8 range 0..255
- `/native/interface/Port-channel/ospfv3/process-id/ipv6/retransmit-interval` — uint32 range 1..65535
- `/native/interface/Port-channel/ospfv3/process-id/multi-area-config/multi-area-id-cost/cost` — uint32 range 1..65535
- `/native/interface/Port-channel/ospfv3/process-id/retransmit-interval` — uint32 range 1..65535
- `/native/interface/Port-channel/ospfv3/process-id/transmit-delay` — uint32 range 1..65535
- `/native/interface/Port-channel/ospfv3/transmit-delay` — uint32 range 1..65535

Excluded (0): none — every remaining range class is a single
range of width >= 6.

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
into gen_corpus_v354.py (threshold, threshold-1, threshold+1,
bounds, quartiles and midpoints; multiples/non-multiples
spread for multiple rules). Every tested value lies inside
the leaf's base schema range — the profile is always the
stricter constraint. No pair rules in this tranche (the v271
precedent). Every profile targets DISTINCT leaves within
itself (the v23 guard).

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (highest committed
on disk = P1680, corpus-scanned 2026-12-16). v354 train =
**P1681–P1699** (19 profiles: 18 profiles of 4 rules + 1
profile of 3 rules = 75 rules, in §1 table order); v354
holdout = **P1700/P1701** (reserved — never in any train/dev
record; the generator asserts this). Shape follows the supply
(the v341 final-pass precedent): no leaf is reused to pad the
tranche and no ineligible leaf is admitted to fill it.

Holdout profiles (2 x 4 rules x 15 = 120 total; generated
FIRST; every rule re-predicates one of the first 8 train
leaves (§1 items 1–8) with the NEXT predicate type in the
rotation from its train rule, a different threshold and
different question values — the v23 precedent — so holdout
prompts are disjoint from train prompts by construction as
well as by the zero-overlap gate).

## 3. Batch order

0. This plan (written before generating).
1. **Holdout-v354** — RS from P1700/P1701 only, split
   `held_out_v354`, zero prompt overlap against every v1–v353
   file, gated in-generator.
2. **RS ospfv3-Port-channel residue** — profiles P1681–P1699
   (part `rs_portchannelospf_residue`), prompt-deduped against
   ALL prior files + holdout-v354.
3. **Finalize (staging)** — additions assembly into the staging
   dir, manifest_v354_addendum.json, BUILD_V354_LOG.md
   completion. NO corpus write, NO git commit/push, NO
   coverage refresh.

Split quota: the v318/v341 precedent sets the RS split quota
to the rule count (75 rules -> quota 75), so the realized
split is expected to be about train 1,050 / dev 75
(scenario groups are 5-question blocks; the first groups in
hash order fill the dev quota).

Generator: `gen_corpus_v354.py` in hidden_files/v354probe/
(adapted from the v345 generator template — same RS method —
with output paths redirected to the staging dir,
version/profile/part tokens updated, the 75 residue paths
and fixed rule specs of §1/§2 baked in as explicit literals,
split quota 75, and finalize rewritten to stage the
additions + manifest without corpus writes or coverage runs).
Verifiers: `verify_v354_common.py`, `verify_v354_rs.py`,
`verify_v354_holdout.py` in hidden_files/v354probe/
(adapted from the v345 verifiers, re-pointed at the staged
files; the RS verifier's profile set is {P1681..P1699} and
the holdout verifier's is {P1700, P1701}).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson
  library -> PM-only. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST**: remains in force for
  L2LISP-subinterface and MFR-subinterface — never touched.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).
