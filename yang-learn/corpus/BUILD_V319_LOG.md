# Corpus v319 build log — DEPTH tranche 316 (RS, TwoHundredGigE interface-native profiles, second pass)

Plan: `yang-learn/CORPUS_V319_PLAN.md` (commit a40073d0e,
committed BEFORE any v319 generation). RS-only tranche over the v134
TwoHundredGigE interface-native ground — the SECOND RS pass over
that supply (the v282–v318 multi-pass precedent): hand-authored
deployment profiles P1292–P1297 train, P1298/P1299 holdout, each
rule a declarative predicate over one of the v134 range classes
disjoint from the v135 leaves, 15 questions per rule,
verdicts computed by the in-generator predicate and re-evaluated
independently by fresh checker code. Method: pyang facts only,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training. Supply disclosure
(plan §1): the v134 GO supply carries 111 classes (84 range / 27
enumeration); 67 of the 84 range classes are eligible under the
established selection rule (single range, width ≥6) — 24 covered
in v135, 43 remaining; this tranche takes the FIRST 24 of those 43
in `classes()` table order, leaving 19 eligible classes for a
third pass; the 17 excluded range classes (1 width<6, 16
multi-range/typedef) and all 27 enumeration classes keep their
v134 IV/SR/TE depth (derive_v319.py in hidden_files/v319probe/:
exactly 111 classes, 84 range / 27 enumeration, 75 SR/TE-eligible,
1 PRE_EXCLUDED, ALL_CLASSES_OK True; the v138/v142 skips were
machine-checked in separate fresh processes (skip_check.py,
results appended to derive_out.txt) — v139 carries 24 RS leaves
set-equal to all 24 v138 range classes, v143 carries 10 set-equal
to all 10 v142 range classes, so both supplies were fully
RS-covered in their first passes). Shape: standard — 6 train
profiles × 4 rules × 15 = 360 RS records, holdout 2 profiles ×
4 rules × 15 = 120 records.

Baseline: train 212,069 / dev 13,555 / holdouts 44,207; coverage
75,194 raw / 39,780 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v319 (generated FIRST)

Generator: `gen_corpus_v319.py holdout`. Reservations: profiles
P1298/P1299 only.

- generated **120**: RS 120 (P1298 60 / P1299 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v319
- independent verification `verify_v319_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v319.py`, `verify_v319_common.py`,
`verify_v319_holdout.py` and `verify_v319_rs.py` were written
after the plan commit a40073d0e and are committed with this
batch (same as v20–v318 practice); no v319 generation preceded
the plan commit. The generator was adapted from
gen_corpus_v312.py (disclosed adaptations in CORPUS_V319_PLAN.md
§3) and diffed against it (normalizing the renamed tokens)
before any generation; the only differences are the intended
version/profile/supply/shape changes. No adaptation fixes were
needed during bring-up.

## Batch 2 — RS (`rs_200g`)

Generator: `gen_corpus_v319.py rs_200g`. Profiles P1292–P1297.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25 (exactly the
  split predicted in plan §3 for quota 24); verdicts allowed 238 /
  not_allowed 122
- independent verification `verify_v319_rs.py`: **360 checked,
  0 errors** (first run clean)
- holdout re-verified after the train part landed:
  **120 checked, 0 errors**
