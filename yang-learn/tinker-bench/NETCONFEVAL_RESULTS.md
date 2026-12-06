# NetConfEval step 1 — results (Tinker free tier, 2026-12-05)

External benchmark (MIT CSAIL, arXiv:2507.23151), step 1 only:
natural-language policy → formal spec (reachability / waypoint /
load-balancing JSON). Arms: **base** (Inkling 2 Mini untuned) and
**full** (the 105,406-record yang-learn LoRA checkpoint). Smoke
arm skipped per plan. Greedy decoding, renderer `tml_v0`,
max_tokens 2560 (expected specs run to ~8.5K chars). **Spend: $0.**

## Set sizes

- **Translation: FULL SET for both arms** — 1,665 / 1,665 items.
- **Conflict: FULL SET for both arms** — 1,680 / 1,680 items
  (completed 2026-12-05; an earlier seeded 500-item subset run,
  seed 20261205, is preserved below as *superseded* — the full
  set is the headline). Of the 1,180 items beyond the subset,
  the base arm reuses 105 generations from the stopped first
  full-set attempt (`gens_nce_conf_base_partial.jsonl`, sampled
  under identical settings from the identical full input; the
  other 48 partial rows were already part of the subset), and
  1,075 were sampled fresh. The full arm sampled all 1,180 fresh.

## Zero-overlap check (before sampling)

All 3,345 step-1 items were compared against every yang-learn
corpus split (135,132 records; 270,264 prompt+completion texts)
by normalized exact match, word 8-gram shingles, and substring
containment over the items' `human_language` fields:
**0 items flagged** — nothing excluded. Extended checks added
2026-12-05 (abstracted policy-pattern matching, cue-signature
comparison, and content-word Jaccard paraphrase screening
against the grown corpus of 137,835 records) also flag **0**
items; max observed Jaccard 0.30, far below the 0.50 threshold.
Method and counts: `NETCONFEVAL_OVERLAP.md`,
`overlap_report.json`, `overlap_report_extended.json`.
NetConfEval data has never entered any training split.

## Scoring — what was implemented

The dataset ships no scorer. `score_netconfeval.py` mirrors the
authors' verifier (`RedHatResearch/NetConfEval`,
`netconfeval/common/utils.py`, `compare_result`) as described in
`benchmarks/netconfeval/BENCHMARK_PLAN.md`:

- Per-item accuracy = successful expected entries / total
  expected entries (reachability pairs + waypoint keys +
  load-balancing keys) — the paper's headline metric shape.
  An item fails an entry if the expected entry is missing from
  the result; extra result entries count as *wrong*, except
  waypoint-implied reachability pairs, which the authors exempt.
  Result keys are space-stripped before comparison (the authors'
  normalization).
- One documented deviation: the authors' waypoint value check
  contains an always-truthy generator expression, so in their
  code a waypoint entry succeeds on key presence alone. The
  mirror keeps that behavior and says so, rather than silently
  "fixing" the reference.
- Also reported: micro accuracy (entry-weighted), whole-spec
  exact-match count, format errors (no parseable JSON object),
  and for conflict items the flag accuracy with the full
  confusion counts. A conflict item's expected spec is the
  pre-conflict requirement set; the flag is scored separately.
  Format failures and missed conflicts (FN) are reported as
  separate lines below; the FN line is split into
  answered-"false" misses vs no-flag misses (analysis of the
  scorer's per-row output, scorer itself unmodified).

## Results

### Translation (full set, n = 1,665)

| Arm | Mean accuracy (paper metric) | Micro accuracy | Exact-match items | Format errors | Spurious ("wrong") entries |
|---|---|---|---|---|---|
| base | 0.909 | 0.461 | 1,513 (90.9%) | 40 | 4 |
| **full** | **0.982** | **0.823** | **1,568 (94.2%)** | 10 | 182 |

### Conflict (FULL SET, n = 1,680)

| Arm | Mean accuracy | Micro accuracy | Exact-match items | Format errors | Conflict-flag accuracy |
|---|---|---|---|---|---|
| base | 0.458 | 0.157 | 768 (45.7%) | 909 | 0.454 (TP 60, TN 703, FP 0, FN 795, no-flag 917) |
| **full** | **0.946** | **0.671** | **1,457 (86.7%)** | 27 | **0.971** (TP 820, TN 811, FP 0, FN 35, no-flag 27) |

Missed conflicts (FN), split by failure mode:

| Arm | FN total | — answered "false" | — no parseable flag |
|---|---|---|---|
| base | 795 | 0 | 795 |
| full | 35 | 22 | 13 |

Format failures are the `Format errors` column (no parseable
JSON object at all): base 909, full 27. The no-flag counts are
slightly larger (base 917, full 27) because a few generations
produced a parseable object without a usable `conflict` key.
Neither arm produced a single false positive on the full set.

### Generation health

| Gens file | n | Clean stops | Mean output tokens | Hit 2,560 cap |
|---|---|---|---|---|
| trans, base | 1,665 | 1,510 | 843.7 | 155 |
| trans, full | 1,665 | 1,655 | 232.9 | 10 |
| conf, base (full set) | 1,680 | 737 | 1,806.4 | 944 |
| conf, full (full set) | 1,680 | 1,670 | 200.5 | 10 |

Reading: the base model is a competent translator on small
batches (90.9% of translation items exact) but collapses as
batches grow (micro 0.461), and on conflict items it mostly
never finishes an answer at all — on the full set, every one of
its 795 missed conflicts is a no-flag failure (it was still
thinking at the token cap on 944/1,680 items), never an answered
"false". The fine-tuned model is uniformly stronger:
near-ceiling translation including large batches (micro 0.823),
and on the full conflict set it answers nearly every item with
zero false positives; its 35 missed conflicts split between 22
answered-"false" misses and 13 no-flag failures, and its
residual errors are spec-completeness on large batches (micro
0.671 vs mean 0.946), not flag errors.

Incidents: runtime restarts interrupted sampling three times
(the base bench run at 127/217 in stage 1; the full-arm conflict
subset run at 347/500; and the base-arm conflict full-set run
at 947/1,680). All resumed from the incrementally saved
generations with no items lost or duplicated; final files cover
every item exactly once (verified by id set against the input).

## Superseded — conflict seeded subset (n = 500 of 1,680)

The numbers below are the earlier subset run (seed 20261205),
kept for provenance. **They are superseded by the full-set
results above** — do not cite them as the conflict results.
The subset was originally chosen because base-arm conflict
generations averaged ~1,800 output tokens (56% hit the
2,560-token cap mid-thinking), putting the projected full-set
total for stage 2 past the ~3-hour envelope; the full set was
completed later the same day. The base full-set run that was
stopped at 153 items contributed 48 rows to this subset (and
105 further rows to the full set); 452 were sampled fresh.

| Arm | Mean accuracy | Micro accuracy | Exact-match items | Format errors | Conflict-flag accuracy |
|---|---|---|---|---|---|
| base | 0.450 | 0.133 | 224 (44.8%) | 275 | 0.450 (TP 17, TN 208, FP 0, FN 239, no-flag 275) |
| **full** | **0.938** | **0.574** | **436 (87.2%)** | 11 | **0.966** (TP 244, TN 239, FP 0, FN 12, no-flag 11) |

Generation health (subset): conf base — 218/500 clean stops,
mean 1,814.7 output tokens, 282 at cap; conf full — 495/500
clean stops, mean 208.4, 5 at cap. The subset tracked the full
set closely (mean accuracy 0.450→0.458 base, 0.938→0.946 full;
flag accuracy 0.450→0.454, 0.966→0.971).

Files: `gens_nce_{trans,conf}_{base,full}.jsonl`,
`scores_nce_{trans,conf}_{base,full}.json` (full-set scores),
`scores_nce_conf_{base,full}_subset500.json` (superseded subset
scores), `gens_nce_conf_base_partial.jsonl` (the stopped
full-set base run, 153 items, kept for audit),
`step1_percase_outcomes.jsonl` (per-case outcomes, all step-1
items, both arms), `prep_netconfeval.py`,
`score_netconfeval.py`, `overlap_check.py`,
`overlap_check_extended.py`, `REPRODUCIBILITY.md`.
