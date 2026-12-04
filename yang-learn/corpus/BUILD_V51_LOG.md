# Corpus v51 build log — DEPTH tranche 49 (IV, policy application headroom)

Plan: `yang-learn/CORPUS_V51_PLAN.md` (commit fd3f3ed, committed
BEFORE any v51 generation). IV-only depth over the 144 probed-GO
application headroom classes v49 disclosed (the 12 remaining
application families × match + match/not sides × 6 vendor-conf
shapes), re-probed fresh pre-generation (288 yangson instances,
all 144 GO, 0 NO-GO — plan §1). SR/TE and RS are not owed over
this ground (list-key leaves; enumeration classes are not RS
targets — plan §1, disclosed). Method: pyang facts only, yangson
verdicts only, fresh reserved holdout first with zero overlap,
independent verification per batch, plan committed before
generating, direct-to-main commits, no Co-Authored-By trailer,
$0 spend, no training.

Baseline: train 87,117 / dev 3,925 / holdouts 5,541; coverage
74,994 raw / 39,658 normalized (97.3% of the 77,026 goal).

## Batch 1 — Holdout-v51 (2026-12-03)

Generator: `gen_corpus_v51.py holdout`. IV from reserved
material only (plan §2): CM-HOLDOUT51 / PM-HOLDOUT51 names and
disjoint value pools (bad "not-a-real-value", valid = third
enumeration member) covering all 144 §1 classes.

- total **288**: instance_validity 288 (invalid 144 / valid 144)
- yangson drops: 0
- prompt-collision dedupes: 0 — zero-overlap gate inside the
  generator (against all v1–v50 train/dev files, parts_v3–
  parts_v50, holdout-v3–v50, held_out_v3, bench v1) passed
  before writing: 0 dropped
- independent verification: `verify_v51_holdout.py` (fresh
  code: split field, train-name exclusion, zero overlap vs all
  other files, yangson re-validation of every on-disk instance
  file): **288 checked, 0 errors** (first run clean)

Note: `gen_corpus_v51.py`, `verify_v51_holdout.py`,
`verify_v51_iv.py` and `verify_v51_common.py` were written
after the plan commit fd3f3ed and are committed with this
batch (same as v20–v50); no v51 generation preceded the plan
commit. No generator fixes were needed during bring-up. The
class table is derived programmatically from the v49 sip
templates (the 12 headroom families share the sip shapes
exactly); every derived path was re-checked in the wide pyang
supply (present, type identical, must/when-free) before
generation.

## Batch 2 — IV policy application headroom (2026-12-03)

Generator: `gen_corpus_v51.py iv_policy_headroom`. The 144
plan §1 classes, each 1 bad + 1 valid over the train
name/value domains (the v49 application sizing).

- generated **288** records; yangson drops **0**; prompt
  dedupe vs all prior files + holdout-v51: **0 dropped**
- final **288**: instance_validity 288 (invalid 144 / valid
  144); splits train 272 / dev 16 (group-ordered quota 16 —
  exactly the plan §3 expectation)
- independent verification `verify_v51_iv.py` (fresh code:
  zero overlap vs prior files and holdout-v51, HOLDOUT51-marker
  exclusion, yangson re-validation of every on-disk instance
  file against the intended verdict + expected node): **288
  checked, 0 errors** (first run clean); holdout-v51
  re-verified in the same session: **288 checked, 0 errors**
