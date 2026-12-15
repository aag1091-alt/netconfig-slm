# Corpus v291 build log — DEPTH tranche 288 (RS, GigabitEthernet interface-native profiles, second pass)

Plan: `yang-learn/CORPUS_V291_PLAN.md` (commit b5179276b, committed
BEFORE any v291 generation). RS-only tranche over the v93
GigabitEthernet interface-native ground — the SECOND RS pass over
that supply (the v282–v290 multi-pass precedent): hand-authored
deployment profiles P1105–P1110 train, P1111/P1112 holdout, each
rule a declarative predicate over one of the v93 range classes
disjoint from the 24 v94 first-pass leaves, 15 questions per
rule, verdicts computed by the in-generator predicate and
re-evaluated independently by fresh checker code. Method: pyang
facts only, fresh reserved holdout first with zero overlap,
independent verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training. Supply disclosure
(plan §1): the v93 GO supply carries 113 classes (86 range /
27 enumeration); 45 of the 62 range classes not RS-covered by
v94 are eligible under the established selection rule (single
range, width ≥6); this tranche takes the first 24 in
`classes()` table order (derive_v291.py in
hidden_files/v291probe/: exactly 113 classes, 86 range /
27 enumeration, 77 SR/TE-eligible, 1 PRE_EXCLUDED,
ALL_CLASSES_OK True).

Baseline: train 204,839 / dev 13,000 / holdouts 41,147; coverage
75,194 raw / 39,780 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v291 (generated FIRST)

Generator: `gen_corpus_v291.py holdout`. Reservations: profiles
P1111/P1112 only.

- generated **120**: RS 120 (P1111 60 / P1112 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v291
- independent verification `verify_v291_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v291.py`, `verify_v291_common.py`,
`verify_v291_holdout.py` and `verify_v291_rs.py` were written
after the plan commit b5179276b and are committed with this
batch (same as v20–v290 practice); no v291 generation preceded
the plan commit. The generator was adapted from
gen_corpus_v94.py (disclosed adaptations in CORPUS_V291_PLAN.md
§3) and diffed against it (normalizing the renamed tokens)
before any generation; the only differences are the intended
version/profile/supply changes.

## Batch 2 — RS (`rs_gi`)

Generator: `gen_corpus_v291.py rs_gi`. Profiles P1105–P1110.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25 (exactly the
  standard RS split for quota 24); verdicts allowed 231 /
  not_allowed 129
- independent verification `verify_v291_rs.py`: **360 checked,
  0 errors** (first run clean)
- holdout re-verified after the train part landed:
  **120 checked, 0 errors**
