# Corpus v297 build log — DEPTH tranche 294 (RS, ip-under-GigabitEthernet profiles, second pass, final partial)

Plan: `yang-learn/CORPUS_V297_PLAN.md` (commit b7e8a47fb,
committed BEFORE any v297 generation). RS-only tranche over the v100
ip-under-GigabitEthernet ground — the SECOND and FINAL RS pass over
that supply (the v282–v296 multi-pass precedent): hand-authored
deployment profiles P1147–P1149 train, P1150/P1151 holdout, each
rule a declarative predicate over one of the v100 range classes
disjoint from the v101 leaves, 15 questions per rule,
verdicts computed by the in-generator predicate and re-evaluated
independently by fresh checker code. Method: pyang facts only,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training. Supply disclosure
(plan §1): the v100 GO supply carries 35 classes (35 range / 0
enumeration); 34 of the 35 range classes have RS depth after
this tranche (24 v101 + 10 here) — this tranche takes ALL
10 of the classes that remained eligible under the
established selection rule (single range, width ≥6) after v101,
in `classes()` table order; the one remaining range class
(igmp/version, uint8 1..3, width<6) keeps its v100 IV/SR/TE
depth (derive_v297.py in hidden_files/v297probe/: exactly 35
classes, 35 range / 0 enumeration, 27 SR/TE-eligible, 0
PRE_EXCLUDED, ALL_CLASSES_OK True). Shape disclosure (plan §1,
the v292 final-pass precedent): only 10 eligible leaves remain,
so this tranche is 3 train profiles (4+4+2 rules) × 15 = 150 RS
records and the holdout keeps the standard 2 profiles × 4 rules
× 15 = 120 records — no leaf reused
and no ineligible leaf admitted to pad it to the standard shape.

Baseline: train 206,509 / dev 13,130 / holdouts 41,792; coverage
75,194 raw / 39,780 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v297 (generated FIRST)

Generator: `gen_corpus_v297.py holdout`. Reservations: profiles
P1150/P1151 only.

- generated **120**: RS 120 (P1150 60 / P1151 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v297
- independent verification `verify_v297_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v297.py`, `verify_v297_common.py`,
`verify_v297_holdout.py` and `verify_v297_rs.py` were written
after the plan commit b7e8a47fb and are committed with this
batch (same as v20–v296 practice); no v297 generation preceded
the plan commit. The generator was adapted from
gen_corpus_v296.py (disclosed adaptations in CORPUS_V297_PLAN.md
§3) and diffed against it (normalizing the renamed tokens)
before any generation; the only differences are the intended
version/profile/supply/shape changes. Two adaptation fixes were
applied during that bring-up, before any generation: the
profile-id absence assert initially fired on the
not-yet-replaced v296 profile functions (check moved after the
block replacement), and the profiles block regex initially
missed because `_rs_profiles296` carries no `v296` token for
the generic rename (pattern corrected to the 296 name) — no
code or data affected.

## Batch 2 — RS (`rs_ip`)

Generator: `gen_corpus_v297.py rs_ip`. Profiles P1147–P1149.

- generated **150**; prompt dedupes **0**
- final **150**: splits train 140 / dev 10 (exactly the
  split predicted in plan §3 for quota 10); verdicts allowed 99 /
  not_allowed 51
- independent verification `verify_v297_rs.py`: **150 checked,
  0 errors** (first run clean)
- holdout re-verified after the train part landed:
  **120 checked, 0 errors**
