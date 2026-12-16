# Corpus v338 build log — DEPTH tranche 335 (RS, ip-under-FastEthernet profiles, second pass, FINAL pass over the eligible supply)

Plan: `yang-learn/CORPUS_V338_PLAN.md` (commit 8ae60a2f3,
committed BEFORE any v338 generation). RS-only tranche over the v160
ip-under-FastEthernet ground — the SECOND and FINAL RS pass over
that supply (the v282–v337 multi-pass precedent): hand-authored
deployment profiles P1425–P1427 train, P1428/P1429 holdout, each
rule a declarative predicate over one of the v160 range classes
disjoint from the v161 leaves, 15 questions per rule,
verdicts computed by the in-generator predicate and re-evaluated
independently by fresh checker code. Method: pyang facts only,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training. Supply disclosure
(plan §1): the v160 GO supply carries 35 classes (35 range / 0
enumeration); 34 of the 35 range classes have RS depth after
this tranche (24 v161 + 10 here) — this tranche takes ALL
10 of the classes that remained eligible under the
established selection rule (single range, width ≥6) after v161,
in `classes()` table order; the one remaining range class
(igmp/version, uint8 1..3, width<6) keeps its v160 IV/SR/TE
depth (derive_v338.py in hidden_files/v338probe/: exactly 35
classes, 35 range / 0 enumeration, 27 SR/TE-eligible, 0
PRE_EXCLUDED, ALL_CLASSES_OK True; the 10 selected relative
paths are identical to the v332 second/final-pass selection after
list-type normalization). Shape disclosure (plan §1,
the v332 final-pass precedent): only 10 eligible leaves remain,
so this tranche is 3 train profiles (4+4+2 rules) × 15 = 150 RS
records and the holdout keeps the standard 2 profiles × 4 rules
× 15 = 120 records — no leaf reused
and no ineligible leaf admitted to pad it to the standard shape.

Baseline: train 217,309 / dev 13,955 / holdouts 46,337; coverage
75,194 raw / 39,780 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v338 (generated FIRST)

Generator: `gen_corpus_v338.py holdout`. Reservations: profiles
P1428/P1429 only.

- generated **120**: RS 120 (P1428 60 / P1429 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v338
- independent verification `verify_v338_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v338.py`, `verify_v338_common.py`,
`verify_v338_holdout.py` and `verify_v338_rs.py` were written
after the plan commit 8ae60a2f3 and are committed with this
batch (same as v20–v337 practice); no v338 generation preceded
the plan commit. The generator was adapted from
gen_corpus_v332.py (disclosed adaptations in CORPUS_V338_PLAN.md
§3) and diffed against it (normalizing the renamed tokens)
before any generation; the only differences are the intended
version/profile/supply/shape changes (the `_rs_profiles318`
function names are carried unchanged from the v332 source, as
in v332 itself). No adaptation fixes were
needed during bring-up.

## Batch 2 — RS (`rs_feip`)

Generator: `gen_corpus_v338.py rs_feip`. Profiles P1425–P1427.

- generated **150**; prompt dedupes **0**
- final **150**: splits train 140 / dev 10 (exactly the
  split predicted in plan §3 for quota 10); verdicts allowed 99 /
  not_allowed 51 (identical counts to v332's RS batch, as
  expected — same predicates and question values, new list type)
- independent verification `verify_v338_rs.py`: **150 checked,
  0 errors** (first run clean)
- holdout re-verified after the train part landed:
  **120 checked, 0 errors**
