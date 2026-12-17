# Corpus v345 plan — LANE D staging (RS, router LISP v53 ground residue, FULL pass under the CURRENT selection rule)

Status: written 2026-12-16 BEFORE any v345 generation, lane D
parallel-lane STAGING mode: all outputs land in the staging dir
`hidden_files/continuous-gen/staging/lane-d/v345/`; nothing is
written to `yang-learn/corpus/` and no git commit/push is made —
the coordinator copies the staged files in, re-runs the overlap
checker against the full on-disk corpus, and commits in version
order. Method: pyang facts only; yangson 1.7.9 verdicts only vs
the scoped library UNMODIFIED (RS records carry
`validation: {tool: none}` per v23–v341 RS precedent — no yangson
arbitration applies to profile rules; base ranges are pyang
facts); fresh reserved holdout generated FIRST with zero prompt
overlap vs every earlier split/holdout/benchmark and vs the
v345 RS records, gated in-generator AND by an independent fresh
checker on the staged files; independent verification per
batch, 0 errors required; drops reported honestly, never
relabeled/padded. $0 spend. NO training, NO Hugging Face
publishing, NO dashboard/coverage refresh in this tranche.

WHY THIS SUPPLY (machine-checked 2026-12-16, derive_v345.py +
derive_out.txt + selected_v345.json in hidden_files/v345probe/,
one supply probed per process; the derivation replicates the
gen_corpus_v53.classes() filter over the pyang wide-facts cache
— the full classes() chain load was OOM-killed under
parallel-lane memory pressure and the chain flags are not
needed under the current rule): the v53 ground generator's
classes() table holds exactly 181 classes — 157 range / 24
enumeration — matching the v53 plan §1 derivation. The era RS
pass (v54, profiles P143–P150) covered 32 distinct range paths
(parsed machine-checked from the gen_corpus_v54.py P_* path
constants; all 32 present in the v53 table). Under the CURRENT
selection rule — single (non-union) ranges with width at
least 6, not previously RS-covered, with key-target and
choice-case range classes COUNTING as eligible (the v46/v48
precedent and the v337–v341 derivations; the v53-era
plain-only convention is NOT applied) — ALL 125 remaining
range classes are eligible and 0 are excluded (every remaining
range class is a single range of width >= 6). Each of the 125
was re-verified present in the cached wide facts with type
identical to the classes() table and must/when-free, and
present in the v53 train/dev/holdout records (grep-checked:
125/125 patterns found). 125 rules x 15 questions = 1,875 RS
records, under the ~2,000-record single-tranche bound, so the
pass is NOT split. After this tranche the eligible RS supply
of the v53 LISP ground is EXHAUSTED under the current rule
(32 v54 + 125 here = 157 of 157 range classes RS-covered; the
24 enumeration classes keep their v53 IV depth only).

Baseline (verified 2026-12-16): corpus v341 complete; train
219,269 / dev 14,095 / holdouts 46,817; coverage 75,194 raw /
39,780 normalized (97.6%). This is a DEPTH tranche over leaves
already evidenced in v53, so coverage is expected to stay
flat — the gain is RS depth, reported as such (the coordinator
confirms coverage at integration; no refresh is run here).

## 1. Source paths (pyang facts, re-verified 2026-12-16)

125 range classes selected from the v53 classes() table, in
table order (the derivation's sorted-facts order is the
classes() order). All paths are under `/native/router/lisp`.

- `/native/router/lisp/default/instance-container/instance-list/default/service/ipv6/default/route-import/map-cache/eigrp/id` — uint16 range 1..65535
- `/native/router/lisp/default/instance-container/instance-list/default/service/ipv6/default/route-import/map-cache/maximum-prefix/threshold` — uint8 range 1..100
- `/native/router/lisp/default/instance-container/instance-list/default/service/ipv6/default/route-import/map-cache/maximum-prefix/threshold1` — uint8 range 1..100
- `/native/router/lisp/default/instance-container/instance-list/default/service/ipv6/default/route-import/map-cache/ospf/id` — uint16 range 1..65535
- `/native/router/lisp/default/instance-container/instance-list/default/service/ipv6/route-import/map-cache/eigrp/id` — uint16 range 1..65535
- `/native/router/lisp/default/instance-container/instance-list/default/service/ipv6/route-import/map-cache/maximum-prefix/number` — uint32 range 1..4294967295
- `/native/router/lisp/default/instance-container/instance-list/default/service/ipv6/route-import/map-cache/maximum-prefix/threshold` — uint8 range 1..100
- `/native/router/lisp/default/instance-container/instance-list/default/service/ipv6/route-import/map-cache/maximum-prefix/threshold1` — uint8 range 1..100
- `/native/router/lisp/default/instance-container/instance-list/default/service/ipv6/route-import/map-cache/ospf/id` — uint16 range 1..65535
- `/native/router/lisp/default/instance-container/instance-list/service/ipv6/default/route-import/map-cache/eigrp/id` — uint16 range 1..65535
- `/native/router/lisp/default/instance-container/instance-list/service/ipv6/default/route-import/map-cache/maximum-prefix/number` — uint32 range 1..4294967295
- `/native/router/lisp/default/instance-container/instance-list/service/ipv6/default/route-import/map-cache/maximum-prefix/threshold` — uint8 range 1..100
- `/native/router/lisp/default/instance-container/instance-list/service/ipv6/default/route-import/map-cache/maximum-prefix/threshold1` — uint8 range 1..100
- `/native/router/lisp/default/instance-container/instance-list/service/ipv6/default/route-import/map-cache/ospf/id` — uint16 range 1..65535
- `/native/router/lisp/default/instance-container/instance-list/service/ipv6/route-import/map-cache/eigrp/id` — uint16 range 1..65535
- `/native/router/lisp/default/instance-container/instance-list/service/ipv6/route-import/map-cache/maximum-prefix/number` — uint32 range 1..4294967295
- `/native/router/lisp/default/instance-container/instance-list/service/ipv6/route-import/map-cache/maximum-prefix/threshold` — uint8 range 1..100
- `/native/router/lisp/default/instance-container/instance-list/service/ipv6/route-import/map-cache/maximum-prefix/threshold1` — uint8 range 1..100
- `/native/router/lisp/default/instance-container/instance-list/service/ipv6/route-import/map-cache/ospf/id` — uint16 range 1..65535
- `/native/router/lisp/default/site/allow-locator-default-etr/instance-id` — uint32 range 0..16777214
- `/native/router/lisp/default/site/default/allow-locator-default-etr/instance-id` — uint32 range 0..16777214
- `/native/router/lisp/instance-container/instance-list/default/service/ipv6/default/route-import/map-cache/eigrp/id` — uint16 range 1..65535
- `/native/router/lisp/instance-container/instance-list/default/service/ipv6/default/route-import/map-cache/maximum-prefix/number` — uint32 range 1..4294967295
- `/native/router/lisp/instance-container/instance-list/default/service/ipv6/default/route-import/map-cache/maximum-prefix/threshold` — uint8 range 1..100
- `/native/router/lisp/instance-container/instance-list/default/service/ipv6/default/route-import/map-cache/maximum-prefix/threshold1` — uint8 range 1..100
- `/native/router/lisp/instance-container/instance-list/default/service/ipv6/default/route-import/map-cache/ospf/id` — uint16 range 1..65535
- `/native/router/lisp/instance-container/instance-list/default/service/ipv6/route-import/map-cache/eigrp/id` — uint16 range 1..65535
- `/native/router/lisp/instance-container/instance-list/default/service/ipv6/route-import/map-cache/maximum-prefix/number` — uint32 range 1..4294967295
- `/native/router/lisp/instance-container/instance-list/default/service/ipv6/route-import/map-cache/maximum-prefix/threshold` — uint8 range 1..100
- `/native/router/lisp/instance-container/instance-list/default/service/ipv6/route-import/map-cache/maximum-prefix/threshold1` — uint8 range 1..100
- `/native/router/lisp/instance-container/instance-list/default/service/ipv6/route-import/map-cache/ospf/id` — uint16 range 1..65535
- `/native/router/lisp/instance-container/instance-list/dynamic-eid/map-server/key/key-0/domain-id` — uint32 range 1..4294967038
- `/native/router/lisp/instance-container/instance-list/dynamic-eid/map-server/key/key-6/domain-id` — uint32 range 1..4294967038
- `/native/router/lisp/instance-container/instance-list/dynamic-eid/map-server/key/key-7/domain-id` — uint32 range 1..4294967038
- `/native/router/lisp/instance-container/instance-list/dynamic-eid/map-server/key/key-pwd/domain-id` — uint32 range 1..4294967038
- `/native/router/lisp/instance-container/instance-list/instance-id` — uint32 range 0..16777214
- `/native/router/lisp/instance-container/instance-list/service/ethernet/default/eid-table/vlan` — uint16 range 1..4094
- `/native/router/lisp/instance-container/instance-list/service/ethernet/default/registration-history/limit` — uint32 range 0..1000000
- `/native/router/lisp/instance-container/instance-list/service/ethernet/default/site-registration/limit` — uint32 range 1..4294967295
- `/native/router/lisp/instance-container/instance-list/service/ethernet/default/site-registration/warning-threshold` — uint8 range 1..100
- `/native/router/lisp/instance-container/instance-list/service/ipv4/default/alt/summary-route/route-tag` — uint32 range 0..4294967295
- `/native/router/lisp/instance-container/instance-list/service/ipv4/default/registration-history/limit` — uint32 range 0..1000000
- `/native/router/lisp/instance-container/instance-list/service/ipv4/default/site-registration/limit` — uint32 range 1..4294967295
- `/native/router/lisp/instance-container/instance-list/service/ipv4/default/site-registration/warning-threshold` — uint8 range 1..100
- `/native/router/lisp/instance-container/instance-list/service/ipv4/site-registration/limit` — uint32 range 1..4294967295
- `/native/router/lisp/instance-container/instance-list/service/ipv4/site-registration/warning-threshold` — uint8 range 1..100
- `/native/router/lisp/instance-container/instance-list/service/ipv6/alt/summary-route/route-tag` — uint32 range 0..4294967295
- `/native/router/lisp/instance-container/instance-list/service/ipv6/default/alt/summary-route/route-tag` — uint32 range 0..4294967295
- `/native/router/lisp/instance-container/instance-list/service/ipv6/default/registration-history/limit` — uint32 range 0..1000000
- `/native/router/lisp/instance-container/instance-list/service/ipv6/default/route-import/database/eigrp/id` — uint16 range 1..65535
- `/native/router/lisp/instance-container/instance-list/service/ipv6/default/route-import/database/maximum-prefix/number` — uint32 range 1..4294967295
- `/native/router/lisp/instance-container/instance-list/service/ipv6/default/route-import/database/maximum-prefix/threshold` — uint8 range 1..100
- `/native/router/lisp/instance-container/instance-list/service/ipv6/default/route-import/database/maximum-prefix/threshold1` — uint8 range 1..100
- `/native/router/lisp/instance-container/instance-list/service/ipv6/default/route-import/database/ospf/id` — uint16 range 1..65535
- `/native/router/lisp/instance-container/instance-list/service/ipv6/default/route-import/map-cache/eigrp/id` — uint16 range 1..65535
- `/native/router/lisp/instance-container/instance-list/service/ipv6/default/route-import/map-cache/maximum-prefix/number` — uint32 range 1..4294967295
- `/native/router/lisp/instance-container/instance-list/service/ipv6/default/route-import/map-cache/maximum-prefix/threshold` — uint8 range 1..100
- `/native/router/lisp/instance-container/instance-list/service/ipv6/default/route-import/map-cache/maximum-prefix/threshold1` — uint8 range 1..100
- `/native/router/lisp/instance-container/instance-list/service/ipv6/default/route-import/map-cache/ospf/id` — uint16 range 1..65535
- `/native/router/lisp/instance-container/instance-list/service/ipv6/default/site-registration/limit` — uint32 range 1..4294967295
- `/native/router/lisp/instance-container/instance-list/service/ipv6/default/site-registration/warning-threshold` — uint8 range 1..100
- `/native/router/lisp/instance-container/instance-list/service/ipv6/registration-history/limit` — uint32 range 0..1000000
- `/native/router/lisp/instance-container/instance-list/service/ipv6/route-import/database/eigrp/id` — uint16 range 1..65535
- `/native/router/lisp/instance-container/instance-list/service/ipv6/route-import/database/maximum-prefix/threshold` — uint8 range 1..100
- `/native/router/lisp/instance-container/instance-list/service/ipv6/route-import/database/maximum-prefix/threshold1` — uint8 range 1..100
- `/native/router/lisp/instance-container/instance-list/service/ipv6/route-import/database/ospf/id` — uint16 range 1..65535
- `/native/router/lisp/instance-container/instance-list/service/ipv6/route-import/map-cache/eigrp/id` — uint16 range 1..65535
- `/native/router/lisp/instance-container/instance-list/service/ipv6/route-import/map-cache/maximum-prefix/number` — uint32 range 1..4294967295
- `/native/router/lisp/instance-container/instance-list/service/ipv6/route-import/map-cache/maximum-prefix/threshold` — uint8 range 1..100
- `/native/router/lisp/instance-container/instance-list/service/ipv6/route-import/map-cache/maximum-prefix/threshold1` — uint8 range 1..100
- `/native/router/lisp/instance-container/instance-list/service/ipv6/route-import/map-cache/ospf/id` — uint16 range 1..65535
- `/native/router/lisp/ipv4/source-locator/CEM-ACR` — uint8 range 0..255
- `/native/router/lisp/ipv4/source-locator/Loopback` — uint32 range 0..2147483647
- `/native/router/lisp/ipv4/source-locator/MFR` — uint32 range 0..2147483647
- `/native/router/lisp/ipv6/source-locator/CEM-ACR` — uint8 range 0..255
- `/native/router/lisp/ipv6/source-locator/Loopback` — uint32 range 0..2147483647
- `/native/router/lisp/ipv6/source-locator/MFR` — uint32 range 0..2147483647
- `/native/router/lisp/locator-down/IPv4-interface-new/CEM-ACR` — uint8 range 0..255
- `/native/router/lisp/locator-down/IPv4-interface-new/Loopback` — uint32 range 0..2147483647
- `/native/router/lisp/locator-down/IPv4-interface-new/MFR` — uint32 range 0..2147483647
- `/native/router/lisp/locator-down/IPv6-interface-new/CEM-ACR` — uint8 range 0..255
- `/native/router/lisp/locator-down/IPv6-interface-new/Loopback` — uint32 range 0..2147483647
- `/native/router/lisp/locator-down/IPv6-interface-new/MFR` — uint32 range 0..2147483647
- `/native/router/lisp/remote-locator-set/ipv6-address/instance-id` — uint32 range 0..16777214
- `/native/router/lisp/service/ethernet/etr/map-server/key/key-0/domain-id` — uint32 range 1..4294967038
- `/native/router/lisp/service/ethernet/etr/map-server/key/key-6/domain-id` — uint32 range 1..4294967038
- `/native/router/lisp/service/ethernet/etr/map-server/key/key-7/domain-id` — uint32 range 1..4294967038
- `/native/router/lisp/service/ethernet/etr/map-server/key/key-pwd/domain-id` — uint32 range 1..4294967038
- `/native/router/lisp/service/ethernet/map-cache-limit/warning-threshold` — uint8 range 0..100
- `/native/router/lisp/service/ethernet/registration-history/limit` — uint32 range 0..1000000
- `/native/router/lisp/service/ethernet/site-registration/limit` — uint32 range 1..4294967295
- `/native/router/lisp/service/ipv4/database-mapping/limit/warning-threshold` — uint8 range 1..100
- `/native/router/lisp/service/ipv4/distance/destinations-summary` — uint8 range 1..255
- `/native/router/lisp/service/ipv4/distance/site-registrations` — uint8 range 1..255
- `/native/router/lisp/service/ipv4/etr/map-server/key/key-0/domain-id` — uint32 range 1..4294967038
- `/native/router/lisp/service/ipv4/etr/map-server/key/key-6/domain-id` — uint32 range 1..4294967038
- `/native/router/lisp/service/ipv4/etr/map-server/key/key-7/domain-id` — uint32 range 1..4294967038
- `/native/router/lisp/service/ipv4/etr/map-server/key/key-pwd/domain-id` — uint32 range 1..4294967038
- `/native/router/lisp/service/ipv4/use-petr-config/use-petr/priority/priority-value` — uint8 range 0..255
- `/native/router/lisp/service/ipv4/use-petr-config/use-petr/priority/weight` — uint8 range 0..100
- `/native/router/lisp/service/ipv6/database-mapping/limit/warning-threshold` — uint8 range 1..100
- `/native/router/lisp/service/ipv6/distance/away` — uint8 range 1..255
- `/native/router/lisp/service/ipv6/distance/dyn-eid` — uint8 range 1..255
- `/native/router/lisp/service/ipv6/distance/publications` — uint8 range 1..255
- `/native/router/lisp/service/ipv6/distance/site-registrations` — uint8 range 1..255
- `/native/router/lisp/service/ipv6/etr/map-server/key/key-0/domain-id` — uint32 range 1..4294967038
- `/native/router/lisp/service/ipv6/etr/map-server/key/key-6/domain-id` — uint32 range 1..4294967038
- `/native/router/lisp/service/ipv6/etr/map-server/key/key-7/domain-id` — uint32 range 1..4294967038
- `/native/router/lisp/service/ipv6/etr/map-server/key/key-pwd/domain-id` — uint32 range 1..4294967038
- `/native/router/lisp/service/ipv6/map-cache-limit/warning-threshold` — uint8 range 0..100
- `/native/router/lisp/service/ipv6/site-registration/limit` — uint32 range 1..4294967295
- `/native/router/lisp/service/ipv6/site-registration/warning-threshold` — uint8 range 1..100
- `/native/router/lisp/service/ipv6/solicit-map-request/max-per-entry` — uint8 range 1..100
- `/native/router/lisp/service/ipv6/use-petr-config/use-petr/priority/priority-value` — uint8 range 0..255
- `/native/router/lisp/service/ipv6/use-petr-config/use-petr/priority/weight` — uint8 range 0..100
- `/native/router/lisp/site/allow-locator-default-etr/instance-id` — uint32 range 0..16777214
- `/native/router/lisp/site/allow-locator-service-etr/instance-id` — uint32 range 0..16777214
- `/native/router/lisp/site/default/allow-locator-default-etr/instance-id` — uint32 range 0..16777214
- `/native/router/lisp/site/eid-prefix/inst-id-any-mac/instance-id-cfg/id` — uint32 range 1..16777214
- `/native/router/lisp/site/eid-prefix/instance-id-cfg/id` — uint32 range 1..16777214
- `/native/router/lisp/site/eid-prefix/prefixes/route-tag-options/route-tag` — uint32 range 0..4294967295
- `/native/router/lisp/site/eid-record/inst-id-any-mac/instance-id-cfg/id` — uint32 range 1..16777214
- `/native/router/lisp/site/eid-record/instance-id-cfg/id` — uint32 range 1..16777214
- `/native/router/lisp/site/eid-record/instance-id-cfg/route-tag-options/route-tag` — uint32 range 0..4294967295
- `/native/router/lisp/site/eid-record/prefixes/route-tag-options/route-tag` — uint32 range 0..4294967295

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
into gen_corpus_v345.py (threshold, threshold-1, threshold+1,
bounds, quartiles and midpoints; multiples/non-multiples
spread for multiple rules). Every tested value lies inside
the leaf's base schema range — the profile is always the
stricter constraint. No pair rules in this tranche (the v271
precedent). Every profile targets DISTINCT leaves within
itself (the v23 guard).

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (highest in use on
disk = P1469, machine-checked in derive_v345.py). v345 train
= **P1517–P1548** (32 profiles: 29 profiles of 4 rules + 3
profiles of 3 rules = 125 rules, in §1 table order); v345
holdout = **P1549/P1550** (reserved — never in any train/dev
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
1. **Holdout-v345** — RS from P1549/P1550 only, split
   `held_out_v345`, zero prompt overlap against every v1–v341
   file, gated in-generator.
2. **RS LISP v53 residue** — profiles P1517–P1548 (part
   `rs_lisp_residue`), prompt-deduped against ALL prior files
   + holdout-v345.
3. **Finalize (staging)** — additions assembly into the staging
   dir, manifest_v345_addendum.json, BUILD_V345_LOG.md
   completion. NO corpus write, NO git commit/push, NO
   coverage refresh.

Split quota: the v318/v341 precedent sets the RS split quota
to the rule count (125 rules -> quota 125), so the realized
split is expected to be about train 1,750 / dev 125
(scenario groups are 5-question blocks; the first groups in
hash order fill the dev quota).

Generator: `gen_corpus_v345.py` in hidden_files/v345probe/
(adapted from gen_corpus_v54.py — same LISP supply and noun
style — with output paths redirected to the staging dir,
version/profile/part tokens updated, the 125 residue paths
and fixed rule specs of §1/§2 baked in as explicit literals,
split quota 125, and finalize rewritten to stage the
additions + manifest without corpus writes or coverage runs).
Verifiers: `verify_v345_common.py`, `verify_v345_rs.py`,
`verify_v345_holdout.py` in hidden_files/v345probe/
(adapted from the v341 verifiers, re-pointed at the staged
files; the RS verifier's profile set is {P1517..P1548} and
the holdout verifier's is {P1549, P1550}).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson
  library -> PM-only. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST**: remains in force for
  L2LISP-subinterface and MFR-subinterface — never touched.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).
