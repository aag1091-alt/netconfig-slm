# Arm results — format-only vs rule-and-format (v98 continuations)

Executed under `EXPERIMENT_PLAN.md` / board #290 after both
continuation arms completed. **Verdict up front: the
rule-and-format arm wins the dev contrast decisively and holds
composition retention perfectly, but BOTH arms fail the
pre-registered bench214 legacy regression guard, so the
adoption criteria are NOT met and the reserved holdouts were
NOT read** (skill holdouts 52 + 52 and the sealed 120-case v98
workflow holdout remain sealed).

Protocol: both arms sampled on every set at $0 free Tinker
tier, greedy, seed 1234, tml_v0 renderer, max_tokens 768 —
identical to the recorded baselines (no payment/billing error
in any run log; the sampler aborts on payment errors).
Checkpoints sampled at their `sampler_weights/final` paths
(the API rejects `weights/` paths for sampling):

| Arm | Session | Sampler checkpoint |
|---|---|---|
| Format-only | `9ea5fbc8-3255-56a2-bab6-b1c4117114b4` | `tinker://9ea5fbc8-…:train:0/sampler_weights/final` |
| Rule-and-format | `6f39d77d-1590-5bef-850d-d40fd4d771db` | `tinker://6f39d77d-…:train:0/sampler_weights/final` |

Pinned dev-set sha256s re-verified before sampling
(conflict `2e1e4f08…`, requirements `c0fedcd1…`, composition
`edd3bda8…` — all match EXPERIMENT_PLAN.md). Scorers
unmodified: `baselines/score_confdev.py`,
`baselines/score_reqdev.py`,
`composition_dev/baselines/score_compdev_semantic.py`,
`yang-learn/score_bench.py`. Generations, per-case grades and
run logs are in `arm_results/`.

## 1. Conflict-order dev (52; gold 24 conflict / 28 none)

| Checkpoint | Envelope | Verdict acc | Verdict acc (env-ok) | Full exact |
|---|---|---|---|---|
| v71 published (reference) | 52/52 (100%) | 59.6% | 59.6% | 19.2% |
| v98 candidate (arms' base) | 51/52 (98.1%) | **84.6%** | 86.3% | **57.7%** |
| Format-only arm | 52/52 (100%) | 61.5% | 61.5% | 40.4% |
| Rule-and-format arm | 52/52 (100%) | **96.2%** | 96.2% | **92.3%** |

Failure classes:

| Checkpoint | clean | detail_wrong | verdict_wrong | unparseable |
|---|---|---|---|---|
| v98 candidate | 30 | 14 | 7 | 1 |
| Format-only | 21 | 11 | 20 | 0 |
| Rule-and-format | 48 | 2 | 2 | 0 |

Confusion: no checkpoint and no arm ever misses a true
conflict (0 false negatives everywhere). All verdict errors
are false positives on gold no-conflict cases: candidate 7,
format arm **20**, rule arm **2**. The format-only arm
*regressed* conflict calibration well below its own base
(verdict 84.6% → 61.5%); the rule arm nearly eliminates the
false-positive mass and most of the detail errors with it.

## 2. Requirements-reconciliation dev (52; gold delta 32 / no-op 8 / clarify 12)

| Checkpoint | Outcome-class acc | Full correctness |
|---|---|---|
| v71 published (reference) | 73.1% | 15.4% |
| v98 candidate (arms' base) | 82.7% | **38.5%** |
| Format-only arm | 82.7% | 53.8% |
| Rule-and-format arm | 96.2% | **86.5%** |

Per gold class (class → full):

| Gold class | Candidate | Format-only | Rule-and-format |
|---|---|---|---|
| delta (32) | 23/32 → **0/32** | 23/32 → **8/32** | 30/32 → **25/32** |
| no-op (8) | 8/8 → 8/8 | 8/8 → 8/8 | 8/8 → 8/8 |
| clarify (12) | 12/12 → 12/12 | 12/12 → 12/12 | 12/12 → 12/12 |

Failure categories — format arm: apply_error 10, unsatisfied
5, wrong_class 9 (all delta→no-op). Rule arm: unsatisfied 5,
wrong_class 2 (delta→no-op); 17 of its 25 full-correct delta
cases are edit-exact. The delta class — 0/32 for both prior
checkpoints — is recovered to 25/32 by the rule arm and only
partially by the format arm (8/32; the dialect block's
address-completeness teaching shows up, but three quarters of
delta cases still fail).

## 3. Composition dev retention (56; floor ≥ 54/56)

| Checkpoint | Semantic pass | Intended | Preserved | unparseable / unsupported_op / invalid_edit |
|---|---|---|---|---|
| v98 candidate | **56/56 (100%)** | 56 | 56 | 0 / 0 / 0 |
| Format-only arm | 55/56 (98.2%) | 55 | 55 | 0 / 0 / 1 (CDEV-041) |
| Rule-and-format arm | **56/56 (100%)** | 56 | 56 | 0 / 0 / 0 |

Both arms **pass** the retention floor. The rule arm retains
the candidate's composition skill exactly.

## 4. bench214 legacy regression guard (214; candidate 203, drop > 2 fails)

| Checkpoint | Overall | IV (70) | PM (34) | RS (28) | SR (40) | TE (42) |
|---|---|---|---|---|---|---|
| v98 candidate | **203 (94.9%)** | 62 | 32 | 28 | 40 | 41 |
| Format-only arm | 194 (90.7%) — **drop 9, FAIL** | 62 | 30 | 28 | 40 | 34 |
| Rule-and-format arm | 188 (87.9%) — **drop 15, FAIL** | 61 | 30 | 28 | 40 | 29 |

**Both arms fail the guard.** The loss is concentrated in
typed_edit (candidate 41/42 → format 34/42 → rule 29/42),
with path_meaning −2 in both arms and instance_validity −1
in the rule arm; revised_schema and state_reconstruction are
untouched. The small matched continuation (N=2,432, 76 steps)
bought the targeted skills at a measurable cost to the broad
YANG-schema skill the guard exists to protect — and the cost
is larger in the arm that learned more.

## Interpretation (plan's three-way reading)

The contrast was designed so a dev delta between the arms is
attributable to rule content, with the dialect block held
identical. The reading:

- **Rule semantics are the active ingredient.** Only the rule
  arm recovers the targeted skills: conflict verdict 96.2%
  and full-exact 92.3% (from 84.6% / 57.7%), requirements
  full correctness 86.5% with delta 25/32 (from 38.5% /
  0/32). It beats the format arm on both targeted metrics by
  wide margins (verdict +34.6 pts; req full +32.7 pts).
- **The dialect block alone is a partial, insufficient
  teacher.** The format arm — whose only new skill content
  is the shared dialect block plus envelope data — lifts
  requirements full correctness 38.5% → 53.8% and delta
  0/32 → 8/32, so address completeness is teachable without
  rule data, as the plan's first branch predicts. But it
  does not *recover* the skill (24 of 32 delta cases still
  fail), and on conflict dev the format arm is net-negative:
  verdict accuracy falls to 61.5% with false positives nearly
  tripling (7 → 20). Format exposure by itself damaged the
  candidate's conflict calibration.
- So the outcome sits between the plan's first and second
  branches, much closer to the second: the dialect block
  contributes a real but small delta-class gain; the
  recovery itself is carried by the rule content. Neither
  branch's "recovery" survives adoption, however, because of
  §4 — see the verdict.

## Adoption verdict (plan decision rule §2)

| Criterion | Format-only | Rule-and-format |
|---|---|---|
| Beats the other arm on targeted metrics | — | ✓ (both sets) |
| Beats candidate baselines (conflict verdict 84.6% / req full 38.5%) | ✗ conflict (61.5%); ✓ req (53.8%) | ✓ both (96.2% / 86.5%) |
| Composition retention ≥ 54/56 | ✓ 55/56 | ✓ 56/56 |
| bench214 guard (drop ≤ 2 vs 203) | ✗ 194 (−9) | ✗ 188 (−15) |

**No arm meets the adoption criteria.** The rule-and-format
arm satisfies every dev and retention criterion and is the
clear experimental winner, but the plan's guard is explicit —
an arm that drops bench214 by more than 2 items "fails the
experiment regardless of the dev result" — and it drops 15.
The format arm fails on conflict dev and the guard both.

**Holdouts: NOT read.** Per the plan, the confirmatory read
(reserved skill holdouts 52 + 52, then the sealed 120-case
v98 workflow holdout) happens only after the adoption
criteria are met on dev. They were not met, so no holdout
file was opened for this scoring. NetConfEval was likewise
not re-scored: it is a frozen report-only secondary read,
never a selection metric, and no adoption decision remains
that it could inform.

**What this leaves open** (for the board, not decided here):
the rule recipe demonstrably teaches the two target skills
and preserves composition, but at this scale/dose it taxes
typed-edit breadth. A future arm would need to answer the
guard failure — e.g. mixing typed-edit breadth back into the
matched pool, or a lower-dose continuation — under a new
proposal; the dev sets have now been used for arm selection
and any successor experiment should treat them accordingly.

## Artifacts

`arm_results/`: `run_sample_arms.py` (launcher),
`run_all_sampling.sh`, `gens_{confdev,reqdev,compdev,
bench214}_{arm_format,arm_rule}.jsonl` (748 generations),
`scores_*.json/.jsonl` per set and arm, `run_*.log`,
`sweep.log`. Baseline composition scores file
(`composition_dev/baselines/scores_compdev_semantic.json`)
was snapshotted and restored byte-identical after scoring;
the arms' composition grades are in
`arm_results/scores_compdev_arm_{format,rule}.json`.
