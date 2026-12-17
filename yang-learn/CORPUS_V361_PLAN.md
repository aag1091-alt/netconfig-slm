# Corpus v361 plan — LANE D staging (RS, segment-routing v67 ground residue, FULL pass under the CURRENT selection rule)

Status: written 2026-12-16 BEFORE any v361 generation, lane D
parallel-lane STAGING mode: all outputs land in the staging dir
`hidden_files/continuous-gen/staging/lane-d/v361/`; nothing is
written to `yang-learn/corpus/` and no git commit/push is made —
the coordinator copies the staged files in, re-runs the overlap
checker against the full on-disk corpus, and commits in version
order. Method: pyang facts only; yangson verdicts only vs
the scoped library UNMODIFIED (RS records carry
`validation: {tool: none}` per v23–v357 RS precedent — no yangson
arbitration applies to profile rules; base ranges are pyang
facts); fresh reserved holdout generated FIRST with zero prompt
overlap vs every earlier split/holdout/benchmark and vs the
v361 RS records, gated in-generator AND by an independent fresh
checker on the staged files; independent verification per
batch, 0 errors required; drops reported honestly, never
relabeled/padded. $0 spend. NO training, NO Hugging Face
publishing, NO dashboard/coverage refresh in this tranche.

WHY THIS SUPPLY (machine-checked 2026-12-16, derive_v361.py +
derive_out.txt + selected_v361.json in hidden_files/v361probe/,
one supply probed per process; the derivation replicates the
gen_corpus_v67.classes() filter over the pyang wide-facts cache
— the wide-facts-cache fallback of the v345/v349/v353/v357
derivations, since the chain flags are not needed under the
current rule): the v67 ground generator's classes() table holds
exactly 76 classes — 66 range / 10 enumeration — matching the
v67 plan §1 derivation (77 candidates probed, 1 NO-GO
`/native/segment-routing/traffic-eng/interface/metric` excluded,
76 GO). The era RS pass (v68) covered 34 distinct range paths
(parsed machine-checked from the gen_corpus_v68.py P_* path
constants; all 34 present in the v67 table). Under the CURRENT
selection rule — single (non-union) ranges with width at least
6, not previously RS-covered, with key-target and choice-case
range classes COUNTING as eligible (the v46/v48 precedent and
the v337–v357 derivations; the v67-era plain-only convention is
NOT applied) — all 32 remaining range classes are eligible and
0 are excluded. Each of the 32 was re-verified present in the
cached wide facts with type identical to the classes() table
and must/when-free. 32 rules x 15 questions = 480 RS records,
under the ~2,000-record single-tranche bound, so the pass is
NOT split. After this tranche the eligible RS supply of the
v67 segment-routing ground is EXHAUSTED under the current rule
(34 v68 + 32 here = 66 of 66 range classes RS-covered; the 10
enumeration classes keep their v67 IV depth only).

One supply-forced method note: class idx 26
(`/native/segment-routing/traffic-eng/policy/autoroute/metric/
relative`, int32 range -10..10) takes a `multiple` rule in the
rotation; the v357 emit arithmetic for multiples enumerates
out-of-range values for a negative lo, so v361 enumerates
multiples/non-multiples as explicit in-range lists (same index
pattern; identical picks for every lo >= 0 class) and the
independent verifier's value regexes accept negative values.
Every tested value still lies inside the base schema range.

Baseline (verified 2026-12-16): corpus v357 complete; train
234,869 / dev 15,235 / holdouts 48,737; coverage 75,194 raw /
39,780 normalized (97.6%). This is a DEPTH tranche over leaves
already evidenced in v67, so coverage is expected to stay
flat — the gain is RS depth, reported as such (the coordinator
confirms coverage at integration; no refresh is run here).

## 1. Source paths (pyang facts, re-verified 2026-12-16)

32 range classes selected from the v67 classes() table, in
table order (the derivation's sorted-facts order is the
classes() order). All paths are under `/native/segment-routing`.

- `/native/segment-routing/mpls/connected-prefix-sid-map/address-family/ipv4-algorithm/ipv4/algorithm/prefixes/absolute/range` — uint32 range 1..1048575
- `/native/segment-routing/mpls/connected-prefix-sid-map/address-family/ipv4-algorithm/ipv4/algorithm/prefixes/absolute/range-start` — uint32 range 0..1048575
- `/native/segment-routing/mpls/connected-prefix-sid-map/address-family/ipv4-algorithm/ipv4/algorithm/prefixes/index/range` — uint32 range 1..1048575
- `/native/segment-routing/mpls/connected-prefix-sid-map/address-family/ipv4-algorithm/ipv4/algorithm/prefixes/index/range-start` — uint32 range 0..1048575
- `/native/segment-routing/mpls/connected-prefix-sid-map/address-family/ipv4-strict-spf/ipv4/strict-spf/prefixes/absolute/range` — uint32 range 1..1048575
- `/native/segment-routing/mpls/connected-prefix-sid-map/address-family/ipv4-strict-spf/ipv4/strict-spf/prefixes/absolute/range-start` — uint32 range 0..1048575
- `/native/segment-routing/mpls/connected-prefix-sid-map/address-family/ipv4-strict-spf/ipv4/strict-spf/prefixes/index/range` — uint32 range 1..1048575
- `/native/segment-routing/mpls/connected-prefix-sid-map/address-family/ipv4-strict-spf/ipv4/strict-spf/prefixes/index/range-start` — uint32 range 0..1048575
- `/native/segment-routing/mpls/connected-prefix-sid-map/address-family/ipv4/prefixes/absolute/range` — uint32 range 1..1048575
- `/native/segment-routing/mpls/connected-prefix-sid-map/address-family/ipv4/prefixes/absolute/range-start` — uint32 range 0..1048575
- `/native/segment-routing/mpls/connected-prefix-sid-map/address-family/ipv4/prefixes/index/range` — uint32 range 1..1048575
- `/native/segment-routing/mpls/mapping-server/prefix-sid-map/address-family/ipv4-algorithm/ipv4/algorithm/prefixes/absolute/range` — uint32 range 1..1048575
- `/native/segment-routing/mpls/mapping-server/prefix-sid-map/address-family/ipv4-algorithm/ipv4/algorithm/prefixes/absolute/range-start` — uint32 range 0..1048575
- `/native/segment-routing/mpls/mapping-server/prefix-sid-map/address-family/ipv4-algorithm/ipv4/algorithm/prefixes/index/range` — uint32 range 1..1048575
- `/native/segment-routing/mpls/mapping-server/prefix-sid-map/address-family/ipv4-algorithm/ipv4/algorithm/prefixes/index/range-start` — uint32 range 0..1048575
- `/native/segment-routing/mpls/mapping-server/prefix-sid-map/address-family/ipv4-strict-spf/ipv4/strict-spf/prefixes/absolute/range` — uint32 range 1..1048575
- `/native/segment-routing/mpls/mapping-server/prefix-sid-map/address-family/ipv4-strict-spf/ipv4/strict-spf/prefixes/absolute/range-start` — uint32 range 0..1048575
- `/native/segment-routing/mpls/mapping-server/prefix-sid-map/address-family/ipv4-strict-spf/ipv4/strict-spf/prefixes/index/range` — uint32 range 1..1048575
- `/native/segment-routing/mpls/mapping-server/prefix-sid-map/address-family/ipv4-strict-spf/ipv4/strict-spf/prefixes/index/range-start` — uint32 range 0..1048575
- `/native/segment-routing/mpls/mapping-server/prefix-sid-map/address-family/ipv4/prefixes/absolute/range-start` — uint32 range 0..1048575
- `/native/segment-routing/mpls/mapping-server/prefix-sid-map/address-family/ipv4/prefixes/index/range` — uint32 range 1..1048575
- `/native/segment-routing/mpls/mapping-server/prefix-sid-map/address-family/ipv4/prefixes/index/range-start` — uint32 range 0..1048575
- `/native/segment-routing/traffic-eng/on-demand/candidate-paths/preference/dynamic/metric/margin/absolute` — uint32 range 0..2147483647
- `/native/segment-routing/traffic-eng/on-demand/candidate-paths/preference/per-flow/forward-class/value/color-option` — uint32 range 1..4294967295
- `/native/segment-routing/traffic-eng/pcc/profile/performance-measurement/delay-measurement/reverse-path/label` — uint32 range 16..1048575
- `/native/segment-routing/traffic-eng/policy/autoroute/metric/constant` — uint32 range 1..2147483647
- `/native/segment-routing/traffic-eng/policy/autoroute/metric/relative` — int32 range -10..10
- `/native/segment-routing/traffic-eng/policy/candidate-paths/preference/dynamic/metric/margin/absolute` — uint32 range 0..2147483647
- `/native/segment-routing/traffic-eng/policy/candidate-paths/preference/dynamic/metric/margin/relative` — uint8 range 0..100
- `/native/segment-routing/traffic-eng/policy/candidate-paths/preference/dynamic/metric/sid-limit` — uint8 range 1..255
- `/native/segment-routing/traffic-eng/policy/candidate-paths/preference/per-flow/forward-class/value/color-option` — uint32 range 1..4294967295
- `/native/segment-routing/traffic-eng/policy/candidate-paths/preference/preference` — uint32 range 1..65535

Excluded (0): none — every remaining range class is a single
non-union range with width >= 6.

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
into gen_corpus_v361.py (threshold, threshold-1, threshold+1,
bounds, quartiles and midpoints; multiples/non-multiples
spread for multiple rules). Every tested value lies inside
the leaf's base schema range — the profile is always the
stricter constraint. No pair rules in this tranche (the v271
precedent). Every profile targets DISTINCT leaves within
itself (the v23 guard).

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (highest committed
on disk = P1786). v361 train = **P1835–P1842** (8 profiles of
4 rules = 32 rules, in §1 table order); v361 holdout =
**P1843/P1844** (reserved — never in any train/dev record; the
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
1. **Holdout-v361** — RS from P1843/P1844 only, split
   `held_out_v361`, zero prompt overlap against every v1–v357
   file, gated in-generator.
2. **RS segment-routing v67 residue** — profiles P1835–P1842
   (part `rs_segrout_residue`), prompt-deduped against ALL
   prior files + holdout-v361.
3. **Finalize (staging)** — additions assembly into the staging
   dir, manifest_v361_addendum.json, BUILD_V361_LOG.md
   completion. NO corpus write, NO git commit/push, NO
   coverage refresh.

Split quota: the v318/v341 precedent sets the RS split quota
to the rule count (32 rules -> quota 32), so the realized
split is expected to be about train 445 / dev 35
(scenario groups are 5-question blocks; the first groups in
hash order fill the dev quota).

Generator: `gen_corpus_v361.py` in hidden_files/v361probe/
(adapted from the v345 generator template — same RS method —
with output paths redirected to the staging dir,
version/profile/part tokens updated, the 32 residue paths
and fixed rule specs of §1/§2 baked in as explicit literals,
split quota 32, and finalize rewritten to stage the
additions + manifest without corpus writes or coverage runs).
Verifiers: `verify_v361_common.py`, `verify_v361_rs.py`,
`verify_v361_holdout.py` in hidden_files/v361probe/
(adapted from the v345 verifiers, re-pointed at the staged
files; the RS verifier's profile set is {P1835..P1842} and
the holdout verifier's is {P1843, P1844}; value regexes
accept negative values for the int32 -10..10 class).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson
  library -> PM-only. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST**: remains in force for
  L2LISP-subinterface and MFR-subinterface — never touched.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).
