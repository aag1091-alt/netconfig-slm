# Corpus v332 build log — DEPTH tranche 329 (RS, ip-under-FourHundredGigE profiles, second pass, final partial)

Plan: `yang-learn/CORPUS_V332_PLAN.md` (commit 894e77481,
committed BEFORE any v332 generation). RS-only tranche over the v150
ip-under-FourHundredGigE ground — the SECOND and FINAL RS pass over
that supply (the v282–v331 multi-pass precedent): hand-authored
deployment profiles P1379–P1381 train, P1382/P1383 holdout, each
rule a declarative predicate over one of the v150 range classes
disjoint from the v151 leaves, 15 questions per rule,
verdicts computed by the in-generator predicate and re-evaluated
independently by fresh checker code. Method: pyang facts only,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training. Supply disclosure
(plan §1): the v150 GO supply carries 35 classes (35 range / 0
enumeration); 34 of the 35 range classes have RS depth after
this tranche (24 v151 + 10 here) — this tranche takes ALL
10 of the classes that remained eligible under the
established selection rule (single range, width ≥6) after v151,
in `classes()` table order; the one remaining range class
(igmp/version, uint8 1..3, width<6) keeps its v150 IV/SR/TE
depth (derive_v332.py in hidden_files/v332probe/: exactly 35
classes, 35 range / 0 enumeration, 27 SR/TE-eligible, 0
PRE_EXCLUDED, ALL_CLASSES_OK True; the 10 selected relative
paths are identical to the v325 second/final-pass selection after
list-type normalization). Shape disclosure (plan §1,
the v325 final-pass precedent): only 10 eligible leaves remain,
so this tranche is 3 train profiles (4+4+2 rules) × 15 = 150 RS
records and the holdout keeps the standard 2 profiles × 4 rules
× 15 = 120 records — no leaf reused
and no ineligible leaf admitted to pad it to the standard shape.

Baseline: train 215,499 / dev 13,815 / holdouts 45,617; coverage
75,194 raw / 39,780 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v332 (generated FIRST)

Generator: `gen_corpus_v332.py holdout`. Reservations: profiles
P1382/P1383 only.

- generated **120**: RS 120 (P1382 60 / P1383 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v332
- independent verification `verify_v332_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v332.py`, `verify_v332_common.py`,
`verify_v332_holdout.py` and `verify_v332_rs.py` were written
after the plan commit 894e77481 and are committed with this
batch (same as v20–v331 practice); no v332 generation preceded
the plan commit. The generator was adapted from
gen_corpus_v325.py (disclosed adaptations in CORPUS_V332_PLAN.md
§3) and diffed against it (normalizing the renamed tokens)
before any generation; the only differences are the intended
version/profile/supply/shape changes (the `_rs_profiles318`
function names are carried unchanged from the v325 source, as
in v325 itself). No adaptation fixes were
needed during bring-up beyond the rs332/hrs332 group-prefix
bump, applied before any generation.

## Batch 2 — RS (`rs_400ip`)

Generator: `gen_corpus_v332.py rs_400ip`. Profiles P1379–P1381.

- generated **150**; prompt dedupes **0**
- final **150**: splits train 140 / dev 10 (exactly the
  split predicted in plan §3 for quota 10); verdicts allowed 99 /
  not_allowed 51 (identical counts to v325's RS batch, as
  expected — same predicates and question values, new list type)
- independent verification `verify_v332_rs.py`: **150 checked,
  0 errors** (first run clean)
- holdout re-verified after the train part landed:
  **120 checked, 0 errors**
