# Corpus v366 plan — LANE A staging (RS, router clock v82/v83 supply [0 eligible] + snmp/login/identity/user-name v84/v85 residue, FULL pass under the CURRENT selection rule)

Status: written 2026-12-16 BEFORE any v366 generation, lane A
parallel-lane STAGING mode: all outputs land in the staging dir
`hidden_files/continuous-gen/staging/lane-a/v366/`; nothing is
written to `yang-learn/corpus/` and no git commit/push is made —
the coordinator copies the staged files in, re-runs the overlap
checker against the full on-disk corpus, and commits in version
order. Method: pyang facts only; yangson verdicts only vs
the scoped library UNMODIFIED (RS records carry
`validation: {tool: none}` per v23–v363 RS precedent — no yangson
arbitration applies to profile rules; base ranges are pyang
facts); fresh reserved holdout generated FIRST with zero prompt
overlap vs every earlier split/holdout/benchmark and vs the
v366 RS records, gated in-generator AND by an independent fresh
checker on the staged files; independent verification per
batch, 0 errors required; drops reported honestly, never
relabeled/padded. $0 spend. NO training, NO Hugging Face
publishing, NO dashboard/coverage refresh in this tranche.

WHY THESE SUPPLIES (machine-checked 2026-12-16, derive_v366.py +
derive_clock_out.txt + derive_snmp_login_out.txt +
selected_v366_*.json in hidden_files/v366probe/, one supply
probed per process; each derivation replicates the ground
generator's classes() filter over the pyang wide-facts cache
— the wide-facts-cache fallback of the v345/v349/v353/v357/v361/v363
derivations, since the chain flags are not needed under the
current rule):

Supply 1 — router clock ground (ground tranche v82, RS pass
v83): the v82 ground generator's classes() table holds exactly
14 classes — 8 range / 6 enumeration — matching the v82 plan §1
derivation (14 candidates probed, 0 NO-GO, 14 GO). The era RS
pass (v83) covered 8 distinct range paths (parsed machine-checked
from the gen_corpus_v83.py P_* path constants; all 8 present in
the v82 table). Under the CURRENT selection rule that is ALL 8
range classes, so the remaining eligible count for this supply
is **0**, with 0 rule-excluded — the derivation CONFIRMS the
brief's warning that the clock residue may derive to 0. This
supply contributes NO records to v366; its eligible RS supply
is EXHAUSTED (8 v83 of 8 range classes; the 6 enumeration
classes keep their v82 IV depth only).

Supply 2 — router snmp + login + identity + user-name grounds
(ground tranche v84, RS pass v85): the v84 ground generator's
classes() table holds exactly 46 classes — 37 range / 9
enumeration — matching the v84 plan §1 derivation (52 candidates
probed, 5 NO-GO snmp pimstdmib period leaves, 1 PRE_EXCLUDED
multi-part-range leaf, 46 GO); the brief's ~57-class inventory
figure is NOT confirmed — the machine-checked ground total is
46. The era RS pass (v85) covered 25 distinct range paths
(parsed machine-checked from the gen_corpus_v85.py P_* path
constants; all 25 present in the v84 table). Under the CURRENT
selection rule — single (non-union) ranges with width at least
6, not previously RS-covered, with key-target and choice-case
range classes COUNTING as eligible (the v46/v48 precedent and
the v337–v363 derivations; the v84-era plain-only convention is
NOT applied) — 11 of the 12 remaining range classes are
eligible and 1 is excluded (width < 6, §1). The 11 match
exactly the 12 leaves the v85 plan §1 disclosed as NOT used in
train, minus the width-excluded year leaf. Each of the 11 was
re-verified present in the cached wide facts with type
identical to the classes() table and must/when-free. 11 rules
x 15 questions = 165 RS records, under the ~2,000-record
single-tranche bound, so the pass is NOT split. After this
tranche the eligible RS supplies of BOTH grounds are EXHAUSTED
under the current rule (v82: 8 of 8 range; v84: 25 v85 + 11
here = 36 of 37 range classes RS-covered, the 1 remaining range
class width-excluded; the enumeration classes keep their ground
IV depth only).

Baseline (per tranche brief, verified 2026-12-16): corpus v363
complete; train 238,144 / dev 15,485 / holdouts 49,457; coverage
75,194 raw / 39,780 normalized (97.6%). This is a DEPTH tranche
over leaves already evidenced in v84, so coverage is expected
to stay flat — the gain is RS depth, reported as such (the
coordinator confirms coverage at integration; no refresh is
run here).

## 1. Source paths (pyang facts, re-verified 2026-12-16)

Supply 1 (clock, v82 ground): 0 eligible classes — nothing
selected, nothing excluded by the rule.

Supply 2: 11 range classes selected from the v84 classes()
table, in table order (the derivation's sorted-facts order is
the classes() order):

- `/native/identity/policy/no/absolute-timer` — uint16 range 1..65535
- `/native/identity/policy/no/inactivity-timer` — uint16 range 0..65535
- `/native/identity/policy/no/sgt` — uint16 range 2..65519
- `/native/login/block-config/within` — uint16 range 1..65535
- `/native/login/password-warning-interval/seconds` — uint8 range 0..59
- `/native/login/password-warning-interval/years` — uint8 range 0..99
- `/native/snmp/mib/event/sample/instance/maximum` — uint32 range 0..4294967295
- `/native/snmp/mib/expression/delta/wildcard/maximum` — uint32 range 0..4294967295
- `/native/user-name/type/network-user/guest-user/lifetime/minute` — uint8 range 0..59
- `/native/user-name/type/network-user/guest-user/lifetime/month` — uint8 range 0..11
- `/native/user-name/type/network-user/guest-user/lifetime/second` — uint8 range 0..59

Excluded (1 across both supplies):

- `/native/user-name/type/network-user/guest-user/lifetime/year`
  — uint8 range 0..1 — width 1 < 6 (the current selection rule).
  It keeps its v84 IV depth only.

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
into gen_corpus_v366.py (threshold, threshold-1, threshold+1,
bounds, quartiles and midpoints; multiples/non-multiples
spread for multiple rules). Every tested value lies inside
the leaf's base schema range — the profile is always the
stricter constraint. No pair rules in this tranche (the v271
precedent). Every profile targets DISTINCT leaves within
itself (the v23 guard).

## 2. Profiles (fixed BEFORE any generation)

Profile ids allocate NEW ids starting at P1867 per the tranche
brief (current on-disk highest = P1860; parallel lanes also
allocate from P1867 — collisions are expected and the
coordinator renumbers at integration; this lane is internally
consistent). v366 train = **P1867–P1866** (3 profiles: 2
profiles of 4 rules + 1 profile of 3 rules = 11 rules, in §1
table order — the v358/v360 partial-last-profile precedent);
v366 holdout = **P1867/P1868** (reserved — never in any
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
1. **Holdout-v366** — RS from P1867/P1868 only, split
   `held_out_v366`, zero prompt overlap against every v1–v363
   file, gated in-generator.
2. **RS snmp/login/identity/user-name v84 residue** — profiles
   P1867–P1866 (part `rs_snmp_login_residue`), prompt-deduped
   against ALL prior files + holdout-v366.
3. **Finalize (staging)** — additions assembly into the staging
   dir, manifest_v366_addendum.json, BUILD_V366_LOG.md
   completion. NO corpus write, NO git commit/push, NO
   coverage refresh.

Split quota: the v318/v341 precedent sets the RS split quota
to the rule count (11 rules -> quota 11), so the realized
split is expected to be about train 150 / dev 15
(scenario groups are 5-question blocks; the first groups in
hash order fill the dev quota).

Generator: `gen_corpus_v366.py` in hidden_files/v366probe/
(adapted from the v345 generator template — same RS method —
with output paths redirected to the staging dir,
version/profile/part tokens updated, the 11 residue paths
and fixed rule specs of §1/§2 baked in as explicit literals,
split quota 11, and finalize rewritten to stage the
additions + manifest without corpus writes or coverage runs).
Verifiers: `verify_v366_common.py`, `verify_v366_rs.py`,
`verify_v366_holdout.py` in hidden_files/v366probe/
(adapted from the v345 verifiers, re-pointed at the staged
files; the RS verifier's profile set is {P1867..P1866} and
the holdout verifier's is {P1867, P1868}).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson
  library -> PM-only. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST**: remains in force for
  L2LISP-subinterface and MFR-subinterface — never touched.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).
