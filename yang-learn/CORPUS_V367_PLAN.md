# Corpus v367 plan — LANE B staging (RS, router archive+exception+memory+process+scheduler+service v86/v87 supply residue, FULL pass under the CURRENT selection rule)

Status: written 2026-12-16 BEFORE any v367 generation, lane B
parallel-lane STAGING mode: all outputs land in the staging dir
`hidden_files/continuous-gen/staging/lane-b/v367/`; nothing is
written to `yang-learn/corpus/` and no git commit/push is made —
the coordinator copies the staged files in, re-runs the overlap
checker against the full on-disk corpus, and commits in version
order. Method: pyang facts only; yangson verdicts only vs
the scoped library UNMODIFIED (RS records carry
`validation: {tool: none}` per v23–v363 RS precedent — no yangson
arbitration applies to profile rules; base ranges are pyang
facts); fresh reserved holdout generated FIRST with zero prompt
overlap vs every earlier split/holdout/benchmark and vs the
v367 RS records, gated in-generator AND by an independent fresh
checker on the staged files; independent verification per
batch, 0 errors required; drops reported honestly, never
relabeled/padded. $0 spend. NO training, NO Hugging Face
publishing, NO dashboard/coverage refresh in this tranche.

WHY THIS SUPPLY (machine-checked 2026-12-16, derive_v367.py +
derive_sys_out.txt + selected_v367_sys.json in
hidden_files/v367probe/; the derivation replicates the ground
generator's classes() filter over the pyang wide-facts cache
— the wide-facts-cache fallback of the v345/v349/v353/v357/
v361/v363 derivations, since the chain flags are not needed
under the current rule):

Supply — router archive + exception + memory + process +
scheduler + service grounds (ground tranche v86, RS pass v87):
the v86 ground generator's classes() table holds exactly 36
classes — 35 range / 1 enumeration — matching the v86 plan §1
derivation (55 candidates probed across the six trees plus the
sibling buffers tree: archive 4, buffers 19, exception 2,
memory 5, process 15, scheduler 4, service 6; 17 buffers
classes NO-GO and 2 buffers candidates PRE_EXCLUDED, all in
buffers, so the six chosen trees contribute all 36 GO classes:
archive 4, exception 2, memory 5, process 15, scheduler 4,
service 6). The era RS pass (v87) covered 25 distinct range
paths (parsed machine-checked from the gen_corpus_v87.py P_*
path constants; all 25 present in the v86 table: archive 3,
exception 2, memory 5, process 5, scheduler 4, service 6).
Under the CURRENT selection rule — single (non-union) ranges
with width at least 6, not previously RS-covered, with
key-target and choice-case range classes COUNTING as eligible
(the v46/v48 precedent and the v337–v363 derivations; the
v86-era plain-only convention is NOT applied) — the remaining
eligible count is **10**, all in process, with 0 rule-excluded.
Per-ground remaining eligible: archive 0, exception 0, memory
0, process 10, scheduler 0, service 0 — the archive, exception,
memory, scheduler and service grounds each derive to **0
eligible** (their range classes are fully RS-covered by v87:
archive 3 of 3 range, exception 2 of 2, memory 5 of 5,
scheduler 4 of 4, service 6 of 6); they contribute NO records
and are NOT padded. The 10 remaining match exactly the 10
process cpu-threshold range leaves the v87 plan §1/§5
disclosed as NOT used in v87 train (25 v87 of 35 range
classes). Each of the 10 was re-verified present in the cached
wide facts with type identical to the classes() table and
must/when-free. 10 rules x 15 questions = 150 RS records,
under the ~2,000-record single-tranche bound, so the pass is
NOT split. After this tranche the eligible RS supply of this
ground is EXHAUSTED under the current rule (25 v87 + 10 here
= 35 of 35 range classes RS-covered; the 1 enumeration class
keeps its v86 IV depth only). The coordinator inventory
estimate of ~57 classes is superseded by this machine-checked
count: 36 ground classes, 10 remaining eligible.

Baseline (per tranche brief, verified 2026-12-16): corpus v363
complete; train 238,144 / dev 15,485 / holdouts 49,457; coverage
75,194 raw / 39,780 normalized (97.6%). This is a DEPTH tranche
over leaves already evidenced in v86, so coverage is expected
to stay flat — the gain is RS depth, reported as such (the
coordinator confirms coverage at integration; no refresh is
run here).

## 1. Source paths (pyang facts, re-verified 2026-12-16)

10 range classes selected from the v86 classes() table, in
table order (the derivation's sorted-facts order is the
classes() order), all under `/native/process/`:

- `/native/process/cpu/threshold/type/interrupt/rising/cpu-range/interval/cpu-range/cpu-range` — uint32 range 5..86400
- `/native/process/cpu/threshold/type/interrupt/rising/cpu-range/interval/cpu-range/falling/cpu-range/cpu-range` — uint8 range 1..100
- `/native/process/cpu/threshold/type/interrupt/rising/cpu-range/interval/cpu-range/falling/cpu-range/interval` — uint32 range 5..86400
- `/native/process/cpu/threshold/type/process/rising/cpu-range/cpu-range` — uint8 range 1..100
- `/native/process/cpu/threshold/type/process/rising/cpu-range/interval/cpu-range/cpu-range` — uint32 range 5..86400
- `/native/process/cpu/threshold/type/process/rising/cpu-range/interval/cpu-range/falling/cpu-range/cpu-range` — uint8 range 1..100
- `/native/process/cpu/threshold/type/process/rising/cpu-range/interval/cpu-range/falling/cpu-range/interval` — uint32 range 5..86400
- `/native/process/cpu/threshold/type/total/rising/cpu-range/cpu-range` — uint8 range 1..100
- `/native/process/cpu/threshold/type/total/rising/cpu-range/interval/cpu-range/cpu-range` — uint32 range 5..86400
- `/native/process/cpu/threshold/type/total/rising/cpu-range/interval/cpu-range/falling/cpu-range/cpu-range` — uint8 range 1..100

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
into gen_corpus_v367.py (threshold, threshold-1, threshold+1,
bounds, quartiles and midpoints; multiples/non-multiples
spread for multiple rules). Every tested value lies inside
the leaf's base schema range — the profile is always the
stricter constraint. No pair rules in this tranche (the v271
precedent). Every profile targets DISTINCT leaves within
itself (the v23 guard).

## 2. Profiles (fixed BEFORE any generation)

Profile ids allocate NEW ids starting at P1869 per the tranche
brief (current on-disk highest = P1860; parallel lanes also
allocate from P1869 — collisions are expected and the
coordinator renumbers at integration; this lane is internally
consistent). v367 train = **P1869–P1871** (3 profiles: 2
profiles of 4 rules + 1 profile of 2 rules = 10 rules, in §1
table order — the v358/v360 partial-last-profile precedent);
v367 holdout = **P1872/P1873** (reserved — never in any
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
1. **Holdout-v367** — RS from P1872/P1873 only, split
   `held_out_v367`, zero prompt overlap against every v1–v363
   file, gated in-generator.
2. **RS archive/exception/memory/process/scheduler/service
   v86 residue** — profiles P1869–P1871 (part
   `rs_sys_residue`), prompt-deduped against ALL prior files +
   holdout-v367.
3. **Finalize (staging)** — additions assembly into the staging
   dir, manifest_v367_addendum.json, BUILD_V367_LOG.md
   completion. NO corpus write, NO git commit/push, NO
   coverage refresh.

Split quota: the v318/v341 precedent sets the RS split quota
to the rule count (10 rules -> quota 10), so the realized
split is expected to be about train 140 / dev 10
(scenario groups are 5-question blocks; the first groups in
hash order fill the dev quota).

Generator: `gen_corpus_v367.py` in hidden_files/v367probe/
(adapted from the v345 generator template — same RS method —
with output paths redirected to the staging dir,
version/profile/part tokens updated, the 10 residue paths
and fixed rule specs of §1/§2 baked in as explicit literals,
split quota 10, and finalize rewritten to stage the
additions + manifest without corpus writes or coverage runs).
Verifiers: `verify_v367_common.py`, `verify_v367_rs.py`,
`verify_v367_holdout.py` in hidden_files/v367probe/
(adapted from the v345 verifiers, re-pointed at the staged
files; the RS verifier's profile set is {P1869..P1871} and
the holdout verifier's is {P1872, P1873}).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson
  library -> PM-only. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST**: remains in force for
  L2LISP-subinterface and MFR-subinterface — never touched.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).
