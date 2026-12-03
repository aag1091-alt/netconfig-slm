# Corpus v34 build log — DEPTH tranche 32 (IV + SR/TE, AAA headroom)

Plan: `yang-learn/CORPUS_V34_PLAN.md` (committed before generation,
beb2952). Second-pass depth: the five probed-GO AAA common-criteria
headroom classes left out of the v32 IV rotation (special-case,
lifetime minutes / month / seconds / year), re-probed fresh
2026-12-03 (11 instances, all arbitrated at the expected node).
Method: pyang facts only, yangson verdicts only, fresh reserved
holdout first with zero overlap, independent verification per
batch, direct-to-main commits, no Co-Authored-By trailer, $0
spend, no training.

Baseline: train 81,001 / dev 3,502 / holdouts 3,546; coverage
74,955 raw / 39,619 normalized (97.3% of the 77,026 goal).

## Batch 1 — Holdout-v34 (2026-12-03)

Generator: `gen_corpus_v34.py holdout`. IV + SR/TE from reserved
material only (plan §2): POL-HOLDOUT names + disjoint value pools
+ the holdout-only max-sessions 4242 companion on IV states.

- total **24**: instance_validity 10, state_reconstruction 7,
  typed_edit 7
- yangson drops: 0 (IV 0, SR/TE 0 — every intended label
  confirmed, every SR/TE pair apply-checked in-generator)
- zero-overlap gate inside the generator (against all v1–v33
  train/dev files, parts_v3–parts_v33, holdout-v3–v33, bench
  v1) passed before writing: 0 dropped
- independent verification: `verify_v34_holdout.py` (fresh code:
  split field, train-name exclusion, zero overlap vs all other
  files, yangson re-validation, independent apply-check):
  **24 checked, 0 errors** (first run clean)

Note: `gen_corpus_v34.py`, `verify_v34_holdout.py`,
`verify_v34_iv.py`, `verify_v34_srte.py` and
`verify_v34_common.py` were written after the plan commit
beb2952 and are committed with this batch (same as v20–v33);
no v34 generation preceded the plan commit.

## Batch 2 — IV AAA headroom (2026-12-03)

Generator: `gen_corpus_v34.py iv_aaa`. The five §1 classes, four
rounds each (POL-CORE and POL-EDGE contexts, with and without a
companion leaf — max-sessions 2000 / session-id common — so
repeated bad values stay distinct, the v32 round-B mechanism).

- generated **80** records: invalid 40 / valid 40 (16 per class)
- yangson drops: **0** — every intended verdict confirmed,
  every invalid rejected at the expected node
- prompt dedupe vs all prior files + holdout-v34: 0 dropped
- splits: train 64 / dev 16 (group-ordered quota 8 — whole
  groups to dev until the quota is met; two 8-record groups
  landed in dev, the v32 pattern)
- independent verification `verify_v34_iv.py` (fresh code: zero
  overlap vs prior files and holdout-v34, holdout-marker
  exclusion, yangson re-validation of every on-disk instance
  file): **80 checked, 0 errors** (first run clean)
