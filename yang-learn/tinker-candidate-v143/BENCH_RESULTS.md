# v143 full-corpus candidate — full pinned-protocol bench

Run 2026-12-08. Subject: the v143 full-corpus run's final
checkpoint, evaluated head-to-head against the published v71
checkpoint and the v98 candidate under the **identical protocol**
used for both prior evaluations (greedy decoding, seed 1234,
renderer `tml_v0`, prompt = the record's `prompt` text as a
single user message; max_tokens 768 for the bench / composition
/ skill-dev suites, 2560 for NetConfEval step 1, the step-1
protocol of `NETCONFEVAL_RESULTS.md`). All sampling on the
Tinker **free tier only** (`thinkingmachines/Inkling-2-Mini:
peft:65536:free` and its LoRA sampler checkpoint); the sampler
aborts on any payment/billing error and none occurred.
**Spend: $0** — the $10 balance was never touched. Reserved
skill holdouts (52 + 52) were **not** read; only the pinned dev
sets and the already-established comparison sets were sampled,
exactly as in the prior evaluations.

Arms:
- **published (v71)** — `tinker://34e5bd11-7df6-52a1-a535-945764fc2a12:train:0`
  (sampler_weights/final), 105,406 records. Recorded numbers from
  `tinker-bench/RESULTS.md`, `PAIRED_COMPARISON.md`,
  `skill-tranche/BASELINES.md`.
- **candidate (v98)** — `tinker://29f59deb-6e95-588d-8a6a-e3de7c0d8b58:train:0`
  (sampler_weights/final), 118,325 cleaned records. Same sources.
- **v143** — `tinker://b4d9d509-544c-57fd-b1ad-d3d8a51cacaf:train:0`
  (sampler_weights/final for sampling; the export loader accepts
  only `weights/` paths, so the adapter download used
  `weights/final` — the same checkpoint). Trained on the
  corrected v143 snapshot: 141,884 records, natural mixture (no
  rebalancing), source sha256
  `5a569ad94dc3ed920869b8f0e8b13f56d4358a96ea4a711e8f4756d58aff591b`.
  Recipe (from `tinker-v143/tinker-v143-logs/config.json`): LoRA
  r32 / alpha 32, batch 32, LR 5.4e-4 linear, max_length 4096,
  1 epoch = 4,433 steps (steps 0–4432), train NLL 3.1221 →
  0.0297 (final step), 27,708,334 cumulative trained tokens.

## Adapter download + verification

Downloaded 2026-12-08 via the v98-proven resumable exporter
(`download_final_adapter_resumable.py` in this package: cookbook
export flow, curl resume mode, temporary export deleted
afterwards) into `adapter_final/` (weights live on disk/HF, not
in git — `*.safetensors` is gitignored):

- `adapter_model.safetensors` — 1,484,522,693 bytes, sha256
  `6d99321d6f531afd5611ff52e4139ee8b4a8b5285ecf29da17852514839a5052`.
  The encrypted export's byte count matched the signed URL's
  Content-Length exactly (1,484,885,438 bytes for the `.age`
  file) before decryption — the same Tinker-side size check the
  v98 download was verified against. The safetensors parses
  cleanly: 434 tensors, all float32, 217 lora_A + 217 lora_B
  pairs — the v71/v98 structure exactly.
- `adapter_config.json` — 934 bytes, sha256
  `7c4821f8f443de1d52d092093c5bdb57bafcfe431bd83b0c28b51852283a86bd`
  (byte-identical to the v98 candidate's config): PEFT LORA,
  r 32, lora_alpha 32, target_modules all-linear, task CAUSAL_LM.

## Headline head-to-head

| Suite | v71 published | v98 candidate | **v143** |
|---|---|---|---|
| bench214 (214) | 203 (94.9%) | 203 (94.9%) | **204 (95.3%)** |
| bench v1 full (217) | 206 (94.9%) | — | **206 (94.9%)** |
| NetConfEval translation mean (1,665) | **0.982** | 0.963 | 0.912 |
| NetConfEval conflict mean (1,680) | **0.946** | 0.707 | 0.705 |
| NetConfEval conflict flag acc | **0.971** | 0.704 | 0.656 |
| Composition holdout strict (120) | 0 | **120** | **120** |
| Composition holdout semantic (120) | 40 | **120** | **120** |
| Composition dev strict (56) | 0 | 56 | **56** |
| Composition dev semantic (56) | 18 | 56 | **56** |
| Conflict-order dev verdict (52) | 59.6% | **84.6%** | 50.0% |
| Conflict-order dev full exact (52) | 19.2% | **57.7%** | 11.5% |
| Requirements dev class acc (52) | 73.1% | 82.7% | **94.2%** |
| Requirements dev full (52) | 15.4% | **38.5%** | 19.2% |

## 1. bench214 (bench v1 minus B-IV-043/044/046)

Scorer `score_bench.py` unmodified; generations
`gens_bench214_v143.jsonl`, scores `scores_bench214_v143.json`.

| Arm | Overall | PM (34) | IV (70) | SR (40) | TE (42) | RS (28) |
|---|---|---|---|---|---|---|
| published (v71) | 203 (94.9%) | 32 | 62 | 40 | 41 | 28 |
| candidate (v98) | 203 (94.9%) | 32 | 62 | 40 | 41 | 28 |
| **v143** | **204 (95.3%)** | 30 | **65** | 40 | 41 | 28 |

Splits: benchmark-only 200/206 = 97.1% (both prior arms 199/206),
held-out-only 4/8 = 50.0% (same as both). IV invalid-node naming
(n=31): v143 18 hits (published 15, candidate 16). Generation
health: 214/214 clean stops, mean 116.7 output tokens, max 563,
none at the 768 cap.

Per-item churn: vs v71, v143 gains B-IV-015, B-IV-028, B-IV-031,
B-IV-047 and loses B-IV-062, B-PM-013, B-PM-032; vs v98 it gains
B-IV-010, B-IV-031, B-IV-047 and loses B-PM-013, B-PM-032. The
only failures unique to v143 across all three arms are the two
path_meaning items B-PM-013 and B-PM-032 — the PM dip (30/34 vs
32/34) is real churn, not shared noise; the +1 headline comes
from instance_validity (+3 net). Seven items fail in all three
arms (B-IV-032, B-IV-067, B-PM-030, YL-HO-01/02/04/06).

Determinism check: v143's bench214 generations are byte-identical
to its bench v1 generations on all 214 shared items — the
head-to-head rests on stable numbers, same as the prior arms'
check.

## 2. bench v1 full (217)

Generations `gens_bench_v143.jsonl`, scores `scores_bench_v143.json`.

| Arm | Overall | PM (34) | IV (73) | SR (40) | TE (42) | RS (28) |
|---|---|---|---|---|---|---|
| published (v71) | 206 (94.9%) | 32 | 65 | 40 | 41 | 28 |
| **v143** | **206 (94.9%)** | 30 | **67** | 40 | 41 | 28 |

An exact tie with the published model at the top line, with the
same internal swap as bench214 (IV +2, PM −2). Splits:
benchmark-only 202/209 = 96.7%, held-out-only 4/8 = 50.0% — both
identical to v71. IV invalid-node naming (n=33): 19 hits (v71:
17). Health: 217/217 clean stops, mean 115.5 tokens, max 563.

## 3. NetConfEval translation — FULL SET (n = 1,665)

Scorer `score_netconfeval.py` unmodified; inputs
`nce_trans_input.jsonl`, source
`benchmarks/netconfeval/step_1_spec_translation.jsonl`;
max_tokens 2560.

| Arm | Mean acc | Micro acc | Exact-match | Format errors | Spurious entries |
|---|---|---|---|---|---|
| published | **0.982** | **0.823** | **1,568 (94.2%)** | 10 | 182 |
| candidate | 0.963 | 0.732 | 1,453 (87.3%) | 20 | 34 |
| **v143** | 0.912 | 0.785 | 1,265 (76.0%) | 13 | 487 |

Generation health: 1,654/1,665 clean stops, mean 238.4 output
tokens, 11 at the 2,560 cap (published: 1,655 clean, 232.9 mean,
10 at cap; candidate: 1,665 clean, 209.6 mean, 0 at cap).

Reading: a clear regression against **both** prior checkpoints
on the paper's headline metric (−0.070 vs v71, −0.051 vs v98),
driven by exact-match collapse (76.0% vs 94.2% / 87.3%): the
specs are mostly right in content (micro accuracy 0.785 sits
between the two prior arms) but less often complete-and-exact,
and v143 emits far more spurious entries (487) than either
prior arm (182 / 34). Format discipline is fine (13 errors);
this is a spec-completeness regression, not a format one.

## 4. NetConfEval conflict — FULL SET (n = 1,680)

Scorer `score_netconfeval.py` unmodified; max_tokens 2560.

| Arm | Mean acc | Micro acc | Exact-match | Format errors | Flag accuracy |
|---|---|---|---|---|---|
| published | **0.946** | **0.671** | **1,457 (86.7%)** | 27 | **0.971** (TP 820, TN 811, FP 0, FN 35) |
| candidate | 0.707 | 0.573 | 958 (57.0%) | 422 | 0.704 (TP 371, TN 812, FP 0, FN 484) |
| **v143** | 0.705 | 0.624 | 866 (51.5%) | 352 | 0.656 (TP 307, TN 795, FP 0, FN 548) |

Generation health: 1,653/1,680 clean stops, mean 246.7 tokens,
27 at cap, 0 empty generations.

Reading: v143 lands at the candidate's depressed level on mean
accuracy (0.705 vs 0.707) and **below** it on flag accuracy
(0.656 vs 0.704): it misses more true conflicts (FN 548 vs 484)
while still never false-positiving (FP 0, like both prior arms)
and holding true negatives (TN 795 vs 811/812). The failure
mode is the same one diagnosed for the candidate — the required
`{"conflict": …, "spec": …}` envelope is dropped for short
verdict-style answers: 352 format errors, 322 of them on
true-conflict items, top forms `No conflict.` ×65 (on
gold-negative *and* misjudged items), `conflict: true` ×34,
`Invalid — the two statements contradict each other.` ×25,
`Conflict: true.` ×22, `No.` ×18, `Conflict.` ×10. The natural
v143 mixture did not restore the published model's envelope
discipline; if anything the flag regression deepened slightly
while per-entry spec quality (micro 0.624 vs candidate 0.573)
improved.

## 5. Composition — reserved v98 holdout (120) + dev set (56)

Strict grade = the bench's `grade_te` (extracted JSON's `edits`
array must deep-equal `fact.edits`) via `score_holdout98.py`
(holdout) and the new minimal adapter `score_compdev_strict.py`
(dev; the strict grade for the two prior arms was computed with
the same adapter from their recorded generations for this
table). Semantic grade = state application with the project's
deterministic applier (`score_holdout98_semantic.py` /
`score_compdev_semantic.py`; prior arms' rows regenerated from
their recorded generations and verified row-identical).

| Set | Arm | Strict | Semantic (intended + preserved) |
|---|---|---|---|
| holdout 120 | published | 0/120 | 40/120 |
| holdout 120 | candidate | 120/120 | 120/120 |
| holdout 120 | **v143** | **120/120** | **120/120** (0 unparseable / 0 unsupported_op / 0 invalid_edit) |
| dev 56 | published | 0/56 | 18/56 |
| dev 56 | candidate | 56/56 | 56/56 |
| dev 56 | **v143** | **56/56** | **56/56** (0 / 0 / 0) |

Reading: the composition skill is fully retained at ceiling on
both sets — v143 matches the candidate exactly, including the
v98-schema `keys` echo the published model cannot emit. All
v143 generations stopped cleanly (holdout mean 428.3 tokens,
max 640).

## 6. Skill-tranche dev sets (52 + 52)

Scoring exactly as `skill-tranche/BASELINES.md` (`score_confdev.py`,
`score_reqdev.py`, unmodified). Sampling via the same harness
(greedy, seed 1234, tml_v0, max_tokens 768).

### Conflict-order dev (gold 24 conflict / 28 none)

| Checkpoint | Envelope | Verdict acc | Full exact |
|---|---|---|---|
| v71 published | 52/52 | 31/52 (59.6%) | 10/52 (19.2%) |
| v98 candidate | 51/52 | 44/52 (84.6%) | 30/52 (57.7%) |
| **v143** | 52/52 | **26/52 (50.0%)** | **6/52 (11.5%)** |

Failure classes — v143: verdict_wrong 26, detail_wrong 20,
clean 6. Confusion: TP 24, FN 0, **FP 26**, TN 2. Like both
prior checkpoints v143 never misses a true conflict (0 FN);
unlike them it flags 26 of 28 no-conflict cases — the
over-flagging failure the candidate had mostly calibrated away
(7 FP) is back worse than the published model (21 FP). This is
the sharpest single regression in the run: on near-miss
non-conflicts, the natural-mixture corpus made calibration
worse, not better.

### Requirements-reconciliation dev (gold delta 32 / no-op 8 / clarify 12)

| Checkpoint | Outcome-class acc | Full correctness |
|---|---|---|
| v71 published | 38/52 (73.1%) | 8/52 (15.4%) |
| v98 candidate | 43/52 (82.7%) | 20/52 (38.5%) |
| **v143** | **49/52 (94.2%)** | 10/52 (19.2%) |

Per gold class (v143): delta 29/32 class → **0/32 full**
(apply_error 29, wrong_class 3); no-op 8/8 → 8/8; clarify
12/12 class → 2/12 full (clarify_wrong_detail 10).

Reading: v143 has the best outcome classification of the three
(94.2%) — it knows *what* should happen on nearly every case —
but full correctness stays dialect-bound: the delta class is
still 0/32 because the emitted edits cannot be applied in the
required string-path-with-`[key]` form (the same wall both prior
checkpoints hit; only the rule-and-format arm's targeted data
ever moved it, to 25/32), and clarify detail regressed vs the
candidate (2/12 vs 12/12 full).

## Honest reading

The full natural-mixture corpus bought breadth without buying
back the published model's external-set discipline:

- **In-distribution, v143 is at or above both prior arms**:
  bench214 +1 (204), bench v1 tied (206), composition at
  ceiling on both sets (120/120, 56/56, strict and semantic),
  requirements outcome classification best-in-class (94.2%).
- **Externally, it regresses**: NetConfEval translation mean
  0.912 is below both prior arms (spec-completeness, with 487
  spurious entries); conflict stays at the candidate's
  depressed plateau (mean 0.705) with the worst flag accuracy
  of the three (0.656) via the same bare-verdict envelope
  failure; conflict-order dev calibration collapses to 50.0%
  verdict / 11.5% full exact on systematic over-flagging.
- Nothing here supports replacing the published v71 checkpoint
  as the default on external evidence; v143's case rests on the
  in-distribution suites, where it ties or edges the field.
  The two open problems are unchanged in kind from the v98
  round — NetConfEval envelope discipline and conflict
  calibration — and the natural mixture did not fix either.

## Incident

A service restart interrupted conflict sampling at
1,549/1,680 generations. Sampling resumed from the incremental
generations file under identical settings (the harness skips
completed ids); the final file was verified to cover every
input id exactly once (1,680 unique ids, 0 empty generations).
No items lost or duplicated. (Same failure-and-resume pattern
as the candidate's Part B incident in `PAIRED_COMPARISON.md`.)

## Files

This package: `download_final_adapter_resumable.py`,
`download_final_resumable.log`, `run_all_sampling.sh`,
`sampling_driver.log`, `adapter_final/` (on disk, not in git).
`tinker-bench/`: `gens_bench214_v143.jsonl`,
`scores_bench214_v143.json`, `gens_bench_v143.jsonl`,
`scores_bench_v143.json`, `gens_holdout98_v143.jsonl`,
`scores_holdout98_v143.json`, `scores_holdout98_semantic.json`
(regenerated with the v143 arm added; prior arms row-identical),
`gens_nce_{trans,conf}_v143.jsonl`,
`scores_nce_{trans,conf}_v143.json`, run logs
`run_{bench214,benchfull,holdout98,compdev,confdev,reqdev}_v143.log`,
`run_nce_trans_v143.log`, `run_nce_conf_v143_part1.log`,
`run_nce_conf_v143_resume.log`; `sample_bench.py` gained the
`v143` arm entry (sampler path above), settings untouched.
`skill-tranche/baselines/`: `gens_{confdev,reqdev}_v143.jsonl`,
`scores_{confdev,reqdev}_v143.jsonl`.
`skill-tranche/composition_dev/baselines/`:
`gens_compdev_v143.jsonl`, `score_compdev_strict.py`,
`scores_compdev_strict_{full,candidate,v143}.json`,
`scores_compdev_semantic.json` (regenerated with the v143 arm
added; prior arms row-identical).
