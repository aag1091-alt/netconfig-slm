# Corpus v337 build log — DEPTH tranche 334 (RS, ospfv3-under-FastEthernet profiles, fourth pass, FULL-SUPPLY / FINAL pass)

Plan: `yang-learn/CORPUS_V337_PLAN.md` (commit 533de6a3b,
committed BEFORE any v337 generation). RS-only tranche over the v156
ospfv3-under-FastEthernet ground — the FOURTH and FINAL RS pass over
that supply, taken as a FULL-SUPPLY pass (the v328–v331 multi-pass precedent): hand-authored
deployment profiles P1416–P1422 train, P1423/P1424 holdout, each
rule a declarative predicate over one of the v156 range classes
disjoint from the v157+v335+v336 leaves, 15 questions per rule,
verdicts computed by the in-generator predicate and re-evaluated
independently by fresh checker code. Method: pyang facts only,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training. Supply disclosure
(plan §1): the v156 GO supply carries 103 classes (99 range / 4
enumeration); 99 of the range classes are eligible under the
established selection rule (single range, width ≥6) — 24 covered
in v157, 24 in v335, 24 in v336, and this tranche takes ALL 27 of the 27 that
remain, in `classes()` table order, leaving 0 eligible classes
for later passes; all 4 enumeration classes keep their
v156 IV/SR/TE depth (derive_v337.py in hidden_files/v337probe/:
exactly 103 classes, 99 range / 4 enumeration, 67 SR/TE-eligible,
0 PRE_EXCLUDED, ALL_CLASSES_OK True; the 27 selected relative
paths are identical to the combined v330 fourth-pass (24) +
v331 final-pass (3) selection after
list-type normalization). Shape: full-supply — 6 train
profiles × 4 rules × 15 + 1 train profile × 3 rules × 15 = 405 RS records, holdout 2 profiles ×
4 rules × 15 = 120 records.

Baseline: train 216,934 / dev 13,925 / holdouts 46,217; coverage
75,194 raw / 39,780 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v337 (generated FIRST)

Generator: `gen_corpus_v337.py holdout`. Reservations: profiles
P1423/P1424 only.

- generated **120**: RS 120 (P1423 60 / P1424 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v337
- independent verification `verify_v337_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v337.py`, `verify_v337_common.py`,
`verify_v337_holdout.py` and `verify_v337_rs.py` were written
after the plan commit 533de6a3b and are committed with this
batch (same as v20–v336 practice); no v337 generation preceded
the plan commit. The generator was adapted from
gen_corpus_v336.py (disclosed adaptations in CORPUS_V337_PLAN.md
§3, with the paths/profiles carried from the v330 fourth-pass +
v331 final-pass designs) and diffed against it (normalizing the renamed tokens)
before any generation; the only differences are the intended
version/profile/supply/shape changes. No adaptation fixes were
needed during bring-up (two adapt-script token fixes were made
before any generation: the bare-336 group/coverage-file tokens
and the restoration of legitimate v336 prior-pass references
over-rotated by the global version replace; the generated
records were unaffected).

## Batch 2 — RS (`rs_feospf`)

Generator: `gen_corpus_v337.py rs_feospf`. Profiles P1416–P1422.

- generated **405**; prompt dedupes **0**
- final **405**: splits train 375 / dev 30 (exactly the
  split predicted in plan §3 for quota 27); verdicts allowed 261 /
  not_allowed 144
- independent verification `verify_v337_rs.py`: **405 checked,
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

- additions: train +375 / dev +30; holdout-v337 120
- corpus total after v337: **train 217,309** / dev 13,955 /
  holdouts 46,337
- coverage (strict, v3_coverage.py accounting): before v337
  75,194 raw / 39,780 normalized → after v337 additions
  **75,194 raw / 39,780 normalized** (flat — every RS
  rule-target leaf was already evidenced by v156; 97.6% of
  the 77,026 goal). This tranche's gain is RS depth over
  27 further classes, reported as such. The public coverage
  data / dashboard refresh was NOT done in this tranche
  (batched every 5 tranches by the coordinator, per the
  tranche instruction); the figures above are the last-refresh
  figures, confirmed flat by the manifest accounting.
- manifest: `corpus/manifest_v337_addendum.json`
- git freeze check: no v1–v336 corpus file modified by this
  build (all v337 work in new files)
- MILESTONE: with v337 the ospfv3-under-FastEthernet
  tree has RS depth over 99 of its 99 range classes
  cumulatively (24 in v157, 24 in v335, 24 in v336, 27 here), and 0 eligible range
  classes remain for later RS passes over this supply
  (the eligible RS supply of this tree is EXHAUSTED); the 4 enumeration
  classes keep their v156 IV/SR/TE depth; the
  isis-under-FastEthernet (v158/v159) and
  ipv6-under-FastEthernet (v162/v163) supplies were fully
  RS-covered in their first passes, so the FastEthernet protocol supplies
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
  +21,674 train records.
