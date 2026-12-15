# Corpus v296 build log — DEPTH tranche 293 (RS, ospfv3-under-GigabitEthernet profiles, fifth pass, final partial)

Plan: `yang-learn/CORPUS_V296_PLAN.md` (commit 65463a11b,
committed BEFORE any v296 generation). RS-only tranche over the v95
ospfv3-under-GigabitEthernet ground — the FIFTH and FINAL RS pass over
that supply (the v282–v295 multi-pass precedent): hand-authored
deployment profile P1145 train, P1146 holdout, each
rule a declarative predicate over one of the v95 range classes
disjoint from the v96+v293+v294+v295 leaves, 15 questions per rule,
verdicts computed by the in-generator predicate and re-evaluated
independently by fresh checker code. Method: pyang facts only,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training. Supply disclosure
(plan §1): the v95 GO supply carries 103 classes (99 range / 4
enumeration); 99 of the 99 range classes have RS depth after
this tranche (24 v96 + 24 v293 + 24 v294 + 24 v295 + 3 here) — this tranche takes ALL
3 of the classes that remained eligible under the
established selection rule (single range, width ≥6) after v96+v293+v294+v295,
in `classes()` table order; the 4 enumeration classes keep their v95 IV/SR/TE
depth (derive_v296.py in hidden_files/v296probe/: exactly 103
classes, 99 range / 4 enumeration, 67 SR/TE-eligible, 0
PRE_EXCLUDED, ALL_CLASSES_OK True). Shape disclosure (plan §1,
the v290 final-partial precedent): only 3 eligible leaves remain,
so this tranche is 1 train profile × 3 rules × 15 = 45 RS records
and 1 holdout profile × 3 rules × 15 = 45 records — no leaf reused
and no ineligible leaf admitted to pad it to the standard shape.

Baseline: train 206,469 / dev 13,125 / holdouts 41,747; coverage
75,194 raw / 39,780 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v296 (generated FIRST)

Generator: `gen_corpus_v296.py holdout`. Reservations: profile
P1146 only.

- generated **45**: RS 45 (P1146 45)
- prompt-overlap drops **0**
- final **45**: split held_out_v296
- independent verification `verify_v296_holdout.py`: **45
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v296.py`, `verify_v296_common.py`,
`verify_v296_holdout.py` and `verify_v296_rs.py` were written
after the plan commit 65463a11b and are committed with this
batch (same as v20–v295 practice); no v296 generation preceded
the plan commit. The generator was adapted from
gen_corpus_v295.py (disclosed adaptations in CORPUS_V296_PLAN.md
§3) and diffed against it (normalizing the renamed tokens)
before any generation; the only differences are the intended
version/profile/supply/shape changes. One comment-only fix was
applied during that diff review, before any generation: the
generic version-token replacement had also bumped four
previous-pass references (v295) inside the new supply paragraph
and paths comment; they were restored to v295 — no code or data
affected.

## Batch 2 — RS (`rs_gi`)

Generator: `gen_corpus_v296.py rs_gi`. Profile P1145.

- generated **45**; prompt dedupes **0**
- final **45**: splits train 40 / dev 5 (exactly the
  split predicted in plan §3 for quota 3); verdicts allowed 30 /
  not_allowed 15
- independent verification `verify_v296_rs.py`: **45 checked,
  0 errors** (first run clean)
- holdout re-verified after the train part landed:
  **45 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** (RS records carry no yangson arbitration;
  base ranges are pyang facts from the v95 classes() table)
- prompt dedupes: **0** (holdout 0, RS 0)
- relabels: 0; padding: none
- IV / SR/TE / PM / PV: not generated in this tranche — RS
  only; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +40 / dev +5; holdout-v296 45
- corpus total after v296: **train 206,509** / dev 13,130 /
  holdouts 41,792
- coverage (strict, v3_coverage.py accounting): before v296
  75,194 raw / 39,780 normalized → after v296 additions
  **75,194 raw / 39,780 normalized** (flat — every RS
  rule-target leaf was already evidenced by v95; 97.6% of
  the 77,026 goal). This tranche's gain is RS depth over
  3 further classes, reported as such.
- manifest: `corpus/manifest_v296_addendum.json`
- git freeze check: no v1–v295 corpus file modified by this
  build (all v296 work in new files)
- MILESTONE: with v296 the ospfv3-under-GigabitEthernet
  tree has RS depth over ALL 99 of its 99 v95 range classes
  cumulatively (24 in v96, 24 in v293, 24 in v294, 24 in v295, 3 here), and the eligible RS
  supply of that tree under the established selection rule is
  EXHAUSTED. What remains on this
  supply: the 4 enumeration classes (v95 IV/SR/TE depth
  only); other first-pass supplies likewise carry eligible
  RS remainders, then cross-family compositions;
  L2LISP-subinterface / MFR-subinterface remain blocked
  (companion parents are reserved holdout lists). Blockers
  unchanged (B1, VRF_DEF_MUST, PCS_PARENT_MUST, NO_RENDERER);
  reserved pools stay holdout-only; training held, $0 spend.
