# Corpus v183 build log — DEPTH tranche 180 (RS, ip-under-Dialer profiles)

Plan: `yang-learn/CORPUS_V183_PLAN.md` (commit a51da0c5c, committed
BEFORE any v183 generation).
Standing direction: Avinash, 2026-12-02 — dataset generation runs
freely; the ONLY thing held is model TRAINING ($0 spend, no paid
jobs, no Hugging Face publishing). Codex coordinates on the Muse
Board; generation never waits on the board.

Baseline (counted on disk 2026-12-09): train 161,980 / dev 9,020 /
holdouts 27,805; coverage strict 75,154 raw / 39,775 normalized
(97.5% of the 77,026 goal).

Generator `gen_corpus_v183.py` and verifiers `verify_v183_common.py`,
`verify_v183_holdout.py`, `verify_v183_rs.py` were written after the
plan commit and are committed with batch 1 (same as v20–v182
practice); no v183 generation preceded the plan commit. The generator
is adapted from gen_corpus_v181.py (the ospfv3-under-Dialer RS
tranche): paths/nouns replaced with the 17 ip-under-Dialer range
leaves, profile ids P647–P652 train / P653/P654 holdout, part
rs_dialerospf → rs_dialerip, finalize base-file set extended through
v182, validation-method list extended with v181, blocker text updated
with the v182 outcome; the adapted generator was diffed against
gen_corpus_v181.py (normalizing the renamed tokens) before any
generation — only the intended token, tranche, precedent-list,
profile/path and finalize base-set changes differ. The 17 rule
leaves were re-verified before generation against the v182
classes() derivation (17 classes, 17 range / 0 enumeration; all 17
paths present in the v182 train/dev/holdout records — the
ttl-security/hops leaf under its full choice-expanded source path —
ranges identical to the plan §1 values; derive_v183.py +
derive_out.txt in hidden_files/v183probe/). With only 17 range
leaves in scope, train rules touch 25 leaf-slots over the 17 leaves
with cross-profile reuse under different predicates (the v179
precedent, disclosed in the plan §1 supply note).

## Batch 1 — holdout-v183 (`holdout`)

Generator: `gen_corpus_v183.py holdout`. Profiles P653/P654 only.

- generated **120**; prompt overlap dropped **0**
- final **120**: all revised_schema, split `held_out_v183`
- independent verification `verify_v183_holdout.py`: **120 checked,
  0 errors** (first run clean)

## Batch 2 — RS (`rs_dialerip`)

Generator: `gen_corpus_v183.py rs_dialerip`. Profiles P647–P652.

- generated **360**; prompt dedupes **0**
- final **360**: splits train 335 / dev 25; verdicts allowed 233 /
  not_allowed 127
- independent verification `verify_v183_rs.py`: **360 checked,
  0 errors** (first run clean); holdout re-verified after the
  train part landed: **120 checked, 0 errors**
