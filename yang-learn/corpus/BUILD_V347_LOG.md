# Corpus v347 build log — LANE B staging (RS, ospfv3-under-Tunnel v198 ground residue, FULL-SUPPLY pass under the CURRENT selection rule)

Plan: staging `CORPUS_V347_PLAN.md` (written BEFORE any v347
generation). RS-only tranche over the v198 ospfv3-under-Tunnel
ground — the FULL-SUPPLY residue pass over ALL range classes
remaining after the first RS pass (v199), under the CURRENT
selection rule (single non-union range, width >= 6, not
previously RS-covered, key-target and choice-case classes
eligible): hand-authored deployment profiles P1576–P1574 train,
P1575/P1576 holdout, each rule a declarative predicate over one
v198-ground range leaf, 15 questions per rule, verdicts computed
by the in-generator predicate and re-evaluated independently by
fresh checker code. Method: pyang facts only, fresh reserved
holdout first with zero overlap, independent verification per
batch, $0 spend, no training, no Hugging Face publishing, no
dashboard/coverage refresh. STAGING: all outputs in
`hidden_files/continuous-gen/staging/lane-b/v347/`; nothing
written to `yang-learn/corpus/`; no git commit/push — the
coordinator copies the staged files in, re-runs the overlap
checker against the full on-disk corpus, and commits in version
order. Generator and verifiers live in
`hidden_files/v347probe/` (gen_corpus_v347.py adapted from
gen_corpus_v199.py / the v343 staging generator, with output
paths redirected to the staging dir; rule specs are the explicit
literals in specs_v347.json emitted by emit_v347.py from the
machine-checked derivation before any generation; verifiers
adapted from the v343 verifiers, re-pointed at the staged
files).

Supply derivation (plan §1): the v198 classes() table holds
exactly 103 classes (99 range / 4 enumeration); the first pass
v199 covered 24 distinct range paths (parsed machine-checked
from the gen_corpus_v199.py P_* constants, all 24 in the table);
under the current rule ALL 75 remaining range classes are
eligible and 0 are excluded (every remaining range class is a
single range of width >= 6); each was re-verified present in
the cached pyang wide facts with identical type and
must/when-free, and present in the v198 train/dev/holdout
records (75/75). Derivation: derive_v347.py + derive_out.txt +
selected_v347.json in hidden_files/v347probe/ (the derivation
takes the canonical v198 classes() table from the recorded
canonical run in v198probe/derive_out.txt and re-verifies every
remaining class against the wide-facts cache and the v198
records — the v345 lean-derivation precedent; ALL_CLASSES_OK
True). Rule design: predicate rotates cap -> floor -> multiple
-> exactly by class index (cap 19 / floor 19 / multiple 19 /
exactly 18 rules; multiple multiplier selection needed NO cap
fallbacks). Shape: 75 rules fill 18 profiles of 4 rules + 1
profile of 3 rules = 19 train profiles, 75 x 15 = 1,125 RS
records (under the ~2,000 bound, pass not split); holdout
keeps the standard 2 profiles x 4 rules x 15 = 120 records,
re-predicating the first 8 train leaves with the next predicate
type, different thresholds and different question values. The
supply was NOT exhausted before this tranche, so the lane's
next supply (Virtual-Template native) was NOT taken. After
this tranche the eligible RS supply of the v198
ospfv3-under-Tunnel ground is EXHAUSTED under the current rule
(24 v199 + 75 here = 99 of 99 range classes RS-covered; the 4
enumeration classes keep their v198 IV/SR/TE depth only).

Baseline: train 223,259 / dev 14,380 / holdouts 47,297;
coverage 75,194 raw / 39,780 normalized (97.6% of the 77,026
goal).

## Batch 1 — holdout-v347 (generated FIRST)

Generator: `gen_corpus_v347.py holdout`. Reservations: profiles
P1575/P1576 only.

- generated **120**: RS 120 (P1575 60 / P1576 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v347
- independent verification `verify_v347_holdout.py`: **120
  checked, 0 errors** (first run clean; re-verified after the
  RS part landed: 120 checked, 0 errors)

## Batch 2 — RS (`rs_tunnelospf_residue`)

Generator: `gen_corpus_v347.py rs_tunnelospf_residue`. Profiles
P1576–P1574.

- generated **1,125**; prompt dedupes **0**
- final **1,125**: splits train 1,050 / dev 75 (exactly the
  split predicted in plan §3 for quota 75); verdicts allowed
  676 / not_allowed 449
- independent verification `verify_v347_rs.py`: **1,125
  checked, 0 errors** (first run clean)
- holdout re-verified after the train part landed: **120
  checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** (RS records carry no yangson arbitration;
  base ranges are pyang facts from the v198 classes() table)
- prompt dedupes: **0** (holdout 0, RS 0)
- relabels: 0; padding: none
- IV / SR/TE / PM / PV: not generated in this tranche — RS
  only; PV NO_RENDERER

## Finalize (staging)

- additions: train +1,050 / dev +75; holdout-v347 120
- final fresh checker on the staged deliverables
  (`check_staged.py`: verdict re-evaluation + profile/split
  fields + zero overlap vs the full prior corpus, the staged
  holdout and each other; addition ids partition the RS part
  ids exactly): staged_train_v347 **1,050 checked, 0 errors**;
  staged_dev_v347 **75 checked, 0 errors**
- corpus total after v347 (once the coordinator integrates):
  **train 224,309** / dev 14,455 / holdouts 47,417
- coverage (strict, v3_coverage.py accounting): before v347
  75,194 raw / 39,780 normalized -> expected after v347
  additions **75,194 raw / 39,780 normalized** (flat — every RS
  rule-target leaf was already evidenced by v198; 97.6% of the
  77,026 goal). NOT recomputed in this staging tranche (no
  coverage refresh per staging protocol); the coordinator
  confirms at integration. This tranche's gain is RS depth
  over 75 further classes, reported as such.
- manifest: staging `manifest_v347_addendum.json`
- staged files: CORPUS_V347_PLAN.md, BUILD_V347_LOG.md,
  manifest_v347_addendum.json, train_v347_additions.jsonl,
  dev_v347_additions.jsonl, holdout_v347.jsonl (plus the
  intermediate part parts_v347/rs_tunnelospf_residue.jsonl)
- MILESTONE: with v347 the v198 ospfv3-under-Tunnel ground has
  RS depth over all 99 of its range classes cumulatively (24
  in v199, 75 here), and the eligible RS supply of that ground
  under the current selection rule is EXHAUSTED. What remains
  on this supply: the 4 enumeration classes (v198 IV/SR/TE
  depth only). Next in lane B's group (Tunnel,
  Virtual-Template, Vlan): Virtual-Template native.
  Blockers unchanged (B1, VRF_DEF_MUST, PCS_PARENT_MUST,
  NO_RENDERER); L2LISP-subinterface / MFR-subinterface never
  touched; reserved pools stay holdout-only; no training
  launched in this generation tranche, $0 spend.
