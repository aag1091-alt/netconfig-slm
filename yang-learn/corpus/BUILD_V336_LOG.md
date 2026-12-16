# Corpus v336 build log — DEPTH tranche 333 (RS, ospfv3-under-FastEthernet profiles, third pass)

Plan: `yang-learn/CORPUS_V336_PLAN.md` (commit e7ac926a1,
committed BEFORE any v336 generation). RS-only tranche over the v156
ospfv3-under-FastEthernet ground — the THIRD RS pass over
that supply (the v328–v331 multi-pass precedent): hand-authored
deployment profiles P1408–P1413 train, P1414/P1415 holdout, each
rule a declarative predicate over one of the v156 range classes
disjoint from the v157 and v335 leaves, 15 questions per rule,
verdicts computed by the in-generator predicate and re-evaluated
independently by fresh checker code. Method: pyang facts only,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training. Supply disclosure
(plan §1): the v156 GO supply carries 103 classes (99 range / 4
enumeration); 99 of the range classes are eligible under the
established selection rule (single range, width ≥6) — 24 covered
in v157, 24 in v335, and this tranche takes the FIRST 24 of the 51
that remain, in `classes()` table order, leaving 27 eligible classes
for later passes; all 4 enumeration classes keep their
v156 IV/SR/TE depth (derive_v336.py in hidden_files/v336probe/:
exactly 103 classes, 99 range / 4 enumeration, 67 SR/TE-eligible,
0 PRE_EXCLUDED, ALL_CLASSES_OK True; the 24 selected relative
paths are identical to the v329 third-pass selection after
list-type normalization). Shape: standard — 6 train
profiles × 4 rules × 15 = 360 RS records, holdout 2 profiles ×
4 rules × 15 = 120 records.

Baseline: train 216,599 / dev 13,900 / holdouts 46,097; coverage
75,194 raw / 39,780 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v336 (generated FIRST)

Generator: `gen_corpus_v336.py holdout`. Reservations: profiles
P1414/P1415 only.

- generated **120**: RS 120 (P1414 60 / P1415 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v336
- independent verification `verify_v336_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v336.py`, `verify_v336_common.py`,
`verify_v336_holdout.py` and `verify_v336_rs.py` were written
after the plan commit e7ac926a1 and are committed with this
batch (same as v20–v335 practice); no v336 generation preceded
the plan commit. The generator was adapted from
gen_corpus_v329.py (disclosed adaptations in CORPUS_V336_PLAN.md
§3) and diffed against it (normalizing the renamed tokens)
before any generation; the only differences are the intended
version/profile/supply changes (the finalize blocker tail
is the single normalized-diff hunk). No adaptation fixes were
needed during bring-up.

## Batch 2 — RS (`rs_feospf`)

Generator: `gen_corpus_v336.py rs_feospf`. Profiles P1408–P1413.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25 (exactly the
  split predicted in plan §3 for quota 24); verdicts allowed 231 /
  not_allowed 129 (identical counts to v329's RS batch, as
  expected — same predicates and question values, new list type)
- independent verification `verify_v336_rs.py`: **360 checked,
  0 errors** (first run clean)
- holdout re-verified after the train part landed:
  **120 checked, 0 errors**

## Drops summary (whole build)

- yangson drops: **0** (RS records carry no yangson arbitration;
  base ranges are pyang facts from the v156 classes() table)
- prompt dedupes: **0** (holdout 0, RS 0)
- relabels: 0; padding: none
- IV / SR/TE / PM / PV: not generated in this tranche — RS
  only; PM breadth exhausted at v21; PV NO_RENDERER

## Finalize

- additions: train +335 / dev +25; holdout-v336 120
- corpus total after v336: **train 216,934** / dev 13,925 /
  holdouts 46,217
- coverage (strict, v3_coverage.py accounting): before v336
  75,194 raw / 39,780 normalized → after v336 additions
  **75,194 raw / 39,780 normalized** (flat — every RS
  rule-target leaf was already evidenced by v156; 97.6% of
  the 77,026 goal). This tranche's gain is RS depth over
  24 further classes, reported as such.
- manifest: `corpus/manifest_v336_addendum.json`
- git freeze check: no v1–v335 corpus file modified by this
  build (all v336 work in new files)
- MILESTONE: with v336 the ospfv3-under-FastEthernet
  tree has RS depth over 72 of its 99 range classes
  cumulatively (24 in v157, 24 in v335, 24 here), and 27 eligible range
  classes remain for later RS passes over this supply
  (next frontier, in first-pass order); the 4 enumeration
  classes keep their v156 IV/SR/TE depth; the
  isis-under-FastEthernet (v158/v159) and
  ipv6-under-FastEthernet (v162/v163) supplies were fully
  RS-covered in their first passes, so after this supply's
  remaining passes the FastEthernet protocol supplies
  follow in first-pass order (ip-under-FastEthernet, v160/v161,
  whose 11 range leaves not RS-covered in v161 keep their
  IV/SR/TE depth and whose RS eligibility is to be derived
  when that supply's turn comes); L2LISP-subinterface /
  MFR-subinterface remain blocked
  (companion parents are reserved holdout lists). Blockers
  unchanged (B1, VRF_DEF_MUST, PCS_PARENT_MUST, NO_RENDERER);
  reserved pools stay holdout-only; no training
  launched in this generation tranche, $0 spend. Corpus growth
  since the last trained snapshot (v270, 195,635 train):
  +21,299 train records.
