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

## Drops summary (whole build)

- prompt-collision dedupes: 0 (holdout 0 overlap, SR/TE 0)
- yangson drops: 0 across all batches (holdout SR/TE 0,
  SR/TE 0) — every probed class arbitrated as intended at
  generation time as well; apply-checks passed on every record
- NO-GO at plan time: none new in this tranche — all 26
  classes probed apply-clean pre-generation (plan §1); the
  v49 key/choice/precedence classes stay IV-only, the v49
  isg-class NO-GO and the police/* must/when subtrees stay
  excluded, never generated
- relabels: 0; padding: none
- PM / PV / IV / RS: not generated in this tranche — SR/TE
  depth only per plan (PV NO_RENDERER; IV already complete
  for these classes in v49; RS completed over the v49 range
  classes in v50)

## Finalize (2026-12-03)

`gen_corpus_v52.py finalize` assembled the SR/TE part (208)
into `train_v52_additions.jsonl` (**182**) and
`dev_v52_additions.jsonl` (**26**) and wrote
`manifest_v52_addendum.json`. By family: train = SR 91,
TE 91; dev = SR 13, TE 13.

Strict coverage (v3_coverage.py accounting, file set = v51
set + v52 train/dev additions): **75,013 raw / 39,677
normalized** (of 154,052 / 68,248 eligible; 75,013 raw =
97.4% of the 77,026-path 50% goal) — **flat** vs v51, as the
plan predicted: every SR/TE target leaf was already evidenced
by v49 IV records; the tranche's gain is depth, not breadth.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v52 (gated in-generator; independently verified by
verify_v52_srte.py / verify_v52_holdout.py). Git freeze check:
since the v51 coverage commit 3eb0d68, only v52 files were
created — no v1–v51 corpus file, generator, or the scoped
library was touched (the untracked
docs/CLARIFY_BENCHMARK_SCOPE.md and outputs/ entries predate
this build and are unrelated).

Corpus totals after v52: **train 87,389 + 182 = 87,571**;
dev (incl. base) 3,941 + 26 = 3,967; holdouts 5,829 + 52
(v52) = 5,881.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified; the v49 isg-class NO-GO is the same class
of blocker), VRF_DEF_MUST, NO_RENDERER for PV on the new
families. With v52 every plain v49 class has SR/TE depth and
the policy tree's probed arbitrable ground is fully covered
on every family (IV v49/v51, SR/TE v49/v52, RS v50). Next
frontiers: cross-family compositions, or new arbitrable
ground (new probes into unprobed subtrees). The 20,220
interface facts at the reserved lists stay holdout-only by
design, as do the 2,300 non-interface facts in the v5/v6
reserved hash slices. Token counts not computed (tokenizer
file absent on this VM, same as v4–v51).
