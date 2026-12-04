# Corpus v50 build log — DEPTH tranche 48 (RS, policy new-ground profiles)

Plan: `yang-learn/CORPUS_V50_PLAN.md` (commit 6650b89, committed
BEFORE any v50 generation). RS profiles over the policy new
ground v49 added IV/SR/TE depth for, deferred from v49 per its
plan (the v47→v48 pattern). Profiles P135–P140 train, P141/P142
holdout. Method: pyang facts only, profile predicates computed
in-generator and re-evaluated independently per batch, fresh
reserved holdout first with zero overlap, direct-to-main
commits, no Co-Authored-By trailer, $0 spend, no training.

Baseline: train 86,782 / dev 3,900 / holdouts 5,421; coverage
74,994 raw / 39,658 normalized (97.3% of the 77,026 goal).

Pre-generation re-verification (plan §1): all 25 v49 §1 range
paths re-checked in the wide pyang supply — every path present,
type/range identical to the v49 §1 yangson-probed values,
must/when-free on every leaf.

## Batch 1 — Holdout-v50 (2026-12-03)

Generator: `gen_corpus_v50.py holdout`. RS from reserved
profiles only (plan §2): P141/P142, thresholds and question
values disjoint from the train profiles by construction.

- total **120**: revised_schema 120 (P141 60, P142 60)
- prompt-collision dedupes: 0 — zero-overlap gate inside the
  generator (against all v1–v49 train/dev files, parts_v3–
  parts_v49, holdout-v3–v49, held_out_v3, bench v1) passed
  before writing: 0 dropped
- independent verification: `verify_v50_holdout.py` (fresh
  code: split field, P141/P142-only reservation, zero overlap
  vs all other files, verdict re-evaluation by parsing the
  rule text and tested value(s) back out of each prompt):
  **120 checked, 0 errors** (first run clean)

Note: `gen_corpus_v50.py`, `verify_v50_holdout.py`,
`verify_v50_rs.py` and `verify_v50_common.py` were written
after the plan commit 6650b89 and are committed with this
batch (same as v20–v49); no v50 generation preceded the plan
commit. No generator fixes were needed during bring-up.

## Batch 2 — RS policy new ground (2026-12-03)

Generator: `gen_corpus_v50.py rs_policy_new`. Six authored
profiles (P135–P140, plan §2), 4 rules each over the 25 v49 §1
range classes (all 25 used across the 8 profiles), 15
questions per rule. The plan's distinct-leaf-per-profile guard
removed the v23 P32-style in-profile collision by construction
(each profile targets at least four distinct leaves; pair
rules count both leaves).

- generated **360** records; prompt dedupe vs all prior files
  + holdout-v50: **0 dropped**
- final **360**: revised_schema 360; verdicts allowed 230 /
  not_allowed 130; splits train 335 / dev 25 (group-ordered
  quota 24)
- independent verification `verify_v50_rs.py` (fresh code:
  zero overlap vs prior files and holdout-v50, holdout-profile
  exclusion, verdict re-evaluation by parsing the rule text
  and tested value(s) back out of each prompt): **360
  checked, 0 errors** (first run clean); holdout-v50
  re-verified in the same session: **120 checked, 0 errors**

## Drops summary (whole build)

- prompt-collision dedupes: 0 (holdout 0 overlap, RS 0)
- yangson drops: n/a — RS records carry no yangson arbitration
  (profile predicates over pyang facts, v23–v49 precedent);
  every verdict independently re-evaluated, 0 errors
- ambiguous-schema exclusions: none new; the v49 §1
  enumeration / pattern / length / union classes were excluded
  from RS targeting at plan time (plan §1), never generated
- relabels: 0; padding: none
- PM / PV / IV / SR / TE: not generated in this tranche —
  RS depth only per plan (PV NO_RENDERER)

## Finalize (2026-12-03)

`gen_corpus_v50.py finalize` assembled the RS part (360) into
`train_v50_additions.jsonl` (**335**) and
`dev_v50_additions.jsonl` (**25**) and wrote
`manifest_v50_addendum.json`. By family: train = RS 335;
dev = RS 25.

Strict coverage (v3_coverage.py accounting, file set = v49
set + v50 train/dev additions): **74,994 raw / 39,658
normalized** (of 154,052 / 68,248 eligible; 74,994 raw =
97.3% of the 77,026-path 50% goal) — **flat** vs v49, as the
plan predicted: every RS rule-target leaf was already
evidenced by v49; the tranche's gain is depth, not breadth.

Final cross-checks: additions contain 0 internal duplicate
prompts and 0 prompts shared with any earlier file or with
holdout-v50 (gated in-generator; independently verified by
verify_v50_rs.py / verify_v50_holdout.py). Git freeze check:
since the v49 coverage commit 8e8426a, only v50 files were
created — no v1–v49 corpus file, generator, or the scoped
library was touched (the untracked
docs/CLARIFY_BENCHMARK_SCOPE.md and outputs/ entries predate
this build and are unrelated).

Corpus totals after v50: **train 86,782 + 335 = 87,117**;
dev (incl. base) 3,900 + 25 = 3,925; holdouts 5,421 + 120
(v50) = 5,541.

Blockers carried (unchanged): B1 (BGP/RIP PM-only — scoped
library unmodified; the v49 isg-class NO-GO is the same class
of blocker), VRF_DEF_MUST, NO_RENDERER for PV on the new
families. With v50 the policy new ground has full
IV/SR/TE/RS depth on the v49 probe map. Next frontiers: the
144 probed-GO application headroom classes from v49 §1,
SR/TE over the remaining 27 eligible plain v49 classes,
cross-family compositions, or new arbitrable ground. The
20,220 interface facts at the reserved lists stay
holdout-only by design, as do the 2,300 non-interface facts
in the v5/v6 reserved hash slices. Token counts not
computed (tokenizer file absent on this VM, same as v4–v49).

