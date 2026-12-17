# Corpus v351 build log — LANE B staging (RS, Virtual-Template interface-native v206 ground residue + ospfv3-under-Virtual-Template v208 ground residue, TWO supplies combined, FULL-SUPPLY pass under the CURRENT selection rule)

Plan: staging `CORPUS_V351_PLAN.md` (written BEFORE any v351
generation). RS-only tranche over TWO grounds combined under the
small-first-supply exception: supply 1 = the v206
Virtual-Template interface-native ground (9 remaining eligible
range classes after v207), supply 2 = the v208
ospfv3-under-Virtual-Template ground (75 remaining eligible
range classes after v209). Hand-authored deployment profiles
P1650–P1641 (supply 1 train), P1642–P1649 (supply 2 train),
P1650/P1651 holdout, each rule a declarative predicate over one
ground range leaf, 15 questions per rule, verdicts computed by
the in-generator predicate and re-evaluated independently by
fresh checker code. Method: pyang facts only, fresh reserved
holdout first with zero overlap, independent verification per
batch, $0 spend, no training, no Hugging Face publishing, no
dashboard/coverage refresh. STAGING: all outputs in
`hidden_files/continuous-gen/staging/lane-b/v351/`; nothing
written to `yang-learn/corpus/`; no git commit/push — the
coordinator copies the staged files in, re-runs the overlap
checker against the full on-disk corpus, and commits in version
order. Generator and verifiers live in
`hidden_files/v351probe/` (gen_corpus_v351.py adapted from the
v347 staging generator, with output paths redirected to the
staging dir; rule specs are the explicit literals in
specs_v351.json emitted by emit_v351.py from the machine-checked
derivations before any generation; verifiers adapted from the
v347 verifiers, re-pointed at the staged files). All
generation/verification ran under `~/yang-env/bin/python`
(pyang+yangson).

Supply derivations (plan §1; one supply per probe process):
supply 1 — derive_v351a.py + derive_a_out.txt +
selected_v351_native.json: the v206 classes() table holds
exactly 60 classes (39 range / 21 enumeration), taken from the
recorded canonical run in v207probe/derive_out.txt and
re-verified against the wide-facts cache and the v206 records
(the wide-facts-cache fallback, disclosed in the plan); v207
covered 24 distinct range paths (parsed machine-checked from
the gen_corpus_v207.py P_* constants, all 24 in the table);
under the current rule 9 of the remaining 15 are eligible and 6
are excluded (the cos-value3–cos-value8 leaves, whose type text
carries two range clauses, so they are not single ranges);
each eligible class re-verified present in the cached wide
facts with identical type and must/when-free, and present in
the v206 train/dev/holdout records (9/9); ALL_CLASSES_OK True.
Supply 2 — derive_v351b.py + derive_b_out.txt +
selected_v351_ospfv3.json: the v208 classes() table holds
exactly 103 classes (99 range / 4 enumeration), taken
document-exact from the recorded canonical run in
v208probe/derive_out.txt and re-verified the same way; v209
covered 24 distinct range paths (parsed machine-checked from
the gen_corpus_v209.py P_* constants, all 24 in the table);
under the current rule ALL 75 remaining range classes are
eligible and 0 are excluded; each re-verified in the wide-facts
cache and in the v208 records (75/75); ALL_CLASSES_OK True.
Rule design: predicate rotates cap -> floor -> multiple ->
exactly by class index within each supply (supply 1: cap 3 /
floor 2 / multiple 2 / exactly 2; supply 2: cap 19 / floor 19 /
multiple 19 / exactly 18; multiple multiplier selection needed
NO cap fallbacks in either supply). Shape: supply 1's 9 rules
fill 2 profiles of 4 rules + 1 profile of 1 rule = 3 train
profiles (135 records); supply 2's 75 rules fill 18 profiles
of 4 rules + 1 profile of 3 rules = 19 train profiles (1,125
records); combined 84 rules x 15 = 1,260 RS records (under the
~2,000 bound, pass not split). Holdout: 2 profiles x 4 rules x
15 = 120 records total across both supplies (P1650
re-predicates supply 1's first 4 train leaves, P1651 supply 2's
first 4, each with the next predicate type, different
thresholds and different question values). After this tranche
the eligible RS supply of BOTH grounds is EXHAUSTED under the
current rule (v206 native: 24 v207 + 9 here = 33 of 39 range
classes RS-covered, 6 cos-value classes rule-excluded, 21
enumeration classes keep v206 IV depth only; v208 ospfv3: 24
v209 + 75 here = 99 of 99 range classes RS-covered, 4
enumeration classes keep v208 IV/SR/TE depth only).

Baseline: train 226,454 / dev 14,620 / holdouts 47,777;
coverage 75,194 raw / 39,780 normalized (97.6% of the 77,026
goal).

## Batch 1 — holdout-v351 (generated FIRST)

Generator: `gen_corpus_v351.py holdout`. Reservations: profiles
P1650/P1651 only.

- generated **120**: RS 120 (P1650 60 / P1651 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v351
- independent verification `verify_v351_holdout.py`: **120
  checked, 0 errors** (first run clean; re-verified after both
  RS parts landed: 120 checked, 0 errors)

## Batch 2 — RS supply 1 (`rs_vt_native`)

Generator: `gen_corpus_v351.py rs_vt_native`. Profiles
P1650–P1641.

- generated **135**; prompt dedupes **0**
- final **135**: splits train 125 / dev 10 (split quota 9; the
  5-question scenario-group granularity realizes 10 dev);
  verdicts allowed 82 / not_allowed 53
- independent verification `verify_v351_rs.py`: **135 checked,
  0 errors** (first run clean)

## Batch 3 — RS supply 2 (`rs_vt_ospfv3`)

Generator: `gen_corpus_v351.py rs_vt_ospfv3`. Profiles
P1642–P1649.

- generated **1,125**; prompt dedupes **0**
- final **1,125**: splits train 1,050 / dev 75 (exactly the
  split predicted in plan §3 for quota 75); verdicts allowed
  676 / not_allowed 449
- independent verification `verify_v351_rs.py`: **1,125
  checked, 0 errors** (first run clean)
- holdout re-verified after the train parts landed: **120
  checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** (RS records carry no yangson arbitration;
  base ranges are pyang facts from the v206/v208 classes()
  tables)
- prompt dedupes: **0** (holdout 0, RS native 0, RS ospfv3 0)
- relabels: 0; padding: none
- IV / SR/TE / PM / PV: not generated in this tranche — RS
  only; PV NO_RENDERER

## Finalize (staging)

- additions: train +1,175 / dev +85; holdout-v351 120
- final fresh checker on the staged deliverables
  (`check_staged.py`: verdict re-evaluation + profile/split
  fields + zero overlap vs the full prior corpus, the staged
  holdout and each other; addition ids partition the two RS
  part ids exactly): staged_train_v351 **1,175 checked, 0
  errors**; staged_dev_v351 **85 checked, 0 errors**
- corpus total after v351 (once the coordinator integrates):
  **train 227,629** / dev 14,705 / holdouts 47,897
- coverage (strict, v3_coverage.py accounting): before v351
  75,194 raw / 39,780 normalized -> expected after v351
  additions **75,194 raw / 39,780 normalized** (flat — every RS
  rule-target leaf was already evidenced by v206/v208; 97.6%
  of the 77,026 goal). NOT recomputed in this staging tranche
  (no coverage refresh per staging protocol); the coordinator
  confirms at integration. This tranche's gain is RS depth
  over 84 further classes, reported as such.
- manifest: staging `manifest_v351_addendum.json`
- staged files: CORPUS_V351_PLAN.md, BUILD_V351_LOG.md,
  manifest_v351_addendum.json, train_v351_additions.jsonl,
  dev_v351_additions.jsonl, holdout_v351.jsonl (plus the
  intermediate parts in v351probe/parts_v351/)
- MILESTONE: with v351 the v206 Virtual-Template native ground
  and the v208 ospfv3-under-Virtual-Template ground both have
  RS depth over all their eligible range classes cumulatively,
  and the eligible RS supply of both grounds under the current
  selection rule is EXHAUSTED. What remains on these supplies:
  the enumeration classes (IV/SR/TE depth only) and the 6
  rule-excluded multi-range cos-value classes of the v206
  ground. Next in lane B's group (Virtual-Template, then
  Vlan): the remaining Virtual-Template protocol subtrees
  (isis / ip / ipv6 grounds) and then Vlan, per the coordinator.
  Blockers unchanged (B1, VRF_DEF_MUST, PCS_PARENT_MUST,
  NO_RENDERER); L2LISP-subinterface / MFR-subinterface never
  touched (the two MFR-named leaves RS-targeted here are leaves
  under Virtual-Template backup/uplink-extension, not the
  MFR-subinterface list); reserved pools stay holdout-only; no
  training launched in this generation tranche, $0 spend.
