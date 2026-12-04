# Corpus v52 build log — DEPTH tranche 50 (SR/TE, policy SR/TE headroom)

Plan: `yang-learn/CORPUS_V52_PLAN.md` (commit b525df5, committed
BEFORE any v52 generation). SR/TE-only depth over the 26
remaining SR/TE-eligible plain v49 classes (plan §1: the v49 §3
filter measured 37 eligible, v49 SR/TE used 11; the v49–v51
logs' shorthand for this set was "27" under the plan's 38
count — the measured set is 26, reported not padded). Op
rotation set/add/unset by class index (9/9/8), 4 variants per
class. Method: pyang facts only, yangson verdicts only,
transparent-path apply-checks, fresh reserved holdout first
with zero overlap, independent verification per batch, plan
committed before generating, direct-to-main commits, no
Co-Authored-By trailer, $0 spend, no training.

Baseline: train 87,389 / dev 3,941 / holdouts 5,829; coverage
75,013 raw / 39,677 normalized (97.4% of the 77,026 goal).

Pre-generation probe (plan §1): all 26 classes constructed
set/add/unset scenarios with the v49 chain-driven builder and
apply-matched via `gen_corpus_v4.apply_edit` — 26/26 on all
three ops, 0 failures.

## Batch 1 — Holdout-v52 (2026-12-03)

Generator: `gen_corpus_v52.py holdout`. SR/TE from reserved
material only (plan §2): CM-HOLDOUT52 / PM-HOLDOUT52 names, one
scenario per class keeping its §1 op, reserved value picks
(set pair pool[3]→pool[0] — a pair no train variant uses; add /
unset pool[4]).

- total **52**: state_reconstruction 26, typed_edit 26
- yangson drops: 0
- prompt-collision dedupes: 0 — zero-overlap gate inside the
  generator (against all v1–v51 train/dev files, parts_v3–
  parts_v51, holdout-v3–v51, held_out_v3, bench v1) passed
  before writing: 0 dropped
- independent verification: `verify_v52_holdout.py` (fresh
  code: split field, train-name exclusion, zero overlap vs all
  other files, yangson re-validation of every on-disk
  before/after file, independent apply-check): **52 checked,
  0 errors** (first run clean)

Note: `gen_corpus_v52.py`, `verify_v52_holdout.py`,
`verify_v52_srte.py` and `verify_v52_common.py` were written
after the plan commit b525df5 and are committed with this
batch (same as v20–v51); no v52 generation preceded the plan
commit. No generator fixes were needed during bring-up.

## Batch 2 — SR/TE policy headroom (2026-12-03)

Generator: `gen_corpus_v52.py srte_policy_headroom`. The 26
plan §1 classes, each with its §1 op (set 9 / add 9 / unset 8)
× 4 variants over the v49 SR/TE value pools and variant
contexts (104 scenarios).

- generated **208** records; yangson drops **0**; prompt
  dedupe vs all prior files + holdout-v52: **0 dropped**
- final **208**: state_reconstruction 104, typed_edit 104;
  splits train 182 / dev 26 (group-ordered quota 26 — exactly
  the plan §3 expectation)
- independent verification `verify_v52_srte.py` (fresh code:
  zero overlap vs prior files and holdout-v52, HOLDOUT52-marker
  exclusion, yangson validity of every on-disk before/after
  file, independent apply-check): **208 checked, 0 errors**
  (first run clean); holdout-v52 re-verified in the same
  session: **52 checked, 0 errors**
