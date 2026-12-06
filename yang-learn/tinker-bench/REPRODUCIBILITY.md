# Reproducibility — yang-learn benchmark runs (bench v1 + NetConfEval step 1)

Everything below pins the artifacts behind `RESULTS.md` and
`NETCONFEVAL_RESULTS.md` (runs of 2026-12-05, Tinker free tier,
$0 spend). Sampling is resumable and deterministic in settings:
greedy decoding with a fixed seed; re-running `run_bench.py` with
the same inputs reproduces the same generation files modulo
service-side nondeterminism.

## (a) Benchmark datasets

**NetConfEval step 1** — Hugging Face dataset
`NetConfEval/NetConfEval`, revision **sha c148b68** (as recorded
in `benchmarks/netconfeval/BENCHMARK_PLAN.md` at download,
2026-12-04; MIT license). Local copies in
`benchmarks/netconfeval/`, sha256:

- `step_1_spec_translation.jsonl` (1,665 items):
  `a651b6f398d75ee49d4df46fbcf3662411ea584d86dff7373433ec9a2e3a7f25`
- `step_1_spec_conflict.jsonl` (1,680 items):
  `750287acb95b4b8cd33c84686e7ef4772c3a743c9254b740cbc1c350a6b520f1`

NetConfEval data was used for evaluation only and has never
entered any training split (see the overlap checks in
`NETCONFEVAL_OVERLAP.md`, including the extended pattern /
paraphrase checks).

**Bench v1** — the project's own frozen set:
`yang-learn/corpus/benchmark.jsonl` (209 items) +
`yang-learn/held_out.jsonl` (8 items) = 217 items.

## (b) Prompt construction

Sampler inputs are built by `prep_netconfeval.py`
(sha256 `567b115504807d6cd8191582a718af65aaa245da6f55819998431b0908f65889`)
for NetConfEval, and taken verbatim from the bench records for
bench v1. Construction:

- **NetConfEval**: two messages. System = the dataset row's own
  `description` text (the three policy categories, verbatim)
  + a fixed output instruction (translation or conflict variant,
  both quoted in full in `prep_netconfeval.py`). User = the row's
  `human_language`, verbatim. Prepared inputs:
  `nce_trans_input.jsonl` (sha256
  `8dc5843815b9658ca87d4ad467db29184bead383873bd23f563b12888e7b6ed0`)
  and `nce_conf_input.jsonl` (full 1,680; the earlier seeded
  500-item subset input is preserved as
  `nce_conf_input_subset500.jsonl`, seed 20261205).
- **Bench v1**: a single user message carrying the record's
  `prompt` text; no system message (the training conversations
  have none).

Verbatim example — translation item `trans-0`:

System:
```
The network requirements are in three categories below:
a.  Reachability
Given location l1 and prefix p1, reachability from l1 to p1 means that l1 can send packets to p1 directly or through other locations. Requirements would focus on allowing or forbidding the reachability from location to prefix.
b.  Waypoint
Given location l1 and destination prefix p1, waypoint means that if l1 wants to reach p1, the traffic path should include a list of locations.
c.  Load Balancing
Given location l1 and destination prefix p1, load balancing means if l1 wants to reach p1, the traffic path should be load-balanced across a certain number of paths.


Translate the operator requirements into a formal specification. Reply with a single JSON object and nothing else. The object must have exactly the keys "reachability", "waypoint", and "loadbalancing". "reachability" maps a location name to the list of prefixes it can reach. "waypoint" maps "(location,prefix)" to the list of locations the traffic must pass through. "loadbalancing" maps "(location,prefix)" to the number of paths, an integer. Use {} for a category with no requirements.
```

User:
```
100.0.4.0/24 is accessible from istanbul.
```

Verbatim example — conflict item `conf-0`:

System:
```
The network requirements are in three categories below:
a.  Reachability
Given location l1 and prefix p1, reachability from l1 to p1 means that l1 can send packets to p1 directly or through other locations. Requirements would focus on allowing or forbidding the reachability from location to prefix.
b.  Waypoint
Given location l1 and destination prefix p1, waypoint means that if l1 wants to reach p1, the traffic path should include a list of locations.
c.  Load Balancing
Given location l1 and destination prefix p1, load balancing means if l1 wants to reach p1, the traffic path should be load-balanced across a certain number of paths.


The requirements may contain conflicting statements. Decide whether a conflict exists, and also translate the requirements into a formal specification. Reply with a single JSON object and nothing else, of the form {"conflict": true or false, "spec": {...}} where "spec" is the formal specification. The object must have exactly the keys "reachability", "waypoint", and "loadbalancing". "reachability" maps a location name to the list of prefixes it can reach. "waypoint" maps "(location,prefix)" to the list of locations the traffic must pass through. "loadbalancing" maps "(location,prefix)" to the number of paths, an integer. Use {} for a category with no requirements.
```

User:
```
istanbul cannot reach 100.0.4.0/24.
Traffic originating from istanbul can reach the subnet 100.0.4.0/24.
```

## (c) Decoding settings

Identical for every arm, via `sample_bench.py`
(sha256 `0b84093f964668826dae514253e81cc751cc83042099bf5b39fb9927beae25f7`)
driven by `run_bench.py`:

- Renderer `tml_v0`, resolved from the free model ID exactly as
  the training run resolves it; default thinking effort 0.9 (the
  renderer's, baked into training — not overridden).
- Greedy decoding: temperature 0, seed 1234, one sample per item.
- max_tokens: **2560** for NetConfEval step 1 (expected specs run
  to ~8.5K chars); 768 for bench v1 (matching run 2's
  `eval_batched.py`).
- Stop sequences: the renderer's own (`[200006]`).
- Answer extraction: the renderer's `parse_response` +
  `get_text_content` (thinking parts stripped); on a malformed
  parse the raw decoded text is kept and the row flagged
  (`parse` field in the generation files).
- Arms: **base** = `thinkingmachines/Inkling-2-Mini:peft:65536:free`
  (no checkpoint); **smoke** =
  `tinker://4b048051-7d8c-5e7b-825f-0bb2da33a7a0:train:0/sampler_weights/final`
  (bench v1 only); **full** =
  `tinker://34e5bd11-7df6-52a1-a535-945764fc2a12:train:0/sampler_weights/final`.

## (d) Scorer revision

- Bench v1: `yang-learn/score_bench.py` (+ `bench_extra.py`
  diagnostic), unmodified, exactly as the Qwen run-2 evaluation.
- NetConfEval step 1: `score_netconfeval.py` in this folder,
  sha256 `c20e3f42f6c65b5d331b5e3482e74df5e00aeca57fe995c40d60666ece7d03a0`,
  committed in this repository at `c8a972a5` (the commit that
  introduced the tinker-bench package). It mirrors the
  authors' verifier from **RedHatResearch/NetConfEval**
  (`netconfeval/common/utils.py`, `compare_result`, retrieved
  2026-12-05), including the documented always-truthy waypoint
  generator quirk (kept, not fixed — see the scorer docstring
  and `NETCONFEVAL_RESULTS.md`). The dataset itself ships no
  scorer; this mirror is the scoring definition for all numbers
  reported here.

## (e) Per-case outcomes

`step1_percase_outcomes.jsonl` (built by
`build_percase_outcomes.py` from the scorer's per-row outputs)
covers **all** step-1 items for both arms — translation
1,665 × 2 and conflict 1,680 × 2 = 6,690 rows — with item id,
arm, accuracy, total_expected, fail, wrong, exact_match,
format_error, and (conflict) pred/true conflict flags,
stopped_cleanly, and output_tokens. Aggregate scores live in
`scores_nce_{trans,conf}_{base,full}.json`; the superseded
500-item conflict subset scores are preserved as
`scores_nce_conf_{base,full}_subset500.json`.
