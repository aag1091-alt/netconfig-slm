# Corpus v368 plan — LANE D staging (RS, v88-ground errdisable + pnp + system + mac + service-template + mac-address-table + username residue, FULL pass under the CURRENT selection rule)

Status: written 2026-12-16 BEFORE any v368 generation, lane D
parallel-lane STAGING mode: all outputs land in the staging dir
`hidden_files/continuous-gen/staging/lane-d/v368/`; nothing is
written to `yang-learn/corpus/` and no git commit/push is made —
the coordinator copies the staged files in, re-runs the overlap
checker against the full on-disk corpus, and commits in version
order. Method: pyang facts only; yangson verdicts only vs
the scoped library UNMODIFIED (RS records carry
`validation: {tool: none}` per v23–v363 RS precedent — no yangson
arbitration applies to profile rules; base ranges are pyang
facts); fresh reserved holdout generated FIRST with zero prompt
overlap vs every earlier split/holdout/benchmark and vs the
v368 RS records, gated in-generator AND by an independent fresh
checker on the staged files; independent verification per
batch, 0 errors required; drops reported honestly, never
relabeled/padded. $0 spend. NO training, NO Hugging Face
publishing, NO dashboard/coverage refresh in this tranche.

WHY THIS SUPPLY (machine-checked 2026-12-16, derive_v368.py +
derive_v368_out.txt + selected_v368_v88grounds.json in
hidden_files/v368probe/; the derivation replicates the ground
generator's classes() filter over the pyang wide-facts cache
— the wide-facts-cache fallback of the v345/v349/v353/v357/
v361/v363 derivations, since the chain flags are not needed
under the current rule):

Supply — the seven v88-ground trees (ground tranche v88, RS
pass v89): the v88 ground generator's classes() table holds
exactly 42 classes — 36 range / 6 enumeration — matching the
v88 plan §1 derivation (51 candidates before NO-GO: 6 NO-GO +
3 PRE_EXCLUDED via the _values_for replication, 42 GO). The
era RS pass (v89) covered 25 distinct range paths (parsed
machine-checked from the gen_corpus_v89.py P_* path constants;
all 25 present in the v88 table). Under the CURRENT selection
rule — single (non-union) ranges with width at least 6, not
previously RS-covered, with key-target and choice-case range
classes COUNTING as eligible (the v46/v48 precedent and the
v337–v363 derivations; the v88-era plain-only convention is
NOT applied) — all 11 remaining range classes are eligible
and 0 are excluded. Per-tree remaining: errdisable 2,
mac-address-table 3, pnp 3, system 3; mac 0, service-template
0 and username 0 (those three trees' range classes were fully
covered by v89 — they derive to 0 here and contribute no
records). The unverified ~54-class inventory estimate is NOT
confirmed: the machine-checked ground total is 42 classes.
Each of the 11 was re-verified present in the cached wide
facts with type identical to the classes() table and
must/when-free. 11 rules x 15 questions = 165 RS records,
under the ~2,000-record single-tranche bound, so the pass is
NOT split. After this tranche the eligible RS supply of the
v88 grounds is EXHAUSTED under the current rule (25 v89 + 11
here = 36 of 36 range classes RS-covered; the 6 enumeration
classes keep their v88 IV depth only).

Baseline (per tranche brief, verified 2026-12-16): corpus v363
complete; train 238,144 / dev 15,485 / holdouts 49,457; coverage
75,194 raw / 39,780 normalized (97.6%). This is a DEPTH tranche
over leaves already evidenced in v88, so coverage is expected
to stay flat — the gain is RS depth, reported as such (the
coordinator confirms coverage at integration; no refresh is
run here).

## 1. Source paths (pyang facts, re-verified 2026-12-16)

11 range classes selected from the v88 classes() table, in
table order (the derivation's sorted-facts order is the
classes() order):

- `/native/errdisable/flap-setting/cause/pagp-flap/max-flaps` — uint8 range 1..100
- `/native/errdisable/flap-setting/cause/pagp-flap/time` — uint8 range 1..120
- `/native/mac-address-table/learning/vlan/id` — uint16 range 1..4094
- `/native/mac-address-table/learning/vlan/module` — uint8 range 1..9
- `/native/mac-address-table/limit/bdomain/number` — uint16 range 1..4095
- `/native/pnp/profile/transport/https/host/port` — uint16 range 1..65535
- `/native/pnp/profile/transport/https/ipv4/port` — uint16 range 1..65535
- `/native/pnp/profile/transport/https/ipv6/port` — uint16 range 1..65535
- `/native/system/debug/shell/switch/switch-number` — uint8 range 1..9
- `/native/system/disable/password/recovery/switch/number` — uint8 range 1..9
- `/native/system/ignore/startupconfig/switch/number` — uint8 range 1..9

Excluded (0): none — every remaining range class is a single
non-union range with width >= 6. (Two of the 11 —
`/native/mac-address-table/learning/vlan/id` and
`/native/mac-address-table/limit/bdomain/number` — are
key-target classes, eligible under the current rule.)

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
into gen_corpus_v368.py (threshold, threshold-1, threshold+1,
bounds, quartiles and midpoints; multiples/non-multiples
spread for multiple rules). Every tested value lies inside
the leaf's base schema range — the profile is always the
stricter constraint. No pair rules in this tranche (the v271
precedent). Every profile targets DISTINCT leaves within
itself (the v23 guard).

## 2. Profiles (fixed BEFORE any generation)

Profile ids allocate NEW ids starting at P1874 per the tranche
brief (current on-disk highest = P1860; parallel lanes also
allocate from P1874 — collisions are expected and the
coordinator renumbers at integration; this lane is internally
consistent). v368 train = **P1874–P1876** (3 profiles: 2
profiles of 4 rules + 1 profile of 3 rules = 11 rules, in §1
table order — the v358/v360 partial-last-profile precedent);
v368 holdout = **P1877/P1878** (reserved — never in any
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
1. **Holdout-v368** — RS from P1877/P1878 only, split
   `held_out_v368`, zero prompt overlap against every v1–v363
   file, gated in-generator.
2. **RS v88-grounds residue** — profiles P1874–P1876 (part
   `rs_v88grounds_residue`), prompt-deduped against ALL prior
   files + holdout-v368.
3. **Finalize (staging)** — additions assembly into the staging
   dir, manifest_v368_addendum.json, BUILD_V368_LOG.md
   completion. NO corpus write, NO git commit/push, NO
   coverage refresh.

Split quota: the v318/v341 precedent sets the RS split quota
to the rule count (11 rules -> quota 11), so the realized
split is expected to be about train 150 / dev 15
(scenario groups are 5-question blocks; the first groups in
hash order fill the dev quota).

Generator: `gen_corpus_v368.py` in hidden_files/v368probe/
(adapted from the v345 generator template — same RS method —
with output paths redirected to the staging dir,
version/profile/part tokens updated, the 11 residue paths
and fixed rule specs of §1/§2 baked in as explicit literals,
split quota 11, and finalize rewritten to stage the
additions + manifest without corpus writes or coverage runs).
Verifiers: `verify_v368_common.py`, `verify_v368_rs.py`,
`verify_v368_holdout.py` in hidden_files/v368probe/
(adapted from the v345 verifiers, re-pointed at the staged
files; the RS verifier's profile set is {P1874..P1876} and
the holdout verifier's is {P1877, P1878}).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson
  library -> PM-only. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST**: remains in force for
  L2LISP-subinterface and MFR-subinterface — never touched.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).
