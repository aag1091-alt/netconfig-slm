# Corpus v335 build log — DEPTH tranche 332 (RS, ospfv3-under-FastEthernet profiles, second pass)

Plan: `yang-learn/CORPUS_V335_PLAN.md` (commit 0742774cd,
committed BEFORE any v335 generation). RS-only tranche over the v156
ospfv3-under-FastEthernet ground — the SECOND RS pass over
that supply (the v328–v331 multi-pass precedent): hand-authored
deployment profiles P1400–P1405 train, P1406/P1407 holdout, each
rule a declarative predicate over one of the v156 range classes
disjoint from the v157 leaves, 15 questions per rule,
verdicts computed by the in-generator predicate and re-evaluated
independently by fresh checker code. Method: pyang facts only,
fresh reserved holdout first with zero overlap, independent
verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training. Supply disclosure
(plan §1): the v156 GO supply carries 103 classes (99 range / 4
enumeration); 99 of the range classes are eligible under the
established selection rule (single range, width ≥6) — 24 covered
in v157, and this tranche takes the FIRST 24 of the 75 that
remain, in `classes()` table order, leaving 51 eligible classes
for later passes; all 4 enumeration classes keep their
v156 IV/SR/TE depth (derive_v335.py in hidden_files/v335probe/:
exactly 103 classes, 99 range / 4 enumeration, 67 SR/TE-eligible,
0 PRE_EXCLUDED, ALL_CLASSES_OK True; the 24 selected relative
paths are identical to the v321 second-pass selection after
list-type normalization). Shape: standard — 6 train
profiles × 4 rules × 15 = 360 RS records, holdout 2 profiles ×
4 rules × 15 = 120 records.

Baseline: train 216,264 / dev 13,875 / holdouts 45,977; coverage
75,194 raw / 39,780 normalized (97.6% of the 77,026 goal).

## Batch 1 — holdout-v335 (generated FIRST)

Generator: `gen_corpus_v335.py holdout`. Reservations: profiles
P1406/P1407 only.

- generated **120**: RS 120 (P1406 60 / P1407 60)
- prompt-overlap drops **0**
- final **120**: split held_out_v335
- independent verification `verify_v335_holdout.py`: **120
  checked, 0 errors** (first run clean)

Note: `gen_corpus_v335.py`, `verify_v335_common.py`,
`verify_v335_holdout.py` and `verify_v335_rs.py` were written
after the plan commit 0742774cd and are committed with this
batch (same as v20–v334 practice); no v335 generation preceded
the plan commit. The generator was adapted from
gen_corpus_v328.py (disclosed adaptations in CORPUS_V335_PLAN.md
§3) and diffed against it (normalizing the renamed tokens)
before any generation; the only differences are the intended
version/profile/supply changes (the finalize blocker tail
is the single normalized-diff hunk). No adaptation fixes were
needed during bring-up.

## Batch 2 — RS (`rs_feospf`)

Generator: `gen_corpus_v335.py rs_feospf`. Profiles P1400–P1405.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25 (exactly the
  split predicted in plan §3 for quota 24); verdicts allowed 232 /
  not_allowed 128 (identical counts to v328's RS batch, as
  expected — same predicates and question values, new list type)
- independent verification `verify_v335_rs.py`: **360 checked,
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

- additions: train +335 / dev +25; holdout-v335 120
- corpus total after v335: **train 216,599** / dev 13,900 /
  holdouts 46,097
- coverage (strict, v3_coverage.py accounting): before v335
  75,194 raw / 39,780 normalized → after v335 additions
  **75,194 raw / 39,780 normalized** (flat — every RS
  rule-target leaf was already evidenced by v156; 97.6% of
  the 77,026 goal). This tranche's gain is RS depth over
  24 further classes, reported as such.
- manifest: `corpus/manifest_v335_addendum.json`
- git freeze check: no v1–v334 corpus file modified by this
  build (all v335 work in new files)
- MILESTONE: with v335 the ospfv3-under-FastEthernet
  tree has RS depth over 48 of its 99 range classes
  cumulatively (24 in v157, 24 here), and 51 eligible range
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
  +20,964 train records.
