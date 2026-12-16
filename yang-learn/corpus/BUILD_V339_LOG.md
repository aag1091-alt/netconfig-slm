# Corpus v339 build log — DEPTH tranche 336 (RS, AppGigabitEthernet interface-native profiles, second pass, FULL-SUPPLY / FINAL pass over the eligible supply)

Plan: `yang-learn/CORPUS_V339_PLAN.md` (commit 32616b665,
committed BEFORE any v339 generation). RS-only tranche over the v164
AppGigabitEthernet interface-native ground — the SECOND and FINAL RS pass over
that supply, FULL-SUPPLY (the v282–v338 multi-pass precedent): hand-authored
deployment profiles P1430–P1441 train, P1442/P1443 holdout, each
rule a declarative predicate over one of the v164 range classes
disjoint from the v165 leaves, 15 questions per rule,
verdicts computed by the in-generator predicate and re-evaluated
independently by fresh checker code. Method: pyang facts only,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training. Supply selection
(plan status): every FastEthernet supply is RS-exhausted
(native v334 final, ospfv3 v337 final, ip v338 final), and the
two remaining FastEthernet supplies were re-probed this run and
are both already fully RS-covered in their first passes —
isis-under-FastEthernet (v158: 42 classes, 24 range; v159 used
all 24; remaining eligible 0) and ipv6-under-FastEthernet
(v162: 11 classes, 9 range; v163 used all 9; remaining eligible
0) — so the next supply in the global first-pass order is the
AppGigabitEthernet interface-native supply (v164/v165).
Supply disclosure
(plan §1): the v164 GO supply carries 113 classes (86 range / 27
enumeration); 69 of the 86 range classes have RS depth after
this tranche (24 v165 + 45 here) — this tranche takes ALL
45 of the classes that remained eligible under the
established selection rule (single range, width ≥6) after v165,
in `classes()` table order; the 17 remaining range classes
(1 width<6, 16 multi-range/typedef) and all 27 enumeration
classes keep their v164 IV/SR/TE depth (derive_v339.py in hidden_files/v339probe/: exactly 113
classes, 86 range / 27 enumeration, 77 SR/TE-eligible, 1
PRE_EXCLUDED, ALL_CLASSES_OK True; the 45 selected relative
paths are identical, in order, to the v333 selection (24)
followed by the v334 selection (21) over the FastEthernet
counterpart supply). Shape: 45 eligible leaves fill eleven
standard 4-rule train profiles plus one final 1-rule train
profile, so this tranche is 12 train profiles (45 rules) × 15 = 675 RS
records and the holdout keeps the standard 2 profiles × 4 rules
× 15 = 120 records — no leaf reused
and no ineligible leaf admitted to pad it.

Baseline: train 217,449 / dev 13,965 / holdouts 46,457; coverage
75,194 raw / 39,780 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v339 (generated FIRST)

Generator: `gen_corpus_v339.py holdout`. Reservations: profiles
P1442/P1443 only.

- generated **120**: RS 120 (P1442 60 / P1443 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v339
- independent verification `verify_v339_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v339.py`, `verify_v339_common.py`,
`verify_v339_holdout.py` and `verify_v339_rs.py` were written
after the plan commit 32616b665 and are committed with this
batch (same as v20–v338 practice); no v339 generation preceded
the plan commit. The generator was adapted from
gen_corpus_v333.py with the v334 train profiles spliced in
(disclosed adaptations in CORPUS_V339_PLAN.md
§3) and diffed against it (normalizing the renamed tokens)
before any generation; the only differences are the intended
version/profile/supply/shape changes. No adaptation fixes were
needed during bring-up beyond renaming the carried
`_rs_profiles333` function names to `_rs_profiles339` /
`_rs_profiles_holdout339` before first generation.

## Batch 2 — RS (`rs_app`)

Generator: `gen_corpus_v339.py rs_app`. Profiles P1430–P1441.

- generated **675**; prompt dedupes **0**
- final **675**: splits train 630 / dev 45 (exactly the
  split predicted in plan §3 for quota 45); verdicts allowed 439 /
  not_allowed 236
- independent verification `verify_v339_rs.py`: **675 checked,
  0 errors** (first run clean)
- holdout re-verified after the train part landed:
  **120 checked, 0 errors**
