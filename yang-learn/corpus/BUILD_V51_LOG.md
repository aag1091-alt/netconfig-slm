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

## Drops summary (whole build)

- prompt-collision dedupes: 0 (holdout 0 overlap, IV 0)
- yangson drops: 0 across all batches (holdout IV 0, IV 0) —
  every re-probed-GO class arbitrated as intended at
  generation time as well
- NO-GO at plan time: none new in this tranche — all 144
  headroom classes re-probed GO (plan §1); the v49 isg-class
  NO-GO and the police/* must/when subtrees stay excluded,
  never generated
- relabels: 0; padding: none
- PM / PV / SR / TE / RS: not generated in this tranche —
  IV depth only per plan (PV NO_RENDERER; SR/TE needs
  keyed-entry edits for these list-key classes; RS targets
  numeric predicates only, enumeration classes excluded —
  plan §1)

## Finalize (2026-12-03)

`gen_corpus_v51.py finalize` assembled the IV part (288) into
`train_v51_additions.jsonl` (**272**) and
`dev_v51_additions.jsonl` (**16**) and wrote
`manifest_v51_addendum.json`. By family: train = IV 272;
dev = IV 16.

Strict coverage (v3_coverage.py accounting, file set = v50
set + v51 train/dev additions): **75,013 raw / 39,677
normalized** (of 154,052 / 68,248 eligible; 75,013 raw =
97.4% of the 77,026-path 50% goal) — **+19 / +19** vs v50:
nineteen leaves are first directly evidenced by v51 instance
records (the plan expected ~flat; the measured gain is
reported as computed, not forced to the prediction).

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v51 (gated in-generator; independently verified by
verify_v51_iv.py / verify_v51_holdout.py). Git freeze check:
since the v50 coverage commit 9796e74, only v51 files were
created — no v1–v50 corpus file, generator, or the scoped
library was touched (the untracked
docs/CLARIFY_BENCHMARK_SCOPE.md and outputs/ entries predate
this build and are unrelated).

Corpus totals after v51: **train 87,117 + 272 = 87,389**;
dev (incl. base) 3,925 + 16 = 3,941; holdouts 5,541 + 288
(v51) = 5,829.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified; the v49 isg-class NO-GO is the same class
of blocker), VRF_DEF_MUST, NO_RENDERER for PV on the new
families. With v51 every probed-GO class on the v49 probe map
has IV depth and the policy tree's probed arbitrable ground
is fully covered. Next frontiers: SR/TE over the remaining
27 eligible plain v49 classes, cross-family compositions, or
new arbitrable ground. The 20,220 interface facts at the
reserved lists stay holdout-only by design, as do the 2,300
non-interface facts in the v5/v6 reserved hash slices.
Token counts not computed (tokenizer file absent on this VM,
same as v4–v50).
