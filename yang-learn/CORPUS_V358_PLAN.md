# Corpus v358 plan — LANE A staging (RS, TWO supplies combined: ip-under-Port-channel v192-ground residue + parameter-map v61-ground residue, FULL passes under the CURRENT selection rule)

Status: written 2026-12-16 BEFORE any v358 generation, lane A
parallel-lane STAGING mode: all outputs land in the staging dir
`hidden_files/continuous-gen/staging/lane-a/v358/`; nothing is
written to `yang-learn/corpus/` and no git commit/push is made —
the coordinator copies the staged files in, re-runs the overlap
checker against the full on-disk corpus, and commits in version
order. Method: pyang facts only; yangson verdicts only vs the
scoped library UNMODIFIED (RS records carry `validation:
{tool: none}` per v23–v357 RS precedent — no yangson arbitration
applies to profile rules; base ranges are pyang facts); fresh
reserved holdout generated FIRST with zero prompt overlap vs
every earlier split/holdout/benchmark and vs the v358 RS
records, gated in-generator AND by an independent fresh checker
on the staged files; independent verification per batch, 0
errors required; drops reported honestly, never
relabeled/padded. $0 spend. NO training, NO Hugging Face
publishing, NO dashboard/coverage refresh in this tranche.

WHY THESE SUPPLIES (machine-checked 2026-12-16, one supply per
probe process: derive_v358a.py / derive_v358b.py +
derive_a_out.txt / derive_b_out.txt + selected_v358a.json /
selected_v358b.json in hidden_files/v358probe/). Both
derivations are DOCUMENT-EXACT: each calls the ground
generator's own classes() table (gen_corpus_v192.classes() /
gen_corpus_v61.classes() — pyang wide load + stmt chain +
scoped-module filter). The wide-facts-cache fallback was tried
first for supply A and over-counted (117 cache candidates vs
the 35 classes() classes, because the chain/scoped-module gates
do not reduce to the cache filter on the interface tree), so
it was NOT used; this is disclosed per the staging protocol.

Supply A — ip under Port-channel (ground v192): the v192
classes() table holds exactly 35 classes, all range (35 range /
0 enumeration), 0 PRE_EXCLUDED — matching the v192 plan §1
derivation. The era RS pass (v193) covered 24 distinct range
paths (parsed machine-checked from the gen_corpus_v193.py P_*
constants, BASE-resolved; all 24 present in the v192 table).
Remaining: 11 range classes. Under the CURRENT selection rule
(single non-union range, width >= 6, not previously RS-covered;
key-target and choice-case classes COUNT as eligible — the
v46/v48 precedent) all 11 are eligible and 0 are excluded: the
two narrowest remaining classes are the ospf auth-type leaves
at uint8 range 0..7, width 7 >= 6. DISCREPANCY vs the tranche
brief: the brief states 10 remaining eligible + 1 width<6
excluded; the machine-checked derivation under the stated rule
gives 11 eligible + 0 excluded (the only width<6 class in the
v192 table, igmp/version uint8 1..3, was already RS-covered by
v193). All 11 are taken, so the eligible RS supply of the v192
ground is EXHAUSTED under the current rule either way (24 v193
+ 11 here = 35 of 35 range classes RS-covered).

Supply B — parameter-map (ground v61; the brief's 'router
parameter-map' supply): the v61 classes() table holds exactly
88 classes — 83 range / 5 enumeration — matching the v61 plan
§1 derivation (88 GO). The era RS pass (v62) covered 34
distinct range paths (parsed machine-checked from the
gen_corpus_v62.py P_* path constants; all 34 present in the
v61 table). Remaining range classes: 49. Under the CURRENT
selection rule all 49 are eligible and 0 are excluded (every
remaining range class is a single non-union range with width
>= 6; the key-target subscriber map-number leaves and the
choice-case aggressive-aging leaves COUNT as eligible). 49
rules taken, so the eligible RS supply of the v61 ground is
EXHAUSTED under the current rule (34 v62 + 49 here = 83 of 83
range classes RS-covered; the 5 enumeration classes keep their
v61 IV depth only).

Combined: 60 rules x 15 questions = 900 RS records, under the
~2,000-record single-tranche bound, so the pass is NOT split
by supply size (the two supplies ship as two parts of one
tranche).

Baseline (verified 2026-12-16): corpus v357 complete; train
234,869 / dev 15,235 / holdouts 48,737; coverage 75,194 raw /
39,780 normalized (97.6%). This is a DEPTH tranche over leaves
already evidenced in v192/v61, so coverage is expected to stay
flat — the gain is RS depth, reported as such (the coordinator
confirms coverage at integration; no refresh is run here).

## 1. Source paths (pyang facts, re-verified 2026-12-16)

### Supply A — 11 range classes from the v192 classes() table, in table order (all under `/native/interface/Port-channel/ip`)

- `/native/interface/Port-channel/ip/igmp/helper-address/udl/CEM-ACR` — uint8 range 0..255
- `/native/interface/Port-channel/ip/igmp/helper-address/udl/Loopback` — uint32 range 0..2147483647
- `/native/interface/Port-channel/ip/igmp/helper-address/udl/MFR` — uint32 range 0..2147483647
- `/native/interface/Port-channel/ip/igmp/mroute-proxy/CEM-ACR` — uint8 range 0..255
- `/native/interface/Port-channel/ip/igmp/mroute-proxy/Loopback` — uint32 range 0..2147483647
- `/native/interface/Port-channel/ip/igmp/mroute-proxy/MFR` — uint32 range 0..2147483647
- `/native/interface/Port-channel/ip/router-ospf/ospf/authentication-key/auth-type` — uint8 range 0..7
- `/native/interface/Port-channel/ip/router-ospf/ospf/message-digest-key/id` — uint8 range 1..255
- `/native/interface/Port-channel/ip/router-ospf/ospf/message-digest-key/md5/auth-type` — uint8 range 0..7
- `/native/interface/Port-channel/ip/router-ospf/ospf/resync-timeout` — uint32 range 1..65535
- `/native/interface/Port-channel/ip/router-ospf/ospf/ttl-security/hops` — uint8 range 1..254

Excluded A (0): none (see the discrepancy note above).

### Supply B — 49 range classes from the v61 classes() table, in table order (all under `/native/parameter-map`)

- `/native/parameter-map/type/inspect-global-deprecate/inspect/global/log/flow-export/template/timeout-rate` — uint32 range 0..65535
- `/native/parameter-map/type/inspect-global-deprecate/inspect/global/max-incomplete/half-open-sessions/aggressive-aging/high-percent` — uint8 range 1..100
- `/native/parameter-map/type/inspect-global-deprecate/inspect/global/max-incomplete/half-open-sessions/aggressive-aging/low-percent` — uint8 range 1..100
- `/native/parameter-map/type/inspect-global-deprecate/inspect/global/max-incomplete/half-open-sessions/number` — uint32 range 1..4294967295
- `/native/parameter-map/type/inspect-global-deprecate/inspect/global/max-incomplete/icmp` — uint32 range 1..4294967295
- `/native/parameter-map/type/inspect-global-deprecate/inspect/global/max-incomplete/tcp` — uint32 range 1..4294967295
- `/native/parameter-map/type/inspect-global-deprecate/inspect/global/max-incomplete/udp` — uint32 range 1..4294967295
- `/native/parameter-map/type/inspect-global-deprecate/inspect/global/per-box/aggressive-aging/high-percent` — uint8 range 1..100
- `/native/parameter-map/type/inspect-global-deprecate/inspect/global/per-box/aggressive-aging/low-percent` — uint8 range 1..100
- `/native/parameter-map/type/inspect-global-deprecate/inspect/global/per-box/max-incomplete/half-open-sessions/aggressive-aging/high-percent` — uint8 range 1..100
- `/native/parameter-map/type/inspect-global-deprecate/inspect/global/per-box/max-incomplete/half-open-sessions/aggressive-aging/low-percent` — uint8 range 1..100
- `/native/parameter-map/type/inspect-global-deprecate/inspect/global/per-box/max-incomplete/half-open-sessions/number` — uint32 range 1..4294967295
- `/native/parameter-map/type/inspect-global-deprecate/inspect/global/per-box/max-incomplete/icmp` — uint32 range 1..4294967295
- `/native/parameter-map/type/inspect-global-deprecate/inspect/global/per-box/max-incomplete/tcp` — uint32 range 1..4294967295
- `/native/parameter-map/type/inspect-global-deprecate/inspect/global/per-box/max-incomplete/udp` — uint32 range 1..4294967295
- `/native/parameter-map/type/inspect-global-deprecate/inspect/global/per-box/tcp/syn-flood/limit` — uint32 range 1..4294967295
- `/native/parameter-map/type/inspect-global-deprecate/inspect/global/tcp/syn-flood/limit` — uint32 range 1..4294967295
- `/native/parameter-map/type/inspect-global/aggressive-aging/high-percent` — uint8 range 1..100
- `/native/parameter-map/type/inspect-global/aggressive-aging/low-percent` — uint8 range 1..100
- `/native/parameter-map/type/inspect-global/max-incomplete/half-open-sessions/aggressive-aging/high-percent` — uint8 range 1..100
- `/native/parameter-map/type/inspect-global/max-incomplete/half-open-sessions/aggressive-aging/low-percent` — uint8 range 1..100
- `/native/parameter-map/type/inspect-global/max-incomplete/icmp` — uint32 range 1..4294967295
- `/native/parameter-map/type/inspect-global/max-incomplete/tcp` — uint32 range 1..4294967295
- `/native/parameter-map/type/inspect-global/max-incomplete/udp` — uint32 range 1..4294967295
- `/native/parameter-map/type/inspect-vrf/max-incomplete/icmp` — uint32 range 1..4294967295
- `/native/parameter-map/type/inspect-vrf/max-incomplete/tcp` — uint32 range 1..4294967295
- `/native/parameter-map/type/inspect-vrf/max-incomplete/udp` — uint32 range 1..4294967295
- `/native/parameter-map/type/inspect-zone/threat-detection/rate/fw-drop/average-threshold` — uint32 range 1..4294967295
- `/native/parameter-map/type/inspect-zone/threat-detection/rate/inspect-drop/average-time-frame` — uint16 range 600..3600
- `/native/parameter-map/type/inspect-zone/threat-detection/rate/inspect-drop/burst-threshold` — uint32 range 1..1000000000
- `/native/parameter-map/type/inspect-zone/threat-detection/rate/syn-attack/average-threshold` — uint32 range 1..4294967295
- `/native/parameter-map/type/inspect-zone/threat-detection/rate/syn-attack/average-time-frame` — uint16 range 600..3600
- `/native/parameter-map/type/inspect/icmp/idle-time/ageout-time` — uint32 range 1..2147483
- `/native/parameter-map/type/inspect/one-minute/low` — uint32 range 1..2147483647
- `/native/parameter-map/type/inspect/sessions/rate/high/time` — uint32 range 1..2147483647
- `/native/parameter-map/type/inspect/sessions/rate/low/time` — uint32 range 1..2147483647
- `/native/parameter-map/type/inspect/tcp/finwait-time/ageout-time` — uint32 range 1..2147483
- `/native/parameter-map/type/inspect/tcp/idle-time/ageout-time` — uint32 range 1..2147483
- `/native/parameter-map/type/inspect/tcp/max-incomplete/host/value` — uint32 range 1..4294967295
- `/native/parameter-map/type/inspect/tcp/synwait-time/ageout-time` — uint32 range 1..2147483
- `/native/parameter-map/type/inspect/udp/half-open/idle-time/ageout-time` — uint32 range 1..2147483
- `/native/parameter-map/type/inspect/udp/half-open/idle-time/timeout` — uint32 range 1..2147483
- `/native/parameter-map/type/inspect/udp/idle-time/ageout-time` — uint32 range 1..2147483
- `/native/parameter-map/type/subscriber/attribute-to-service/map-number/apply-template/num` — uint8 range 1..254
- `/native/parameter-map/type/subscriber/attribute-to-service/map-number/number` — uint8 range 1..254
- `/native/parameter-map/type/webauth-global/webauth/global/timeout/fin-wait/msec` — uint32 range 1..2147483647
- `/native/parameter-map/type/webauth-global/webauth/global/timeout/init-state/sec` — uint32 range 60..3932100
- `/native/parameter-map/type/webauth-global/webauth/global/watch-list/dynamic-expiry-timeout` — uint32 range 0..2147483
- `/native/parameter-map/type/webauth/timeout/fin-wait/msec` — uint32 range 1..2147483647

Excluded B (0): none — every remaining range class is a single
non-union range with width >= 6.

Predicate vocabulary (v271 style): cap, floor, multiple,
exactly. Rule design (fixed BEFORE generation, deterministic):
predicate type rotates cap -> floor -> multiple -> exactly by
class index within each supply; cap threshold = lo +
max(1, 3*span/5), floor threshold = lo + max(1, 2*span/5),
multiple = first multiplier of [1000, 500, 100, 50, 25, 10, 5,
4, 3, 2] with >=3 multiples and >=3 non-multiples in range
(fallback to cap when none qualifies — count disclosed in the
build log), exactly target = lo + span/2; the 15 question
values per rule follow the fixed in-range patterns emitted
into gen_corpus_v358.py (threshold, threshold-1, threshold+1,
bounds, quartiles and midpoints; multiples/non-multiples
spread for multiple rules). Every tested value lies inside
the leaf's base schema range — the profile is always the
stricter constraint. No pair rules in this tranche (the v271
precedent). Every profile targets DISTINCT leaves within
itself (the v23 guard).

## 2. Profiles (fixed BEFORE any generation)

Profile ids continue the global sequence (highest committed
on disk = P1786). v358 train = supply A **P1787–P1789** (3
profiles: 2 profiles of 4 rules + 1 profile of 3 rules = 11
rules, in §1 table order) and supply B **P1790–P1802** (13
profiles: 12 profiles of 4 rules + 1 profile of 1 rule = 49
rules, in §1 table order); v358 holdout = **P1803/P1804**
(reserved — never in any train/dev record; the generator
asserts this). Shape follows the supplies (the v341 final-pass
precedent): no leaf is reused to pad the tranche and no
ineligible leaf is admitted to fill it.

Holdout profiles (2 x 4 rules x 15 = 120 total across both
supplies; generated FIRST; P1803 re-predicates supply A §1
items 1–4 and P1804 re-predicates supply B §1 items 1–4, each
with the NEXT predicate type in the rotation from its train
rule, a different threshold and different question values —
the v23 precedent — so holdout prompts are disjoint from train
prompts by construction as well as by the zero-overlap gate).

## 3. Batch order

0. This plan (written before generating).
1. **Holdout-v358** — RS from P1803/P1804 only, split
   `held_out_v358`, zero prompt overlap against every v1–v357
   file, gated in-generator.
2. **RS ip-Port-channel residue** — profiles P1787–P1789 (part
   `rs_portchannelip_residue`), prompt-deduped against ALL
   prior files + holdout-v358.
3. **RS parameter-map residue** — profiles P1790–P1802 (part
   `rs_parammap_residue`), prompt-deduped against ALL prior
   files + holdout-v358.
4. **Finalize (staging)** — additions assembly into the staging
   dir, manifest_v358_addendum.json, BUILD_V358_LOG.md
   completion. NO corpus write, NO git commit/push, NO
   coverage refresh.

Split quota: the v318/v341 precedent sets the RS split quota
to the rule count, applied per part (supply A: 11 rules ->
quota 11; supply B: 49 rules -> quota 49), so the realized
splits are expected to be about train 154 / dev 11 and train
686 / dev 49 (scenario groups are 5-question blocks; the first
groups in hash order fill the dev quota).

Generator: `gen_corpus_v358.py` in hidden_files/v358probe/
(adapted from the v345 generator template — same RS method —
with output paths redirected to the staging dir,
version/profile/part tokens updated, the 60 residue paths and
fixed rule specs of §1/§2 baked in as explicit literals, split
quotas 11/49 per part, and finalize rewritten to stage the
additions + manifest without corpus writes or coverage runs).
Verifiers: `verify_v358_common.py`, `verify_v358_rs.py`,
`verify_v358_holdout.py` in hidden_files/v358probe/
(adapted from the v345/v357 verifiers, re-pointed at the
staged files; the RS verifier checks each part against its own
profile set — A {P1787..P1789}, B {P1790..P1802} — and the
holdout verifier's set is {P1803, P1804}).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson
  library -> PM-only. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST**: remains in force for
  L2LISP-subinterface and MFR-subinterface — never touched.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).
