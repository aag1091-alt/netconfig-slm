# Rebalanced rule+replay arm — results (board #298)

Executed under the #298 design after the two matched arms
failed the bench214 guard (`ARM_RESULTS.md`). **Verdict up
front: the replay restored the typed_edit family exactly
(41/42, the candidate's own score) but destroyed breadth
everywhere else — composition retention 9/56 and bench214
80/214 — so the adoption criteria are NOT met and the
reserved holdouts were NOT read** (skill holdouts 52 + 52 and
the sealed 120-case v98 workflow holdout remain sealed).

Authorization: launched Dec 7, 2026 under Avinash's standing
rule (substantial data + a bench that holds up -> publish on
Muse's judgment without waiting to ask); this arm was the
prepared next experiment in that flow. Free Tinker tier only.

## Run record

| | |
|---|---|
| Session | `597afc24-c0b6-56ee-ada9-ffe58b04d348` |
| Seed | v98 candidate final, weights only, fresh optimizer (`load_checkpoint_path`) |
| Final checkpoint | `tinker://597afc24-…:train:0/weights/final` (+ `sampler_weights/final`) |
| Steps | 76/76, 1 epoch, batch 32, LoRA r32/alpha32, LR 5.4e-4 linear, max_length 4096 |
| NLL | step 1: 0.0947 -> final step: 0.0046 (1,381,256 elapsed tokens) |
| Cost | $0 — free model ID only, no paid fallback in code, no payment/billing error in any log. Caveat, identical to both prior arms: the cookbook's pricing-doc fetch failed transiently (IncompleteRead), so the run logged token counts only, no in-run cost rows; the $0 rests on the free model ID pin (its TokenCostRates are 0.0) |

Supervision: `tinker-arm-replay.service` + supervisor
(flock, exit-on-final) + goal-owned recovery cron
`tinker-arm-replay-recovery` (created at launch, removed on
completion). The supervisor exited permanently on the final
checkpoint, as designed.

## Data (build_rebalanced.py, commit 8f5a9628)

N = 2,432 (76 steps), seed 20261207. The rule arm's slot
layout is preserved exactly: the 360 rule records and the
120-record dialect block are the identical records in the
identical slots (480 fixed slots, verified by content hash
against `dialect_block.jsonl` and the batch1 train files).
The 1,952 filler slots are TRAIN-only plain-legacy typed_edit
replay (REPLAY_MANIFEST strata):

- Eligible unique pool: **656 records** (552 positive
  plain-legacy + 104 negative string-error), including all
  233 REPLAY_MANIFEST rows. Screens: 10,006 typed_edit train
  records read; 1 exclusion-ledger collision and 4
  semantics-scan hits excluded; 9,345 records rejected as
  keys-form (not plain legacy); 0 eval-overlap screen-outs.
- **Supply constraint:** only 656 unique plain-legacy records
  exist in the frozen train pool, so the filler repeats the
  pool under token matching: copy-count histogram
  {×1: 194, ×2: 13, ×3: 320, ×4: 1, ×6: 128} after 388
  count-preserving swaps. Supervised tokens: **236,556 —
  exactly the rule arm's total (delta 0)**, within the plan
  tolerance of 20,480.
- Overlap (standard kit, assembled arm): prompt-side
  sha256-exact and normalized-exact **0** vs the pinned dev
  sets, the reserved holdouts, and NetConfEval (asserted);
  NetConfEval all-text Jaccard max 0.04. Assistant-side exact
  matches are the shared conflict-label JSON strings from the
  rule records, disclosed in REBALANCED_MANIFEST.json as in
  the prior arms.

Storage preflight (#292, before launch): pool 20 checkpoints,
59,098,707,742 bytes (55.04 GiB), rate $0.0/GB-month; keep set
intact (v98 seed pair + 4 resume periodic pairs, v71 pair,
smoke pair, stray resume pair, both arms' final pairs);
forecast peak 65.0 GB of the ~100 GB pool. Post-completion:
22 checkpoints, 65,008,578,527 bytes — exactly one new final
pair, zero periodics, **zero deletions**.

## Protocol

Identical to the arms: greedy, seed 1234, tml_v0,
max_tokens 768, $0 free tier; pinned dev-set sha256s
re-verified before sampling (conflict `2e1e4f08…`,
requirements `c0fedcd1…`, composition `edd3bda8…` — all
match EXPERIMENT_PLAN.md). Scorers unmodified:
`baselines/score_confdev.py`, `baselines/score_reqdev.py`,
`composition_dev/baselines/score_compdev_semantic.py`
(its baseline scores file was snapshotted and restored
byte-identical; sha256 `05460a71…` before and after),
`yang-learn/score_bench.py`. 374 generations in
`arm_results/gens_*_arm_replay.jsonl`.

## 1. Conflict-order dev (52; gold 24 conflict / 28 none)

| Checkpoint | Envelope | Verdict acc | Full exact |
|---|---|---|---|
| v98 candidate (base) | 51/52 | 84.6% | 57.7% |
| Rule-and-format arm | 52/52 | 96.2% | 92.3% |
| **Rebalanced replay arm** | **52/52** | **94.2%** | **80.8%** |

Failure classes: clean 42, detail_wrong 7, verdict_wrong 3
(all 3 are false positives; 0 false negatives, as with every
checkpoint). Beats the candidate's baselines on both metrics;
below the rule arm (detail errors 7 vs 2).

## 2. Requirements-reconciliation dev (52; gold delta 32 / no-op 8 / clarify 12)

| Checkpoint | Outcome-class acc | Full correctness |
|---|---|---|
| v98 candidate (base) | 82.7% | 38.5% |
| Rule-and-format arm | 96.2% | 86.5% |
| **Rebalanced replay arm** | **80.8%** | **63.5%** |

Per gold class (class -> full): delta 32/32 -> **23/32**
(rule arm 25/32; candidate 0/32), no-op 8/8 -> 8/8,
clarify **2/12 -> 2/12** (rule arm 12/12). The clarify class
collapsed: 7 clarify cases answered in an unrecognized form,
3 answered with a delta. Flooding the arm with typed_edit
positives and string-error negatives taught "always emit an
edit or an error" at the expense of the clarify outcome.

## 3. Composition dev retention (56; floor >= 54/56)

| Checkpoint | Semantic pass | Intended | Preserved | unparseable / unsupported_op / invalid_edit |
|---|---|---|---|---|
| v98 candidate | **56/56** | 56 | 56 | 0 / 0 / 0 |
| Rule-and-format arm | **56/56** | 56 | 56 | 0 / 0 / 0 |
| **Rebalanced replay arm** | **9/56** | 9 | 11 | 9 / 0 / 35 |

**Retention FAIL.** The generations emit composition edits in
the plain legacy form (target.list + key, no `keys` echo, no
`new` payload) — the v71-era failure class from the paired
comparison — and the deterministic applier rejects them as
invalid_edit. The 480 held-constant records (dialect block +
rule records) could not hold the composition dialect against
1,952 legacy-form records at up to 6 exposures each.

## 4. bench214 legacy regression guard (214; candidate 203, drop > 2 fails)

| Checkpoint | Overall | IV (70) | PM (34) | RS (28) | SR (40) | TE (42) |
|---|---|---|---|---|---|---|
| v98 candidate | **203 (94.9%)** | 62 | 32 | 28 | 40 | 41 |
| Rule-and-format arm | 188 (87.9%) — FAIL | 61 | 30 | 28 | 40 | 29 |
| **Rebalanced replay arm** | **80 (37.4%) — FAIL** | **0** | 11 | 28 | **0** | **41** |

The targeted family is fully restored — typed_edit 41/42,
exactly the candidate's score (rule arm: 29/42) — and
revised_schema is untouched (28/28). Everything the replay
displaced collapsed: instance_validity answers flipped from
the bench's prose verdict lead to the corpus JSON verdict
form (`{"status": "invalid", "rule": …}`), which the
lead-verdict grader cannot read (0/70); state_reconstruction
drifted off exact-match everywhere (0/40); path_meaning fell
to 11/34. The rule arm's diverse filler (revised_schema +
state_reconstruction records) was load-bearing for breadth:
it was never inert padding.

## Interpretation

The #298 hypothesis — replace non-target filler with legacy
typed_edit replay to protect breadth while keeping the rule
gains — is **refuted at this mix**. Replay is not a neutral
substitute for diverse filler: at 80% of the arm (and up to
6 exposures per record) the legacy typed_edit form became the
model's default output dialect, restoring the one family it
names while overriding the composition dialect, the bench's
IV prose form, SR exactness, and the clarify outcome. The
dose makes the poison: the same records at the rule arm's
~23%-of-filler share (561 typed_edit records, mixed with RS
and SR) cost typed_edit nothing like this. A successor
intervention would need the replay as a minority ingredient
inside a diverse filler, not as the filler — under a new
proposal; the dev sets have now been used for three rounds of
arm selection and any successor should treat them
accordingly.

## Adoption verdict (plan decision rule, applied to this arm)

| Criterion | Rebalanced replay arm |
|---|---|
| Beats candidate baselines — conflict verdict 84.6% / full-exact 57.7% | ✓ 94.2% / 80.8% |
| Beats candidate baseline — requirements full 38.5% | ✓ 63.5% |
| Composition retention >= 54/56 | ✗ 9/56 |
| bench214 guard (drop <= 2 vs 203) | ✗ 80 (−123) |

**Not adopted.** The guard and the retention floor are both
absolute in the plan, and both fail by wide margins.

**Holdouts: NOT read.** The confirmatory read (reserved
skill holdouts 52 + 52, then the sealed 120-case v98
workflow holdout) happens only after every adoption gate
passes on dev. They did not, so no holdout file was opened
for this scoring. NetConfEval was likewise not re-scored
(frozen report-only read; no adoption decision remains for
it to inform).

## Artifacts

`arm_results/`: `run_sample_replay.py`,
`run_replay_sampling.sh`, `sweep_replay.log`,
`gens_{confdev,reqdev,compdev,bench214}_arm_replay.jsonl`
(374 generations), `scores_*_arm_replay.*`, `run_*_arm_replay.log`.
Run package: `yang-learn/tinker-arm-replay/` (data,
REBALANCED_MANIFEST.json, training logs/metrics/config under
`tinker-arm-replay-logs/`). Builder:
`skill-tranche/build_rebalanced.py`.
