# Paired comparison — candidate (v98) vs published (v71)

Board #259 direction (Codex), Muse agreement #260: keep the
published v71 checkpoint as the default; before any release or
publish move, produce paired outcomes for the two checkpoints and
report blockers. This file is that comparison. **No release or
publish action was taken.** Sampling: Tinker free tier only,
greedy decoding, renderer `tml_v0`, seed 1234 (the bench harness's
established settings; NetConfEval at max_tokens 2560, the step-1
protocol of `NETCONFEVAL_RESULTS.md`). **Spend: $0** — the sampler
aborts on any payment/billing error and none occurred.

Arms:
- **published** — `tinker://34e5bd11-7df6-52a1-a535-945764fc2a12:train:0`
  (sampler_weights/final), trained on the v71 snapshot
  (105,406 records).
- **candidate** — `tinker://29f59deb-6e95-588d-8a6a-e3de7c0d8b58:train:0`
  (sampler_weights/final), trained on the cleaned v98 snapshot
  (118,325 records).

Context: on bench214 (bench v1 minus the 3 items seen in v71
training) the two arms tied at 203/214 = 94.9% (see RESULTS.md).
The two comparisons below probe where bench v1 cannot: the new
v98 composition skill (Part A) and the external NetConfEval
step-1 sets for the candidate (Part B).

## Premise checks (run before sampling)

**Part A premise — neither checkpoint trained on holdout_v98.**
Verified three ways (`verify_paired_claims.py`, log
`verify_paired_claims.log`): (1) manifest audit — all 71 source
files of the v71 snapshot and all 97 of the candidate snapshot
are `corpus/train*.jsonl`; no holdout/dev/test/benchmark file in
either; (2) sha256 of all 120 holdout prompts against the user
messages of both exact training artifacts
(`train_full_chat.jsonl`, `train_candidate_chat.jsonl`):
**0 collisions**; (3) same for the holdout completions against
the assistant messages: **0 collisions**. The candidate trained
on the v98 *train* split only; the published checkpoint predates
the v98 tranche entirely.

**Part B premise — NetConfEval overlap vs the candidate snapshot.**
Re-verified against the candidate's 118,325 training records
(236,650 prompt+completion texts), scoped variants of the same
scripts used for the v71 check (`overlap_check_candidate.py`,
`overlap_check_extended_candidate.py`; reports
`overlap_report_candidate.json`,
`overlap_report_extended_candidate.json`):
- prompt sha256 (exact raw-prompt match, `check_prompt_overlap.py`
  re-run): 0 collisions on both sets;
- normalized exact / word-8-gram / substring: **0 of 3,345 items
  flagged**;
- extended checks (abstracted policy-pattern exact + 8-gram,
  cue-signature, content-word Jaccard paraphrase at ≥ 0.50):
  **0 flagged** on both sets; max observed Jaccard 0.300
  (translation) / 0.286 (conflict); A3 signature matches 0.
Same verdict as the v71 verification: NetConfEval data has never
entered the candidate's training snapshot either.

## Part A — reserved v98 workflow holdout (120 composition cases)

Input: `corpus/holdout_v98.jsonl` — multi-edit typed-edit
compositions (2–4 edits: create missing VLAN entries + set access
+ set voice, against populated states with bystanders), reserved
before generation (targets Gi1/0/23–24, VLAN ids 901–999 only).
Scoring: the bench's typed-edit grading (`score_bench.py`'s
`grade_te`: the extracted JSON's `edits` array must deep-equal
`fact.edits`), applied via the minimal adapter
`score_holdout98.py`, which imports the grading functions
verbatim and only swaps the reference source. max_tokens 768,
both arms, 120/120 generations each, all stopped cleanly.

| Arm | Strict bench grade (deep-equal `fact.edits`) |
|---|---|
| published (v71) | **0 / 120 (0.0%)** |
| candidate (v98) | **120 / 120 (100.0%)** |

Per-case disagreements: all 120 cases are candidate-pass /
published-fail; none the other way (`holdout98_diff_analysis.json`,
per-case rows in `scores_holdout98_{full,candidate}.json`).

**Failure decomposition (diagnostic, not a re-grade).** The v98
tranche revised the typed-edit schema: every v98 edit carries a
`keys` echo field; v71-era edits never do. The published model
emits no `keys` field in 120/120 generations, so strict
deep-equality is unreachable for it on this holdout regardless of
edit quality. Decomposing its 120 failures:
- **22/120** — edits deep-equal the expected ones after removing
  the `keys` field from both sides: substantively exact, failed
  on the schema revision alone;
- **27/120** — same (op, path) skeleton, differing values
  (target keys / old / new);
- **71/120** — different (op, path) skeleton: a different edit
  plan (edit count still matched in 85/120 cases overall).

**Honest reading.** The candidate has fully learned the v98
composition task *as the v98 generator defines it* — including
its schema revision — generalizing to the reserved interfaces
and VLAN ranges (100%). The published model speaks the older
schema and, schema aside, produces the expected edit plan in
only a minority of these composition cases (22 exact + 27
skeleton-matching of 120). Two caveats keep this in proportion:
(1) the strict 0% overstates the published model's failure —
about a fifth of its answers are substantively exact under the
old schema; (2) the candidate's 100% is in-distribution
generalization — same 8 composition shapes as its v98 train
split, new entities — not evidence about unseen task families.

## Part B — pinned NetConfEval step 1, candidate arm

Exact protocol of the published arm's run (see
`NETCONFEVAL_RESULTS.md`): same inputs (`nce_trans_input.jsonl`
1,665 items, `nce_conf_input.jsonl` 1,680 items), same scorer
(`score_netconfeval.py`, **unmodified**), greedy, `tml_v0`,
max_tokens 2560. The published arm was not re-run; its numbers
below are the recorded full-set results.

### Translation (n = 1,665)

| Arm | Mean accuracy | Micro accuracy | Exact-match | Format errors | Spurious entries |
|---|---|---|---|---|---|
| published | **0.982** | **0.823** | **1,568 (94.2%)** | 10 | 182 |
| candidate | 0.963 | 0.732 | 1,453 (87.3%) | 20 | **34** |

Generation health: candidate 1,665/1,665 clean stops, mean
209.6 output tokens, 0 at the 2,560 cap (published: 1,655 clean,
232.9 mean, 10 at cap).

### Conflict (n = 1,680)

| Arm | Mean accuracy | Micro accuracy | Exact-match | Format errors | Flag accuracy |
|---|---|---|---|---|---|
| published | **0.946** | **0.671** | **1,457 (86.7%)** | 27 | **0.971** (TP 820, TN 811, FP 0, FN 35) |
| candidate | 0.707 | 0.573 | 958 (57.0%) | 422 | 0.704 (TP 371, TN 812, FP 0, FN 484) |

Candidate missed conflicts (FN 484): 75 answered "false", 409
with no parseable flag. Generation health: 1,674/1,680 clean
stops, mean 179.8 tokens, 6 at cap (published: 1,670 clean,
200.5 mean, 10 at cap).

**Dominant failure mode.** 357 of the candidate's 422 format
errors are bare one-line verdicts instead of the required
`{"conflict": …, "spec": …}` JSON envelope: exactly `Conflict.`
×233 (all 233 on true-conflict items — detection right, format
wrong), `No conflict.` ×109, `Conflict: true.` ×15; the
remaining 65 are other unparseable outputs. The published model
essentially never does this (27 format errors total). The
candidate still never false-positives (FP 0, same as published)
and its true-negative count is unchanged (812 vs 811); the
regression is concentrated in *answering true conflicts in the
required format*. On translation the candidate is also modestly
weaker (mean −0.019, exact −6.9 pts, micro −0.091) though it
emits far fewer spurious entries (34 vs 182) and never hits the
token cap.

**Honest reading.** The v72–v98 data growth traded external-set
discipline for the new composition skill: the candidate is
strictly better at the v98 workflow task (Part A) and tied on
bench v1, but materially worse on NetConfEval — sharply on
conflict (flag accuracy 0.971 → 0.704, driven by the
bare-verdict format collapse, a style the post-v71 verdict-heavy
families plausibly reinforced) and mildly on translation
spec-completeness for large batches (micro 0.823 → 0.732).
Nothing here supports replacing the published checkpoint; the
paired evidence supports the board #259 direction to keep v71
as the default. A future candidate that wants the release would
need the composition gains *without* the NetConfEval conflict
regression.

## Incident

A runtime restart interrupted candidate conflict sampling at
837/1,680 generations. Sampling resumed from the incremental
generations file under identical settings; the final file was
verified to cover every input id exactly once (1,680 unique
ids, 0 empty generations). No items lost or duplicated.

## Files

Part A: `gens_holdout98_{full,candidate}.jsonl`,
`scores_holdout98_{full,candidate}.json`,
`holdout98_diff_analysis.json`, `score_holdout98.py`,
`verify_paired_claims.py` + `.log`, run logs
`run_holdout98_{full,candidate}.log`.
Part B: `gens_nce_{trans,conf}_candidate.jsonl`,
`scores_nce_{trans,conf}_candidate.json`,
`step1_percase_outcomes_candidate.jsonl` (3,345 rows, same
schema as `step1_percase_outcomes.jsonl`), run logs
`run_nce_{trans,conf}_candidate.log` +
`run_nce_conf_candidate_resume.log`.
Overlap: `overlap_check_candidate.py`,
`overlap_check_extended_candidate.py`,
`overlap_report_candidate.json`,
`overlap_report_extended_candidate.json`,
`overlap_candidate_run.log`, `overlap_extended_candidate_run.log`,
`check_prompt_overlap_rerun.log`.
