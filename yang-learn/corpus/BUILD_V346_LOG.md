# Corpus v346 build log — LANE A staging (RS, Cellular v174 ground + ATM v176 ground residue, TWO small supplies combined, FULL-SUPPLY for both)

Plan: staging `CORPUS_V346_PLAN.md` (written BEFORE any v346
generation). RS-only tranche over two grounds: hand-authored
deployment profiles P1551–P1553 train, P1554/P1555 holdout, each
rule a declarative predicate over one remaining range leaf,
15 questions per rule, verdicts computed by the in-generator
predicate and re-evaluated independently by fresh checker code.
Method: pyang facts only, fresh reserved holdout first with
zero overlap, independent verification per batch, $0 spend, no
training, no Hugging Face publishing, no dashboard/coverage
refresh. STAGING: all outputs in
`hidden_files/continuous-gen/staging/lane-a/v346/`; nothing
written to `yang-learn/corpus/`; no git commit/push — the
coordinator copies the staged files in, re-runs the overlap
checker against the full on-disk corpus, and commits in version
order. Generator and verifiers live in `hidden_files/v346probe/`
(gen_corpus_v346.py adapted from the v345 staging template;
verifiers adapted from the v345 verifiers, re-pointed at the
staged files).

Supply derivation (plan §1, one supply per probe process):
Cellular — v174 classes table 29 (27 range / 2 enumeration,
probe_v174_result.json GO list, every class re-verified against
the pyang wide-facts cache: transp present, type identical,
must/when-free, 0 mismatches); era RS pass v175 covered 23
distinct range paths (parsed machine-checked from
gen_corpus_v175.py P_* constants, CE prefix resolved, all 23 in
the table); under the CURRENT rule (single non-union range,
width >= 6, not previously RS-covered) ALL 4 remaining range
classes are eligible and 0 excluded. ATM — v176 classes table
33 (29 range / 4 enumeration, probe_v176_result.json GO list,
same cache re-verification, 0 mismatches); era RS pass v177
covered 23 distinct range paths (gen_corpus_v177.py P_*
constants, AT prefix resolved, all 23 in the table); ALL 6
remaining range classes eligible, 0 excluded. The frontier
inventory estimates (~2 Cellular / ~4 ATM) are superseded by
these machine-checked derivations. Derivation tooling note:
the full gen_corpus_v174.classes() chain load was OOM-killed
on this VM (exit 137, the v345-disclosed failure); the lean
probe-result + cache derivation above was used instead, as in
v345. Rule design: predicate rotates cap -> floor -> multiple
-> exactly by combined class index (Cellular first, then ATM;
cap 3 / floor 3 / multiple 2 / exactly 2 rules; multiple
multiplier selection needed NO cap fallbacks). Shape: 10 rules
fill 1 Cellular profile of 4 rules + 2 ATM profiles of 3 rules
= 3 train profiles, 10 x 15 = 150 RS records; holdout keeps
the standard 2 profiles x 4 rules x 15 = 120 records,
re-predicating all 4 Cellular train leaves (P1554) and the
first 4 ATM train leaves (P1555) with the next predicate type,
different thresholds and different question values. After
this tranche the eligible RS supplies of BOTH grounds are
EXHAUSTED under the current rule (Cellular 23 v175 + 4 here =
27 of 27 range classes; ATM 23 v177 + 6 here = 29 of 29; the
2 Cellular + 4 ATM enumeration classes keep their v174/v176
IV depth only).

Baseline: train 223,259 / dev 14,380 / holdouts 47,297;
coverage 75,194 raw / 39,780 normalized (97.6% of the 77,026
goal).

## Batch 1 — holdout-v346 (generated FIRST)

Generator: `gen_corpus_v346.py holdout`. Reservations: profiles
P1554/P1555 only.

- generated **120**: RS 120 (P1554 60 / P1555 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v346
- independent verification `verify_v346_holdout.py`: **120
  checked, 0 errors** (first run clean; re-verified after both
  RS parts landed: 120 checked, 0 errors)

## Batch 2 — RS Cellular (`rs_cell_residue`)

Generator: `gen_corpus_v346.py rs_cell_residue`. Profile P1551.

- generated **60**; prompt dedupes **0**
- final **60**: splits train 55 / dev 5 (quota 4, groups of 5);
  verdicts allowed 36 / not_allowed 24
- independent verification `verify_v346_rs.py`: **60
  checked, 0 errors** (first run clean)

## Batch 3 — RS ATM (`rs_atm_residue`)

Generator: `gen_corpus_v346.py rs_atm_residue`. Profiles
P1552/P1553.

- generated **90**; prompt dedupes **0**
- final **90**: splits train 80 / dev 10 (quota 6, groups of
  5); verdicts allowed 56 / not_allowed 34
- independent verification `verify_v346_rs.py`: **90
  checked, 0 errors** (first run clean)
- holdout re-verified after the train parts landed: **120
  checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** (RS records carry no yangson arbitration;
  base ranges are pyang facts from the v174/v176 classes tables)
- prompt dedupes: **0** (holdout 0, RS cell 0, RS atm 0)
- relabels: 0; padding: none
- IV / SR/TE / PM / PV: not generated in this tranche — RS
  only; PV NO_RENDERER

## Finalize (staging)

- additions: train +135 / dev +15; holdout-v346 120
- corpus total after v346 (once the coordinator integrates):
  **train 223,394** / dev 14,395 / holdouts 47,417
- coverage (strict, v3_coverage.py accounting): before v346
  75,194 raw / 39,780 normalized -> expected after v346
  additions **75,194 raw / 39,780 normalized** (flat — every RS
  rule-target leaf was already evidenced by v174/v176; 97.6%
  of the 77,026 goal). NOT recomputed in this staging tranche
  (no coverage refresh per staging protocol); the coordinator
  confirms at integration. This tranche's gain is RS depth
  over 10 further classes, reported as such.
- manifest: staging `manifest_v346_addendum.json`
- staged files: CORPUS_V346_PLAN.md, BUILD_V346_LOG.md,
  manifest_v346_addendum.json, train_v346_additions.jsonl,
  dev_v346_additions.jsonl, holdout_v346.jsonl (plus the
  intermediate parts parts_v346/rs_cell_residue.jsonl and
  parts_v346/rs_atm_residue.jsonl)
- MILESTONE: with v346 both the Cellular (v174) and ATM (v176)
  grounds have RS depth over all of their range classes
  cumulatively (Cellular 27 of 27, ATM 29 of 29), and the
  eligible RS supplies of both grounds under the current
  selection rule are EXHAUSTED. What remains on these supplies:
  the enumeration classes (v174/v176 IV depth only). Blockers
  unchanged (B1, VRF_DEF_MUST, PCS_PARENT_MUST, NO_RENDERER);
  L2LISP-subinterface / MFR-subinterface never touched;
  reserved pools stay holdout-only; no training launched in
  this generation tranche, $0 spend.
