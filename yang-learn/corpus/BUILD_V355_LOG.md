# Corpus v355 build log — LANE B staging (RS, Vlan interface-native v216 ground residue + ospfv3-under-Vlan v218 ground residue, TWO supplies combined, FULL-SUPPLY pass under the CURRENT selection rule)

Plan: staging `CORPUS_V355_PLAN.md` (written BEFORE any v355
generation). RS-only tranche over TWO grounds combined:
supply 1 = the v216 Vlan interface-native ground (40 remaining
eligible range classes after v217), supply 2 = the v218
ospfv3-under-Vlan ground (75 remaining eligible range classes
after v219). Hand-authored deployment profiles P1723–P1732
(supply 1 train), P1712–P1730 (supply 2 train), P1731/P1732
holdout, each rule a declarative predicate over one ground
range leaf, 15 questions per rule, verdicts computed by the
in-generator predicate and re-evaluated independently by
fresh checker code. Method: pyang facts only, fresh reserved
holdout first with zero overlap, independent verification per
batch, $0 spend, no training, no Hugging Face publishing, no
dashboard/coverage refresh. STAGING: all outputs in
`hidden_files/continuous-gen/staging/lane-b/v355/`; nothing
written to `yang-learn/corpus/`; no git commit/push — the
coordinator copies the staged files in, re-runs the overlap
checker against the full on-disk corpus, and commits in
version order. Generator and verifiers live in
`hidden_files/v355probe/` (gen_corpus_v355.py adapted from the
v351 staging generator, with output paths redirected to the
staging dir; rule specs are the explicit literals in
specs_v355.json emitted by emit_v355.py from the
machine-checked derivations before any generation; verifiers
adapted from the v351 verifiers, re-pointed at the staged
files). All generation/verification ran under
`~/yang-env/bin/python` (pyang+yangson).

Supply derivations (plan §1; one supply per probe process):
supply 1 — derive_v355a.py + derive_a_out.txt +
selected_v355_native.json: the v216 classes() table holds
exactly 94 classes (71 range / 23 enumeration), taken from the
recorded v216 probe result (probe_v216_result.json GO set,
interface-native subtrees) and cross-checked against a fresh
gen_corpus_v216.classes() chain load (table216_out.txt in
v355probe/: 94 classes, 71 range / 23 enum, PRE_EXCLUDED [] —
set and order matched the probe-derived table exactly; the
wide-facts-cache fallback is disclosed in the plan); v217
covered 24 distinct range paths (parsed machine-checked from
the gen_corpus_v217.py P_* constants, all 24 in the table);
under the current rule 40 of the remaining 47 are eligible and
7 are excluded (the cos-value3–cos-value8 leaves, whose type
text carries two range clauses, so they are not single
ranges; and the lisp mobility dynamic-eid nbr-proxy-reply
requests leaf, uint8 range 0..5, width 5 < 6); each eligible
class re-verified present in the cached wide facts with
identical type and must/when-free, and present in the v216
train/dev/holdout records (40/40); ALL_CLASSES_OK True.
Supply 2 — derive_v355b.py + derive_b_out.txt +
selected_v355_ospfv3.json: the v218 classes() table holds
exactly 103 classes (99 range / 4 enumeration), taken
document-exact from the recorded canonical run in
v218probe/derive_out.txt and re-verified the same way; v219
covered 24 distinct range paths (parsed machine-checked from
the gen_corpus_v219.py P_* constants, all 24 in the table);
under the current rule ALL 75 remaining range classes are
eligible and 0 are excluded; each re-verified in the
wide-facts cache and in the v218 records (75/75);
ALL_CLASSES_OK True.
Rule design: predicate rotates cap -> floor -> multiple ->
exactly by class index within each supply (supply 1: cap 10 /
floor 10 / multiple 10 / exactly 10; supply 2: cap 19 /
floor 19 / multiple 19 / exactly 18; multiple multiplier
selection needed NO cap fallbacks in either supply). Shape:
supply 1's 40 rules fill 10 profiles of 4 rules = 10 train
profiles (600 records); supply 2's 75 rules fill 18 profiles
of 4 rules + 1 profile of 3 rules = 19 train profiles (1,125
records); combined 115 rules x 15 = 1,725 RS records (under
the ~2,000 bound, pass not split). Holdout: 2 profiles x 4
rules x 15 = 120 records total across both supplies (P1731
re-predicates supply 1's first 4 train leaves, P1732 supply
2's first 4, each with the next predicate type, different
thresholds and different question values). After this
tranche the eligible RS supply of BOTH grounds is EXHAUSTED
under the current rule (v216 native: 24 v217 + 40 here = 64
of 71 range classes RS-covered, 7 classes rule-excluded, 23
enumeration classes keep v216 IV depth only; v218 ospfv3: 24
v219 + 75 here = 99 of 99 range classes RS-covered, 4
enumeration classes keep v218 IV/SR/TE depth only).

Baseline: train 229,484 / dev 14,845 / holdouts 48,257;
coverage 75,194 raw / 39,780 normalized (97.6% of the 77,026
goal).

## Batch 1 — holdout-v355 (generated FIRST)

Generator: `gen_corpus_v355.py holdout`. Reservations:
profiles P1731/P1732 only.

- generated **120**: RS 120 (P1731 60 / P1732 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v355
- independent verification `verify_v355_holdout.py`: **120
  checked, 0 errors** (first run clean; re-verified after both
  RS parts landed: 120 checked, 0 errors)

## Batch 2 — RS supply 1 (`rs_vlan_native`)

Generator: `gen_corpus_v355.py rs_vlan_native`. Profiles
P1723–P1732.

- generated **600**; prompt dedupes **0**
- final **600**: splits train 560 / dev 40 (split quota 40);
  verdicts allowed 360 / not_allowed 240
- independent verification `verify_v355_rs.py`: **600
  checked, 0 errors** (first run clean)

## Batch 3 — RS supply 2 (`rs_vlan_ospfv3`)

Generator: `gen_corpus_v355.py rs_vlan_ospfv3`. Profiles
P1712–P1730.

- generated **1,125**; prompt dedupes **0**
- final **1,125**: splits train 1,050 / dev 75 (exactly the
  split quota 75); verdicts allowed 676 / not_allowed 449
- independent verification `verify_v355_rs.py`: **1,125
  checked, 0 errors** (first run clean)
- holdout re-verified after the train parts landed: **120
  checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** (RS records carry no yangson
  arbitration; base ranges are pyang facts from the
  v216/v218 classes() tables)
- prompt dedupes: **0** (holdout 0, RS native 0, RS ospfv3 0)
- relabels: 0; padding: none
- IV / SR/TE / PM / PV: not generated in this tranche — RS
  only; PV NO_RENDERER

## Finalize (staging)

- additions: train +1,610 / dev +115; holdout-v355 120
- final fresh checker on the staged deliverables
  (`check_staged.py`: verdict re-evaluation + profile/split
  fields + zero overlap vs the full prior corpus, the staged
  holdout and each other; addition ids partition the two RS
  part ids exactly): staged_train_v355 **1,610 checked, 0
  errors**; staged_dev_v355 **115 checked, 0 errors**
- corpus total after v355 (once the coordinator integrates):
  **train 231,094** / dev 14,960 / holdouts 48,377
- coverage (strict, v3_coverage.py accounting): before v355
  75,194 raw / 39,780 normalized -> expected after v355
  additions **75,194 raw / 39,780 normalized** (flat — every
  RS rule-target leaf was already evidenced by v216/v218;
  97.6% of the 77,026 goal). NOT recomputed in this staging
  tranche (no coverage refresh per staging protocol); the
  coordinator confirms at integration. This tranche's gain
  is RS depth over 115 further classes, reported as such.
- manifest: staging `manifest_v355_addendum.json`
- staged files: CORPUS_V355_PLAN.md, BUILD_V355_LOG.md,
  manifest_v355_addendum.json, train_v355_additions.jsonl,
  dev_v355_additions.jsonl, holdout_v355.jsonl (plus the
  intermediate parts in v355probe/parts_v355/)
- MILESTONE: with v355 the v216 Vlan native ground and the
  v218 ospfv3-under-Vlan ground both have RS depth over all
  their eligible range classes cumulatively, and the
  eligible RS supply of both grounds under the current
  selection rule is EXHAUSTED. What remains on these
  supplies: the enumeration classes (IV/SR/TE depth only)
  and the 7 rule-excluded classes of the v216 ground (6
  multi-range cos-value classes, 1 width<6 lisp requests
  class). Blockers unchanged (B1, VRF_DEF_MUST,
  PCS_PARENT_MUST, NO_RENDERER); L2LISP-subinterface /
  MFR-subinterface never touched (the two MFR-named leaves
  RS-targeted here are leaves under Vlan
  backup/uplink-extension, not the MFR-subinterface list);
  reserved pools stay holdout-only; no training launched in
  this generation tranche, $0 spend.
