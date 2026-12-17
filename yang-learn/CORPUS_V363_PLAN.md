# Corpus v363 plan — LANE B staging (RS, router radius+tacacs v74/v75 supply [0 eligible] + cef/device-tracking/vlan v76/v77 residue, FULL pass under the CURRENT selection rule)

Status: written 2026-12-16 BEFORE any v363 generation, lane B
parallel-lane STAGING mode: all outputs land in the staging dir
`hidden_files/continuous-gen/staging/lane-b/v363/`; nothing is
written to `yang-learn/corpus/` and no git commit/push is made —
the coordinator copies the staged files in, re-runs the overlap
checker against the full on-disk corpus, and commits in version
order. Method: pyang facts only; yangson verdicts only vs
the scoped library UNMODIFIED (RS records carry
`validation: {tool: none}` per v23–v361 RS precedent — no yangson
arbitration applies to profile rules; base ranges are pyang
facts); fresh reserved holdout generated FIRST with zero prompt
overlap vs every earlier split/holdout/benchmark and vs the
v363 RS records, gated in-generator AND by an independent fresh
checker on the staged files; independent verification per
batch, 0 errors required; drops reported honestly, never
relabeled/padded. $0 spend. NO training, NO Hugging Face
publishing, NO dashboard/coverage refresh in this tranche.

WHY THESE SUPPLIES (machine-checked 2026-12-16, derive_v363.py +
derive_radius_tacacs_out.txt + derive_cef_dt_vlan_out.txt +
selected_v363_*.json in hidden_files/v363probe/, one supply
probed per process; each derivation replicates the ground
generator's classes() filter over the pyang wide-facts cache
— the wide-facts-cache fallback of the v345/v349/v353/v357/v361
derivations, since the chain flags are not needed under the
current rule):

Supply 1 — router radius + tacacs grounds (ground tranche v74,
RS pass v75): the v74 ground generator's classes() table holds
exactly 32 classes — 22 range / 10 enumeration — matching the
v74 plan §1 derivation (33 candidates probed, 1 NO-GO
`/native/radius/server/attribute/policy-name/req-type` excluded,
32 GO). The era RS pass (v75) covered 22 distinct range paths
(parsed machine-checked from the gen_corpus_v75.py P_* path
constants; all 22 present in the v74 table). Under the CURRENT
selection rule that is ALL 22 range classes, so the remaining
eligible count for this supply is **0**, with 0 rule-excluded —
the derivation CONFIRMS the inventory probe estimate of ~0.
This supply contributes NO records to v363; its eligible RS
supply is EXHAUSTED (22 v75 of 22 range classes; the 10
enumeration classes keep their v74 IV depth only).

Supply 2 — router cef + device-tracking + vlan grounds (ground
tranche v76, RS pass v77): the v76 ground generator's classes()
table holds exactly 54 classes — 46 range / 8 enumeration —
matching the v76 plan §1 derivation (63 candidates probed, 9
NO-GO, all under `/native/vlan/configuration-entry/`, excluded,
54 GO); the ~54-class inventory figure is this ground total.
The era RS pass (v77) covered 33 distinct range paths (parsed
machine-checked from the gen_corpus_v77.py P_* path constants;
all 33 present in the v76 table). Under the CURRENT selection
rule — single (non-union) ranges with width at least 6, not
previously RS-covered, with key-target and choice-case range
classes COUNTING as eligible (the v46/v48 precedent and the
v337–v361 derivations; the v76-era plain-only convention is
NOT applied) — all 13 remaining range classes are eligible and
0 are excluded. The 13 match exactly the 13 leaves the v77 plan
§1 disclosed as NOT covered by any v77 profile. Each of the 13
was re-verified present in the cached wide facts with type
identical to the classes() table and must/when-free. 13 rules
x 15 questions = 195 RS records, under the ~2,000-record
single-tranche bound, so the pass is NOT split. After this
tranche the eligible RS supplies of BOTH grounds are EXHAUSTED
under the current rule (v74: 22 of 22 range; v76: 33 v77 + 13
here = 46 of 46 range classes RS-covered; the enumeration
classes keep their ground IV depth only).

Baseline (per tranche brief, verified 2026-12-16): corpus v361
complete; train 237,544 / dev 15,440 / holdouts 49,217; coverage
75,194 raw / 39,780 normalized (97.6%). This is a DEPTH tranche
over leaves already evidenced in v76, so coverage is expected
to stay flat — the gain is RS depth, reported as such (the
coordinator confirms coverage at integration; no refresh is
run here).

## 1. Source paths (pyang facts, re-verified 2026-12-16)

Supply 1 (radius + tacacs, v74 ground): 0 eligible classes —
nothing selected, nothing excluded by the rule.

Supply 2: 13 range classes selected from the v76 classes()
table, in table order (the derivation's sorted-facts order is
the classes() order):

- `/native/cef/table/consistency-check/ipv4/type/scan-rib-ios/scan-opt/period` — uint16 range 30..3600
- `/native/cef/table/consistency-check/ipv6/type/scan-ios-rib/scan-opt/period` — uint16 range 30..3600
- `/native/cef/table/consistency-check/ipv6/type/scan-lc-rp/scan-opt/period` — uint16 range 30..3600
- `/native/cef/table/consistency-check/ipv6/type/scan-rp-lc/scan-opt/count` — uint16 range 2..10000
- `/native/cef/table/consistency-check/ipv6/type/scan-rp-lc/scan-opt/period` — uint16 range 30..3600
- `/native/device-tracking/binding/reachable-lifetime/down-lifetime/seconds` — uint32 range 1..86400
- `/native/device-tracking/binding/reachable-lifetime/stale-lifetime/seconds` — uint32 range 1..86400
- `/native/device-tracking/binding/stale-lifetime/down-lifetime/seconds` — uint32 range 1..86400
- `/native/device-tracking/binding/vlan/numbers` — uint16 range 1..4096
- `/native/device-tracking/policy/limit/address-count-config/address-count` — uint16 range 1..32000
- `/native/device-tracking/policy/tracking/enable-tracking/reachable-lifetime/seconds` — uint32 range 1..86400
- `/native/vlan/access-map/value` — uint16 range 0..65535
- `/native/vlan/vlan-list/id` — uint16 range 1..4094

Excluded (0 across both supplies): none — every remaining
range class is a single non-union range with width >= 6.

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
into gen_corpus_v363.py (threshold, threshold-1, threshold+1,
bounds, quartiles and midpoints; multiples/non-multiples
spread for multiple rules). Every tested value lies inside
the leaf's base schema range — the profile is always the
stricter constraint. No pair rules in this tranche (the v271
precedent). Every profile targets DISTINCT leaves within
itself (the v23 guard).

## 2. Profiles (fixed BEFORE any generation)

Profile ids allocate NEW ids starting at P1855 per the tranche
brief (current on-disk highest = P1844; parallel lanes also
allocate from P1855 — collisions are expected and the
coordinator renumbers at integration; this lane is internally
consistent). v363 train = **P1855–P1858** (4 profiles: 3
profiles of 4 rules + 1 profile of 1 rule = 13 rules, in §1
table order — the v358/v360 partial-last-profile precedent);
v363 holdout = **P1859/P1860** (reserved — never in any
train/dev record; the generator asserts this). Shape follows
the supply (the v341 final-pass precedent): no leaf is reused
to pad the tranche and no ineligible leaf is admitted to
fill it.

Holdout profiles (2 x 4 rules x 15 = 120 total; generated
FIRST; every rule re-predicates one of the first 8 train
leaves (§1 items 1–8) with the NEXT predicate type in the
rotation from its train rule, a different threshold and
different question values — the v23 precedent — so holdout
prompts are disjoint from train prompts by construction as
well as by the zero-overlap gate).

## 3. Batch order

0. This plan (written before generating).
1. **Holdout-v363** — RS from P1859/P1860 only, split
   `held_out_v363`, zero prompt overlap against every v1–v361
   file, gated in-generator.
2. **RS cef/device-tracking/vlan v76 residue** — profiles
   P1855–P1858 (part `rs_cefdtvlan_residue`), prompt-deduped
   against ALL prior files + holdout-v363.
3. **Finalize (staging)** — additions assembly into the staging
   dir, manifest_v363_addendum.json, BUILD_V363_LOG.md
   completion. NO corpus write, NO git commit/push, NO
   coverage refresh.

Split quota: the v318/v341 precedent sets the RS split quota
to the rule count (13 rules -> quota 13), so the realized
split is expected to be about train 180 / dev 15
(scenario groups are 5-question blocks; the first groups in
hash order fill the dev quota).

Generator: `gen_corpus_v363.py` in hidden_files/v363probe/
(adapted from the v345 generator template — same RS method —
with output paths redirected to the staging dir,
version/profile/part tokens updated, the 13 residue paths
and fixed rule specs of §1/§2 baked in as explicit literals,
split quota 13, and finalize rewritten to stage the
additions + manifest without corpus writes or coverage runs).
Verifiers: `verify_v363_common.py`, `verify_v363_rs.py`,
`verify_v363_holdout.py` in hidden_files/v363probe/
(adapted from the v345 verifiers, re-pointed at the staged
files; the RS verifier's profile set is {P1855..P1858} and
the holdout verifier's is {P1859, P1860}).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson
  library -> PM-only. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST**: remains in force for
  L2LISP-subinterface and MFR-subinterface — never touched.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).
