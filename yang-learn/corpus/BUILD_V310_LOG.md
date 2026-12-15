# Corpus v310 build log — DEPTH tranche 307 (RS, ospfv3-under-FortyGigabitEthernet profiles, fifth pass, final partial)

Plan: `yang-learn/CORPUS_V310_PLAN.md` (commit 9c9dc6dd1,
committed BEFORE any v310 generation). RS-only tranche over the v116
ospfv3-under-FortyGigabitEthernet ground — the FIFTH and FINAL RS pass over
that supply (the v282–v309 multi-pass precedent): hand-authored
deployment profile P1238 train, P1239 holdout, each
rule a declarative predicate over one of the v116 range classes
disjoint from the v117+v307+v308+v309 leaves, 15 questions per rule,
verdicts computed by the in-generator predicate and re-evaluated
independently by fresh checker code. Method: pyang facts only,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training. Supply disclosure
(plan §1): the v116 GO supply carries 103 classes (99 range / 4
enumeration); 99 of the 99 range classes have RS depth after
this tranche (24 v117 + 24 v307 + 24 v308 + 24 v309 + 3 here) — this tranche takes ALL
3 of the classes that remained eligible under the
established selection rule (single range, width ≥6) after v117+v307+v308+v309,
in `classes()` table order; the 4 enumeration classes keep their v116 IV/SR/TE
depth (derive_v310.py in hidden_files/v310probe/: exactly 103
classes, 99 range / 4 enumeration, 67 SR/TE-eligible, 0
PRE_EXCLUDED, ALL_CLASSES_OK True). Shape disclosure (plan §1,
the v290/v296/v303 final-partial precedent): only 3 eligible leaves remain,
so this tranche is 1 train profile × 3 rules × 15 = 45 RS records
and 1 holdout profile × 3 rules × 15 = 45 records — no leaf reused
and no ineligible leaf admitted to pad it to the standard shape.

Baseline: train 210,079 / dev 13,400 / holdouts 43,277; coverage
75,194 raw / 39,780 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v310 (generated FIRST)

Generator: `gen_corpus_v310.py holdout`. Reservations: profile
P1239 only.

- generated **45**: RS 45 (P1239 45)
- prompt-overlap drops **0**
- final **45**: split held_out_v310
- independent verification `verify_v310_holdout.py`: **45
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v310.py`, `verify_v310_common.py`,
`verify_v310_holdout.py` and `verify_v310_rs.py` were written
after the plan commit 9c9dc6dd1 and are committed with this
batch (same as v20–v309 practice); no v310 generation preceded
the plan commit. The generator was adapted from
gen_corpus_v309.py (disclosed adaptations in CORPUS_V310_PLAN.md
§3) and diffed against it (normalizing the renamed tokens)
before any generation; the only differences are the intended
version/profile/supply/shape changes. No adaptation fixes were
needed during generation bring-up. One provenance-text
correction was made at finalize, before push: the adaptation's
global version replace had also renamed four prior-pass
references (v309 → v310) in the generator's docstring, paths
header and finalize blocker text; those four strings were
restored to v309 and finalize was re-run so the manifest
carries the corrected text — no records, labels or code paths
were affected (the changed strings appear only in comments,
the docstring and the manifest blocker text).

## Batch 2 — RS (`rs_fospf`)

Generator: `gen_corpus_v310.py rs_fospf`. Profile P1238.

- generated **45**; prompt dedupes **0**
- final **45**: splits train 40 / dev 5 (exactly the
  split predicted in plan §3 for quota 3); verdicts allowed 30 /
  not_allowed 15
- independent verification `verify_v310_rs.py`: **45 checked,
  0 errors** (first run clean)
- holdout re-verified after the train part landed:
  **45 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** (RS records carry no yangson arbitration;
  base ranges are pyang facts from the v116 classes() table)
- prompt dedupes: **0** (holdout 0, RS 0)
- relabels: 0; padding: none
- IV / SR/TE / PM / PV: not generated in this tranche — RS
  only; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +40 / dev +5; holdout-v310 45
- corpus total after v310: **train 210,119** / dev 13,405 /
  holdouts 43,322
- coverage (strict, v3_coverage.py accounting): before v310
  75,194 raw / 39,780 normalized → after v310 additions
  **75,194 raw / 39,780 normalized** (flat — every RS
  rule-target leaf was already evidenced by v116; 97.6% of
  the 77,026 goal). This tranche's gain is RS depth over
  3 further classes, reported as such.
- manifest: `corpus/manifest_v310_addendum.json`
- git freeze check: no v1–v309 corpus file modified by this
  build (all v310 work in new files)
- MILESTONE: with v310 the ospfv3-under-FortyGigabitEthernet
  tree has RS depth over ALL 99 of its 99 v116 range classes
  cumulatively (24 in v117, 24 in v307, 24 in v308, 24 in v309, 3 here), and the eligible RS
  supply of that tree under the established selection rule is
  EXHAUSTED. What remains on this
  supply: the 4 enumeration classes (v116 IV/SR/TE depth
  only); then
  the other FortyGigabitEthernet protocol supplies and the
  other interface list types' supplies in first-pass order,
  then cross-family compositions; L2LISP-subinterface / MFR-subinterface remain
  blocked (companion parents are reserved holdout lists).
  Blockers unchanged (B1, VRF_DEF_MUST, PCS_PARENT_MUST,
  NO_RENDERER); reserved pools stay holdout-only; training
  held, $0 spend.
