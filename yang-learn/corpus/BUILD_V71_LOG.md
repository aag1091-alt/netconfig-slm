# Corpus v71 build log — DEPTH tranche 69 (IV, object-group tree)

Plan: `yang-learn/CORPUS_V71_PLAN.md` (commit a28da4db, committed
BEFORE any v71 generation). IV only for the object-group tree:
the fresh probe (plan §1) found 43 candidates, 42 GO / 1 NO-GO
(the security tags leaf-list, citation-form mismatch); all 42 GO
classes are key-target enumerations, so the SR/TE-eligible set is
empty and there is no SR/TE or RS batch. Method: pyang facts
only, yangson verdicts only, fresh reserved holdout first with
zero overlap, independent verification per batch, direct-to-main
commits, no Co-Authored-By trailer, $0 spend, no training.

Baseline: train 104,977 / dev 4,697 / holdouts 10,903; coverage
75,075 raw / 39,739 normalized (97.4% of the 77,026 goal).

## Batch 1 — Holdout-v71 (2026-12-04)

Generator: `gen_corpus_v71.py holdout`. IV from the plan §2
reservations only (name HOLD71OG, pid 7100, ip 10.97.0.1;
enumeration bad "not-a-real-value", first member as valid).

- total **84**: instance_validity 84 (42 classes × bad + valid)
- yangson drops: **0**
- prompt-overlap dedupes: **0** — zero-overlap gate inside the
  generator (against all v1–v70 train/dev files, parts_v3–v70,
  holdout-v3–v70, held_out_v3, bench v1) passed before writing
- independent verification: `verify_v71_holdout.py` (fresh code:
  split field, reservation — HOLD71OG tokens on every
  non-context-invariant class, the knob class waived per plan §2,
  zero overlap vs all other files, yangson re-validation of
  every instance file): **84 checked, 0 errors** (first run
  clean)

Note: `gen_corpus_v71.py`, `verify_v71_holdout.py`,
`verify_v71_iv.py` and `verify_v71_common.py` were written after
the plan commit a28da4db and are committed with this batch (same
as v20–v70 practice); no v71 generation preceded the plan commit.

## Batch 2 — IV object-group (2026-12-04)

Generator: `gen_corpus_v71.py iv_og`. The 42 §1 GO classes, each
with matched train-context cases (enumeration: bad + all
members, split across two contexts per the v69 pattern — the
250-member country enumeration alone contributes 252 cases).

- generated **461** records; yangson drops **0**; prompt
  dedupes **2** — both are the plan §2 knob collisions: the knob
  class is context-invariant (its only list is keyed by the
  target leaf itself), so its second-context bad case duplicates
  the first, and its first-member valid case duplicates
  holdout-v71 (holdout was generated first and wins)
- final **459**: instance_validity 459 (invalid 83 / valid 376);
  splits train 429 / dev 30 (group-ordered quota 26; the country
  class is subgrouped per plan §1)
- independent verification `verify_v71_iv.py` (fresh code: zero
  overlap vs prior files and holdout-v71, no holdout marker,
  yangson re-validation of every instance file): **459 checked,
  0 errors** (first run clean)
