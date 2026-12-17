# Corpus v364 plan — LANE C staging (RS, domain + hw-module + redundancy v78 ground residue, FULL pass under the CURRENT selection rule)

Status: written 2026-12-16 BEFORE any v364 generation, lane C
parallel-lane STAGING mode: all outputs land in the staging dir
`hidden_files/continuous-gen/staging/lane-c/v364/`; nothing is
written to `yang-learn/corpus/` and no git commit/push is made —
the coordinator copies the staged files in, re-runs the overlap
checker against the full on-disk corpus, and commits in version
order. Method: pyang facts only; yangson verdicts only vs
the scoped library UNMODIFIED (RS records carry
`validation: {tool: none}` per v23–v361 RS precedent — no yangson
arbitration applies to profile rules; base ranges are pyang
facts); fresh reserved holdout generated FIRST with zero prompt
overlap vs every earlier split/holdout/benchmark and vs the
v364 RS records, gated in-generator AND by an independent fresh
checker on the staged files; independent verification per
batch, 0 errors required; drops reported honestly, never
relabeled/padded. $0 spend. NO training, NO Hugging Face
publishing, NO dashboard/coverage refresh in this tranche.

WHY THIS SUPPLY (machine-checked 2026-12-16, derive_v364.py +
derive_out.txt + selected_v364.json in hidden_files/v364probe/;
the derivation replicates the gen_corpus_v78.classes() filter
over the pyang wide-facts cache — the wide-facts-cache fallback
of the v345/v349/v353/v357/v361 derivations, since the chain
flags are not needed under the current rule): the v78 ground
generator's classes() table holds exactly 51 classes — 38 range
/ 13 enumeration — matching the v78 plan §1 derivation (58
candidates probed, 7 NO-GO, 51 GO; per tree: domain 17 = 12
range / 5 enum, hw-module 17 = 12 range / 5 enum, redundancy 17
= 14 range / 3 enum). The coordinator's inventory estimate of
~54 classes for this supply is superseded by this machine-
checked count of 51. The era RS pass (v79) covered 33 distinct
range paths (parsed machine-checked from the gen_corpus_v79.py
P_* path constants; all 33 present in the v78 table). Under
the CURRENT selection rule — single (non-union) ranges with
width at least 6, not previously RS-covered, with key-target
and choice-case range classes COUNTING as eligible (the
v46/v48 precedent and the v337–v361 derivations; the v78/v79-
era plain-only convention is NOT applied) — 4 of the 5
remaining range classes are eligible and 1 is excluded
(`/native/redundancy/application/redundancy/group/id`, uint8
range 1..2, width 1 < 6). Each of the 4 was re-verified present
in the cached wide facts with type identical to the classes()
table and must/when-free. 4 rules x 15 questions = 60 RS
records, under the ~2,000-record single-tranche bound, so the
pass is NOT split. After this tranche the eligible RS supply
of the v78 domain/hw-module/redundancy ground is EXHAUSTED
under the current rule (33 v79 + 4 here = 37 of 38 range
classes RS-covered; the 1 width<6 class and the 13 enumeration
classes keep their v78 IV depth only).

Baseline (per tranche brief, 2026-12-16): corpus v361
complete; train 237,544 / dev 15,440 / holdouts 49,217. This
is a DEPTH tranche over leaves already evidenced in v78, so
coverage is expected to stay flat — the gain is RS depth,
reported as such (the coordinator confirms coverage at
integration; no refresh is run here).

## 1. Source paths (pyang facts, re-verified 2026-12-16)

4 range classes selected from the v78 classes() table, in
table order (the derivation's sorted-facts order is the
classes() order). Per-ground counts: domain 1, hw-module 2,
redundancy 1.

- `/native/domain/vrf/master/advanced/traffic-class-ageout-timer/interval` — uint16 range 5..65535
- `/native/hw-module/switch/breakout/range/start-endport/end-port` — uint8 range 1..64
- `/native/hw-module/switch/breakout/range/start-endport/start-port` — uint8 range 1..64
- `/native/redundancy/application/redundancy/protocol/authentication/md5/key-string/timeout` — uint16 range 0..32767

Excluded (1): `/native/redundancy/application/redundancy/group/id`
— uint8 range 1..2, width 1 < 6 (the v79 plan already noted
this range leaves almost no room for a stricter non-degenerate
profile predicate). No remaining class is multi-range/union.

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
into gen_corpus_v364.py (threshold, threshold-1, threshold+1,
bounds, quartiles and midpoints; multiples/non-multiples
spread for multiple rules). Every tested value lies inside
the leaf's base schema range — the profile is always the
stricter constraint. No pair rules in this tranche (the v271
precedent). Every profile targets DISTINCT leaves within
itself (the v23 guard).

## 2. Profiles (fixed BEFORE any generation)

Profile ids are allocated NEW starting at P1861 per the
tranche brief (the current on-disk highest is P1844); other
lanes allocate from P1861 in parallel — collisions are
expected and the coordinator renumbers at integration; this
lane is internally consistent, sequential, no gaps. v364
train = **P1861** (1 profile of 4 rules = 4 rules, in §1 table
order); v364 holdout = **P1862/P1863** (reserved — never in
any train/dev record; the generator asserts this). Shape
follows the supply (the v341 final-pass precedent): no leaf
is reused to pad the tranche and no ineligible leaf is
admitted to fill it.

Holdout profiles (2 x 4 rules x 15 = 120 total; generated
FIRST; every rule re-predicates one of the 4 train leaves
(§1 items 1–4) — P1862 with the NEXT predicate type in the
rotation from its train rule, P1863 with the predicate type
TWO steps ahead — each with a different threshold and
different question values (the v23 precedent, extended to two
holdout profiles over a 4-leaf supply) — so holdout prompts
are disjoint from train prompts by construction as well as
by the zero-overlap gate).

## 3. Batch order

0. This plan (written before generating).
1. **Holdout-v364** — RS from P1862/P1863 only, split
   `held_out_v364`, zero prompt overlap against every v1–v361
   file, gated in-generator.
2. **RS domain+hw-module+redundancy v78 residue** — profile
   P1861 (part `rs_dhr_residue`), prompt-deduped against ALL
   prior files + holdout-v364.
3. **Finalize (staging)** — additions assembly into the staging
   dir, manifest_v364_addendum.json, BUILD_V364_LOG.md
   completion. NO corpus write, NO git commit/push, NO
   coverage refresh.

Split quota: the v318/v341 precedent sets the RS split quota
to the rule count (4 rules -> quota 4), so the realized split
is expected to be about train 55 / dev 5 (scenario groups are
5-question blocks; the first groups in hash order fill the
dev quota).

Generator: `gen_corpus_v364.py` in hidden_files/v364probe/
(adapted from the v361 generator — same RS method — with
output paths redirected to the staging dir, version/profile/
part tokens updated, the 4 residue paths and fixed rule specs
of §1/§2 baked in as explicit literals, split quota 4, and
finalize rewritten to stage the additions + manifest without
corpus writes or coverage runs). Verifiers:
`verify_v364_common.py`, `verify_v364_rs.py`,
`verify_v364_holdout.py` in hidden_files/v364probe/ (adapted
from the v361 verifiers, re-pointed at the staged files; the
RS verifier's profile set is {P1861} and the holdout
verifier's is {P1862, P1863}).

## 4. Blockers (carried, unchanged)

- **B1 (library)**: BGP/RIP absent from the scoped yangson
  library -> PM-only. Library unmodified.
- **VRF_DEF_MUST**: out of scope, unchanged.
- **PCS_PARENT_MUST**: remains in force for
  L2LISP-subinterface and MFR-subinterface — never touched.
- **NO_RENDERER**: PV skipped for the new families, unchanged.
- Reserved holdout pools stay holdout-only — never reused for
  train (hard rule).
