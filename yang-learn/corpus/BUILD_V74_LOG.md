# Corpus v74 build log — DEPTH tranche 72 (IV + SR/TE, radius + tacacs trees)

Plan: `yang-learn/CORPUS_V74_PLAN.md` (commit ce8d5e15, committed
BEFORE any v74 generation). IV + SR/TE for the radius and tacacs
trees: the fresh probe (plan §1) re-arbitrated the two subtrees
inventoried in the v72 plan — radius 22 candidates, 21 GO /
1 NO-GO (policy-name req-type: the policy-name list entry
requires the sibling leaf `name`); tacacs 11 candidates, 11 GO /
0 NO-GO. Of the 32 GO classes, 18 are SR/TE-eligible and 14 are
IV-only (13 choice-bearing + the tacacs id-type key-target, which
is also choice-bearing). Method: pyang facts only, yangson
verdicts only, fresh reserved holdout first with zero overlap,
independent verification per batch, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training.

Baseline: train 106,789 / dev 4,808 / holdouts 11,405; coverage
75,081 raw / 39,745 normalized (97.4% of the 77,026 goal).

## Batch 1 — Holdout-v74 (2026-12-04)

Generator: `gen_corpus_v74.py holdout`. IV + SR/TE from the plan
§2 reservations only (name HOLD74RT, pid 7400, ip 10.98.0.1;
disjoint holdout value pools per class). Every GO class's chain
passes through a list whose key dummy is the context name, so no
class is context-invariant in this tranche (plan §2).

- total **100**: instance_validity 64, state_reconstruction 18,
  typed_edit 18
- yangson drops: **0** (IV 0, SR/TE 0)
- prompt-overlap dedupes: **0** — zero-overlap gate inside the
  generator (against all v1–v73 train/dev files, parts_v3–v73,
  holdout-v3–v73, held_out_v3, bench v1) passed before writing
- independent verification: `verify_v74_holdout.py` (fresh code:
  split field, reservation — HOLD74RT / 10.98.0.1 / 7400 token on
  every record, no context-invariant waiver in this tranche,
  zero overlap vs all other files, yangson re-validation of
  every instance file, SR/TE apply-check): **100 checked,
  0 errors** (first run clean)

Note: `gen_corpus_v74.py`, `verify_v74_holdout.py`,
`verify_v74_iv.py`, `verify_v74_srte.py` and
`verify_v74_common.py` were written after the plan commit
ce8d5e15 and are committed with this batch (same as v20–v73
practice); no v74 generation preceded the plan commit.

## Batch 2 — IV radius+tacacs (2026-12-04)

Generator: `gen_corpus_v74.py iv_radtac`. The 32 §1 GO classes,
each with matched train-context cases (range: both boundary bads
+ valids split across two contexts; enumeration: bad + all
members).

- generated **240** records; yangson drops **0**; prompt dedupes
  **0** — every train context produces a distinct state in this
  tranche (all chains carry a context-named list key), and the
  disjoint holdout value pools + holdout context keep every
  train prompt distinct from holdout-v74
- final **240**: instance_validity 240 (invalid 108 / valid 132);
  splits train 212 / dev 28
- independent verification `verify_v74_iv.py` (fresh code: zero
  overlap vs prior files and holdout-v74, no holdout marker,
  yangson re-validation of every instance file): **240 checked,
  0 errors** (first run clean)

## Batch 3 — SR/TE radius+tacacs (2026-12-04)

Generator: `gen_corpus_v74.py srte_radtac`. Paired
state_reconstruction / typed_edit over the 18 §1 eligible
classes, op rotation set/add/unset by class index, 4 variants
each (72 scenarios).

- generated **144** records; yangson drops **0** (validate4 with
  the v4 transparent-path apply-check); prompt dedupes **2** —
  accounted for by direct scenario comparison: 1 scenario
  duplicates an earlier variant of the same class (the
  radius/filter/match enumeration has only 2 members, so the
  set pair match-all→match-any cycles identically at variants
  v0 and v2 under the repeated EXP74A variant context), costing
  its SR+TE pair — the v72 batch-3 pattern
- final **142**: state_reconstruction 71, typed_edit 71;
  splits train 116 / dev 26
- independent verification `verify_v74_srte.py` (fresh code:
  zero overlap vs prior files, holdout-v74 and the v74 IV part,
  no holdout marker, yangson re-validation of every before/after
  file, independent apply-check): **142 checked, 0 errors**
  (first run clean)
