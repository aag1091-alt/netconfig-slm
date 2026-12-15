# Corpus v298 build log — DEPTH tranche 295 (RS, TenGigabitEthernet interface-native profiles, second pass)

Plan: `yang-learn/CORPUS_V298_PLAN.md` (commit 2f7c326d5,
committed BEFORE any v298 generation). RS-only tranche over the v104
TenGigabitEthernet interface-native ground — the SECOND RS pass over
that supply (the v282–v297 multi-pass precedent): hand-authored
deployment profiles P1152–P1157 train, P1158/P1159 holdout, each
rule a declarative predicate over one of the v104 range classes
disjoint from the v105 leaves, 15 questions per rule,
verdicts computed by the in-generator predicate and re-evaluated
independently by fresh checker code. Method: pyang facts only,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training. Supply disclosure
(plan §1): the v104 GO supply carries 113 classes (86 range / 27
enumeration); 69 of the 86 range classes are eligible under the
established selection rule (single range, width ≥6) — 24 covered
in v105, 45 remaining; this tranche takes the FIRST 24 of those 45
in `classes()` table order, leaving 21 eligible classes for a
third pass; the 17 excluded range classes (1 width<6, 16
multi-range/typedef) and all 27 enumeration classes keep their
v104 IV/SR/TE depth (derive_v298.py in hidden_files/v298probe/:
exactly 113 classes, 86 range / 27 enumeration, 77 SR/TE-eligible,
1 PRE_EXCLUDED, ALL_CLASSES_OK True; the v97/v102 skips were
machine-checked there too — v99 carries 24 RS leaf constants for
all 24 v97 range classes, v103 carries 9 for all 9 v102 range
classes). Shape: standard — 6 train profiles × 4 rules × 15 = 360
RS records, holdout 2 profiles × 4 rules × 15 = 120 records.

Baseline: train 206,649 / dev 13,140 / holdouts 41,912; coverage
75,194 raw / 39,780 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v298 (generated FIRST)

Generator: `gen_corpus_v298.py holdout`. Reservations: profiles
P1158/P1159 only.

- generated **120**: RS 120 (P1158 60 / P1159 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v298
- independent verification `verify_v298_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v298.py`, `verify_v298_common.py`,
`verify_v298_holdout.py` and `verify_v298_rs.py` were written
after the plan commit 2f7c326d5 and are committed with this
batch (same as v20–v297 practice); no v298 generation preceded
the plan commit. The generator was adapted from
gen_corpus_v297.py (disclosed adaptations in CORPUS_V298_PLAN.md
§3) and diffed against it (normalizing the renamed tokens)
before any generation; the only differences are the intended
version/profile/supply/shape changes. Two adaptation fixes were
applied during that bring-up, before any generation: two
asserted frozen-text replacements targeted strings the generic
version rename had already converted (asserts removed), and the
supply-paragraph match initially carried the wrong precedent
range (v282–v297 for v282–v296 — pattern corrected) — no
code or data affected.

## Batch 2 — RS (`rs_tengig`)

Generator: `gen_corpus_v298.py rs_tengig`. Profiles P1152–P1157.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25 (exactly the
  split predicted in plan §3 for quota 24); verdicts allowed 238 /
  not_allowed 122
- independent verification `verify_v298_rs.py`: **360 checked,
  0 errors** (first run clean)
- holdout re-verified after the train part landed:
  **120 checked, 0 errors**
