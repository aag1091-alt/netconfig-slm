# Corpus v345 build log — LANE D staging (RS, router LISP v53 ground residue, FULL pass under the CURRENT selection rule)

Plan: staging `CORPUS_V345_PLAN.md` (written BEFORE any v345
generation). RS-only tranche over the v53 LISP ground — the
residue pass over ALL range classes remaining after the era RS
pass (v54), under the CURRENT selection rule (single non-union
range, width >= 6, not previously RS-covered, key-target and
choice-case classes eligible): hand-authored deployment profiles
P1517–P1548 train, P1549/P1550 holdout, each rule a declarative
predicate over one v53-ground range leaf, 15 questions per rule,
verdicts computed by the in-generator predicate and re-evaluated
independently by fresh checker code. Method: pyang facts only,
fresh reserved holdout first with zero overlap, independent
verification per batch, $0 spend, no training, no Hugging Face
publishing, no dashboard/coverage refresh. STAGING: all outputs
in `hidden_files/continuous-gen/staging/lane-d/v345/`; nothing
written to `yang-learn/corpus/`; no git commit/push — the
coordinator copies the staged files in, re-runs the overlap
checker against the full on-disk corpus, and commits in version
order. Generator and verifiers live in
`hidden_files/v345probe/` (gen_corpus_v345.py adapted from
gen_corpus_v54.py with output paths redirected to the staging
dir; verifiers adapted from the v341 verifiers, re-pointed at
the staged files).

Supply derivation (plan §1): the v53 classes() table holds
exactly 181 classes (157 range / 24 enumeration); the era pass
v54 covered 32 distinct range paths (parsed machine-checked
from the gen_corpus_v54.py P_* constants, all 32 in the table);
under the current rule ALL 125 remaining range classes are
eligible and 0 are excluded (every remaining range class is a
single range of width >= 6); each was re-verified present in
the cached pyang wide facts with identical type and
must/when-free, and present in the v53 train/dev/holdout
records (125/125). Derivation: derive_v345.py + derive_out.txt
+ selected_v345.json in hidden_files/v345probe/ (the derivation
replicates the classes() filter over the wide-facts cache — the
full classes() chain load was OOM-killed under parallel-lane
memory pressure and the chain flags are not needed under the
current rule; ALL_CLASSES_OK True). Rule design: predicate
rotates cap -> floor -> multiple -> exactly by class index
(cap 32 / floor 31 / multiple 31 / exactly 31 rules; multiple
multiplier selection needed NO cap fallbacks). Shape: 125
rules fill 29 profiles of 4 rules + 3 profiles of 3 rules =
32 train profiles, 125 x 15 = 1,875 RS records (under the
~2,000 bound, pass not split); holdout keeps the standard
2 profiles x 4 rules x 15 = 120 records, re-predicating the
first 8 train leaves with the next predicate type, different
thresholds and different question values. After this tranche
the eligible RS supply of the v53 LISP ground is EXHAUSTED
under the current rule (32 v54 + 125 here = 157 of 157 range
classes RS-covered; the 24 enumeration classes keep their v53
IV depth only).

Baseline: train 219,269 / dev 14,095 / holdouts 46,817;
coverage 75,194 raw / 39,780 normalized (97.6% of the 77,026
goal).

## Batch 1 — holdout-v345 (generated FIRST)

Generator: `gen_corpus_v345.py holdout`. Reservations: profiles
P1549/P1550 only.

- generated **120**: RS 120 (P1549 60 / P1550 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v345
- independent verification `verify_v345_holdout.py`: **120
  checked, 0 errors** (first run clean; re-verified after the
  RS part landed: 120 checked, 0 errors)

## Batch 2 — RS (`rs_lisp_residue`)

Generator: `gen_corpus_v345.py rs_lisp_residue`. Profiles
P1517–P1548.

- generated **1,875**; prompt dedupes **0**
- final **1,875**: splits train 1,750 / dev 125 (exactly the
  split predicted in plan §3 for quota 125); verdicts allowed
  1,126 / not_allowed 749
- independent verification `verify_v345_rs.py`: **1,875
  checked, 0 errors** (first run clean)
- holdout re-verified after the train part landed: **120
  checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** (RS records carry no yangson arbitration;
  base ranges are pyang facts from the v53 classes() table)
- prompt dedupes: **0** (holdout 0, RS 0)
- relabels: 0; padding: none
- IV / SR/TE / PM / PV: not generated in this tranche — RS
  only; PV NO_RENDERER

## Finalize (staging)

- additions: train +1,750 / dev +125; holdout-v345 120
- corpus total after v345 (once the coordinator integrates):
  **train 221,019** / dev 14,220 / holdouts 46,937
- coverage (strict, v3_coverage.py accounting): before v345
  75,194 raw / 39,780 normalized -> expected after v345
  additions **75,194 raw / 39,780 normalized** (flat — every RS
  rule-target leaf was already evidenced by v53; 97.6% of the
  77,026 goal). NOT recomputed in this staging tranche (no
  coverage refresh per staging protocol); the coordinator
  confirms at integration. This tranche's gain is RS depth
  over 125 further classes, reported as such.
- manifest: staging `manifest_v345_addendum.json`
- staged files: CORPUS_V345_PLAN.md, BUILD_V345_LOG.md,
  manifest_v345_addendum.json, train_v345_additions.jsonl,
  dev_v345_additions.jsonl, holdout_v345.jsonl (plus the
  intermediate part parts_v345/rs_lisp_residue.jsonl)
- MILESTONE: with v345 the v53 LISP ground has RS depth over
  all 157 of its range classes cumulatively (32 in v54, 125
  here), and the eligible RS supply of that ground under the
  current selection rule is EXHAUSTED. What remains on this
  supply: the 24 enumeration classes (v53 IV depth only).
  Blockers unchanged (B1, VRF_DEF_MUST, PCS_PARENT_MUST,
  NO_RENDERER); L2LISP-subinterface / MFR-subinterface never
  touched; reserved pools stay holdout-only; no training
  launched in this generation tranche, $0 spend.
