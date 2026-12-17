# v247 blend arm A (control) — full pinned-protocol bench

Run 2026-12-17. Subject: queue run 1 of the post-v371 training
queue (Avinash's direction, Dec 16, 2026, chat + Muse Board
#482) — the **control arm** of the v247 controlled-blend pair:
the v71-baseline-eligible data only (105,399 records, sha256
`ba96da1791d0c3d7d5381914d3482ca24c576d9cb84cd673e963c17bd4360fb7`,
chat file sha256
`ee9cdde0afdfef84a5126242376f7a7d4549704d470ebb465a6ea1a1bfccbe50`),
recipe pinned in `RUN_MANIFESTS_V247.json` (arm: control, name
v247-clean-v71-control). Evaluated head-to-head against the
published v71 checkpoint, the v98 candidate, the v143 candidate
and the v270 candidate under the **identical protocol** used
for the prior evaluations (greedy decoding, seed 1234, renderer
`tml_v0`, prompt = the record's `prompt` text as a single user
message; max_tokens 768 for the bench / composition / skill-dev
suites, 2560 for NetConfEval step 1, the step-1 protocol of
`NETCONFEVAL_RESULTS.md`). All sampling on the Tinker **free
tier only** (`thinkingmachines/Inkling-2-Mini:peft:65536:free`
and its LoRA sampler checkpoint); the sampler aborts on any
payment/billing error and none occurred. **Spend: $0** — the
$10 balance was never touched. Reserved skill holdouts (52 +
52) were **not** read, and the composition holdout (120) was
**not** sampled — only the pinned dev sets and the
already-established comparison sets were sampled.

Arms:
- **published (v71)** — `tinker://34e5bd11-7df6-52a1-a535-945764fc2a12:train:0`
  (sampler_weights/final), 105,406 records. Recorded numbers from
  `tinker-bench/RESULTS.md`, `PAIRED_COMPARISON.md`,
  `skill-tranche/BASELINES.md`.
- **candidate (v98)** — `tinker://29f59deb-6e95-588d-8a6a-e3de7c0d8b58:train:0`
  (sampler_weights/final), 118,325 cleaned records. Same sources.
- **v143** — `tinker://b4d9d509-544c-57fd-b1ad-d3d8a51cacaf:train:0`
  (sampler_weights/final), 141,884 records. Numbers from
  `tinker-candidate-v143/BENCH_RESULTS.md`.
- **v270** — `tinker://d00ed6aa-7215-5986-98c5-d03eca6e4a0e:train:0`
  (sampler_weights/final), 195,635 records. Numbers from
  `tinker-candidate-v270/BENCH_RESULTS.md`.
- **v247control** — `tinker://5db7f07d-6399-5900-83ed-086f94567ea1:train:0`
  (sampler_weights/final for sampling; the export loader accepts
  only `weights/` paths, so the adapter download used
  `weights/final` — the same checkpoint). The supervisor resumed
  the run several times; `5db7f07d` is the final session per
  `tinker-blend-v247-control/tinker-blend-v247-control-logs/checkpoints.jsonl`.
  Recipe (from the run's own `config.json`): LoRA r32 / alpha
  32, batch 32, LR 5.4e-4 linear, max_length 4096, 1 epoch =
  3,294 steps, train NLL 4.6439 (step 0) → 0.0205 (final step),
  17,903,427 cumulative trained tokens.

Sampling note: the first sampling driver was terminated
externally (SIGTERM) during the NetConfEval translation suite
at 509/1,665 generations; the harness is resumable (completed
ids are skipped) and the rerun completed every suite with no
re-sampling of finished items. The determinism check below
(bench214 generations byte-identical to the bench v1
generations on all 214 shared items) passed as with prior arms.

## Adapter download + verification

Downloaded 2026-12-17 via the v270-proven resumable exporter
(`download_final_adapter_resumable.py` in this package: cookbook
export flow, curl resume mode, temporary export deleted
afterwards) into `adapter_final/` (weights live on disk/HF, not
in git — `*.safetensors` is gitignored):

- `adapter_model.safetensors` — 1,484,522,693 bytes, sha256
  `a0017b657ea0175b64ed341693292ee9159f1c7e36644057c73e57b222bf6c7d`.
  The encrypted export's byte count matched the signed URL's
  Content-Length exactly (1,484,885,443 bytes for the `.age`
  file) before decryption. The safetensors parses cleanly: 434
  tensors, all float32, 217 lora_A + 217 lora_B pairs — the
  v71/v98/v143/v270 structure exactly.
- `adapter_config.json` — 934 bytes, sha256
  `7c4821f8f443de1d52d092093c5bdb57bafcfe431bd83b0c28b51852283a86bd`
  (byte-identical to the v98/v143/v270 candidates' config):
  PEFT LORA, r 32, lora_alpha 32, target_modules all-linear,
  task CAUSAL_LM.

## Headline head-to-head

| Suite | v71 published | v98 candidate | v143 | v270 | **v247control** |
|---|---|---|---|---|---|
| bench214 (214) | 203 (94.9%) | 203 (94.9%) | 204 (95.3%) | 203 (94.9%) | **205 (95.8%)** |
| bench v1 full (217) | 206 (94.9%) | — | 206 (94.9%) | 205 (94.5%) | **207 (95.4%)** |
| NetConfEval translation mean (1,665) | 0.982 | 0.963 | 0.912 | 0.960 | **0.990** |
| NetConfEval conflict mean (1,680) | **0.946** | 0.707 | 0.705 | 0.347 | 0.908 |
| NetConfEval conflict flag acc | **0.971** | 0.704 | 0.656 | 0.344 | 0.957 |
| Composition holdout strict (120) | 0 | **120** | **120** | not run | not run (see header) |
| Composition holdout semantic (120) | 40 | **120** | **120** | not run | not run (see header) |
| Composition dev strict (56) | 0 | **56** | **56** | **56** | 0 |
| Composition dev semantic (56) | 18 | **56** | **56** | **56** | 11 |
| Conflict-order dev verdict (52) | 59.6% | **84.6%** | 50.0% | 46.2% | 59.6% |
| Conflict-order dev full exact (52) | 19.2% | **57.7%** | 11.5% | 19.2% | 30.8% |
| Requirements dev class acc (52) | 73.1% | 82.7% | **94.2%** | 67.3% | 67.3% |
| Requirements dev full (52) | 15.4% | **38.5%** | 19.2% | 15.4% | 3.8% |

## 1. bench214 (bench v1 minus B-IV-043/044/046)

Scorer `score_bench.py` unmodified; generations
`gens_bench214_v247control.jsonl`, scores
`scores_bench214_v247control.json`.

| Arm | Overall | PM (34) | IV (70) | SR (40) | TE (42) | RS (28) |
|---|---|---|---|---|---|---|
| published (v71) | 203 (94.9%) | 32 | 62 | 40 | 41 | 28 |
| candidate (v98) | 203 (94.9%) | 32 | 62 | 40 | 41 | 28 |
| v143 | 204 (95.3%) | 30 | 65 | 40 | 41 | 28 |
| v270 | 203 (94.9%) | 31 | 63 | 40 | 41 | 28 |
| **v247control** | **205 (95.8%)** | 32 | 63 | 40 | **42** | 28 |

Splits: benchmark-only 200/206 = 97.1% (best of the five arms;
prior arms 199–200/206), held-out-only 5/8 = 62.5% (prior arms
4/8). IV invalid-node naming (n=31): 16 hits (published 15,
candidate 16, v143 18, v270 16). Generation health: 214/214
clean stops, mean 116.7 output tokens, max 563, none at the
768 cap.

Per-item churn: vs v71, v247control gains B-IV-015, B-IV-028,
YL-HO-06 and loses B-IV-062; vs v98 it gains B-IV-010, YL-HO-06
and loses nothing; vs v143 it gains B-PM-013, B-PM-032,
YL-HO-06 and loses B-IV-031, B-IV-047; vs v270 it gains
B-IV-045, B-PM-032, YL-HO-06 and loses B-IV-047. Six items fail
in all five arms (B-IV-032, B-IV-067, B-PM-030, YL-HO-01/02/04).

Determinism check: v247control's bench214 generations are
byte-identical to its bench v1 generations on all 214 shared
items — the head-to-head rests on stable numbers, same as the
prior arms' check.

## 2. bench v1 full (217)

Generations `gens_bench_v247control.jsonl`, scores
`scores_bench_v247control.json`.

| Arm | Overall | PM (34) | IV (73) | SR (40) | TE (42) | RS (28) |
|---|---|---|---|---|---|---|
| published (v71) | 206 (94.9%) | 32 | 65 | 40 | 41 | 28 |
| v143 | 206 (94.9%) | 30 | 67 | 40 | 41 | 28 |
| v270 | 205 (94.5%) | 31 | 65 | 40 | 41 | 28 |
| **v247control** | **207 (95.4%)** | 32 | 65 | 40 | **42** | 28 |

One item above the published/v143 tie at the top line — the
best bench v1 result of any checkpoint so far, driven by the
only perfect typed-edit family score (42/42; every prior arm
41/42). Splits: benchmark-only 202/209 = 96.7%, held-out-only
5/8 = 62.5% (held-out one above every prior arm's 4/8). IV
invalid-node naming (n=33): 17 hits (v71: 17, v143: 19, v270:
17). Health: 217/217 clean stops, mean 115.5 tokens, max 563.

## 3. NetConfEval translation — FULL SET (n = 1,665)

Scorer `score_netconfeval.py` unmodified; inputs
`nce_trans_input.jsonl`, source
`benchmarks/netconfeval/step_1_spec_translation.jsonl`;
max_tokens 2560.

| Arm | Mean acc | Micro acc | Exact-match | Format errors | Spurious entries |
|---|---|---|---|---|---|
| published | 0.982 | 0.823 | 1,568 (94.2%) | 10 | 182 |
| candidate | 0.963 | 0.732 | 1,453 (87.3%) | 20 | 34 |
| v143 | 0.912 | 0.785 | 1,265 (76.0%) | 13 | 487 |
| v270 | 0.960 | 0.781 | 847 (50.9%) | 15 | 640 |
| **v247control** | **0.990** | **0.835** | **1,576 (94.7%)** | 10 | 57 |

Generation health: 1,655/1,665 clean stops, mean 228.1 output
tokens, 10 at the 2,560 cap, 0 empty (published: 1,655 clean,
232.9 mean, 10 at cap).

Reading: the best translation result of any checkpoint on
every aggregate — mean accuracy 0.990 above the published
model's 0.982, micro 0.835, exact-match 94.7% (1,576, above
v71's 1,568), and spurious entries down to 57 (v71: 182, v98:
34 is the only lower count). The control arm — essentially the
v71 data recipe re-trained — does not merely reproduce v71 on
this suite, it edges it.

## 4. NetConfEval conflict — FULL SET (n = 1,680)

Scorer `score_netconfeval.py` unmodified; max_tokens 2560.

| Arm | Mean acc | Micro acc | Exact-match | Format errors | Flag accuracy |
|---|---|---|---|---|---|
| published | **0.946** | **0.671** | **1,457 (86.7%)** | 27 | **0.971** (TP 820, TN 811, FP 0, FN 35) |
| candidate | 0.707 | 0.573 | 958 (57.0%) | 422 | 0.704 (TP 371, TN 812, FP 0, FN 484) |
| v143 | 0.705 | 0.624 | 866 (51.5%) | 352 | 0.656 (TP 307, TN 795, FP 0, FN 548) |
| v270 | 0.347 | 0.329 | 201 (12.0%) | 1,080 | 0.344 (TP 63, TN 514, FP 0, FN 792) |
| **v247control** | 0.908 | 0.660 | 1,156 (68.8%) | 34 | 0.957 (TP 793, TN 815, FP 0, FN 62) |

Generation health: 1,664/1,680 clean stops, mean 213.3 tokens,
16 at cap, 0 empty generations.

Reading: a strong recovery from the v98/v143/v270 envelope
collapse — and still a clear second to v71. Mean accuracy
0.908 and flag accuracy 0.957 sit between v71 (0.946 / 0.971)
and the ~0.70 plateau of v98/v143; format errors are 34 (v71:
27), of which 16 outputs leak raw chat-template markers and
most of the rest open with a bare `Yes …` verdict instead of
the required `{"conflict": …, "spec": …}` envelope. Detection
remains perfectly conservative (FP 0, like every prior arm),
but 62 true conflicts are missed (v71: 35). Whole-spec
exact-match (68.8%) remains well below v71's 86.7% — the same
spec-completeness gap seen in every later checkpoint, milder
here.

## 5. Composition — dev set (56); holdout not run

Strict grade = the bench's `grade_te` via `score_compdev_strict.py`;
semantic grade = state application with the project's
deterministic applier (`score_compdev_semantic.py`; all five
arms regenerated in one pass — prior arms' aggregates verified
identical to their recorded values: full 18, candidate 56,
v143 56, v270 56).

| Set | Arm | Strict | Semantic (intended + preserved) |
|---|---|---|---|
| dev 56 | published | 0/56 | 18/56 |
| dev 56 | candidate | 56/56 | 56/56 |
| dev 56 | v143 | 56/56 | 56/56 |
| dev 56 | v270 | 56/56 | 56/56 |
| dev 56 | **v247control** | **0/56** | **11/56** (41 invalid_edit / 1 unsupported_op / 0 unparseable) |

Reading: as expected for the control arm — it was trained on
the v71-baseline-eligible data with **no** composition /
skill-tranche data, so it has v71's profile, only weaker:
strict 0/56 (same as v71) and semantic 11/56, below even v71's
18/56. The composition skill is entirely a product of the data
added from v98 onward; this arm is the clean negative control
for that claim. The 120-case composition holdout was not
sampled in this run (see header note), so no v247control
holdout number exists.

## 6. Skill-tranche dev sets (52 + 52)

Scoring exactly as `skill-tranche/BASELINES.md` (`score_confdev.py`,
`score_reqdev.py`, unmodified). Sampling via the same harness
(greedy, seed 1234, tml_v0, max_tokens 768).

### Conflict-order dev (gold 24 conflict / 28 none)

| Checkpoint | Envelope | Verdict acc | Full exact |
|---|---|---|---|
| v71 published | 52/52 | 31/52 (59.6%) | 10/52 (19.2%) |
| v98 candidate | 51/52 | 44/52 (84.6%) | 30/52 (57.7%) |
| v143 | 52/52 | 26/52 (50.0%) | 6/52 (11.5%) |
| v270 | 52/52 | 24/52 (46.2%) | 10/52 (19.2%) |
| **v247control** | 52/52 | **31/52 (59.6%)** | **16/52 (30.8%)** |

Failure classes — v247control: verdict_wrong 21, detail_wrong
15, clean 16. Confusion: TP 24, FN 0, FP 21, TN 7. Like every
prior checkpoint it never misses a true conflict (0 FN);
verdict accuracy ties v71 exactly (59.6%) with the same
over-flagging shape (21 of 28 no-conflict cases flagged; v71:
21, v270: 28, v98: 7), but where it flags correctly its detail
is more often exact — full exact 30.8% is second only to v98's
57.7% and above v71/v270 (19.2%) and v143 (11.5%).

### Requirements-reconciliation dev (gold delta 32 / no-op 8 / clarify 12)

| Checkpoint | Outcome-class acc | Full correctness |
|---|---|---|
| v71 published | 38/52 (73.1%) | 8/52 (15.4%) |
| v98 candidate | 43/52 (82.7%) | 20/52 (38.5%) |
| v143 | 49/52 (94.2%) | 10/52 (19.2%) |
| v270 | 35/52 (67.3%) | 8/52 (15.4%) |
| **v247control** | **35/52 (67.3%)** | **2/52 (3.8%)** |

Per gold class (v247control): delta 22/32 class → **0/32 full**
(apply_error 22, wrong_class 8, unparseable 2); no-op 1/8
class → 1/8 full (7 of 8 outputs unparseable); clarify 12/12
class → 1/12 full (clarify_wrong_detail 11).

Reading: outcome classification ties v270 as the weakest of
the five arms (67.3%), and full correctness is the worst of
any checkpoint (3.8% vs 15.4–38.5%). The delta class remains
0/32 fully correct for the same dialect reason as every prior
checkpoint (emitted edits cannot be applied in the required
string-path-with-`[key]` form; all 22 class-correct delta
outputs fail at apply). Clarify classification is perfect
(12/12) but its detail is wrong on 11 of 12 — it names the
right move and the wrong leaf. The no-op failure matches
v270's new failure mode (7 of 8 unparseable), not v71's clean
no-op answers.

## Honest reading

The control arm did its job as a control — it isolates what
the v71-baseline-eligible data alone buys, with the pinned
recipe, at this point in the project's history:

- **In-distribution and on NetConfEval translation, it is the
  best checkpoint yet**: bench214 205 (best of five), bench v1
  207 (best of five, the only perfect TE family), translation
  mean 0.990 / exact 94.7% (both above v71). A clean re-train
  of essentially the v71 recipe slightly *improves* on v71
  where the training data actually speaks.
- **Externally it is mixed, not dominant**: NetConfEval
  conflict recovers most of the v98–v270 collapse (mean 0.908,
  flag 0.957) but stays clearly below v71 (0.946 / 0.971);
  conflict-order verdict ties v71 (59.6%) with better full
  exact (30.8%); requirements full correctness is the worst
  recorded (3.8%); composition dev is at/below v71's floor
  (0 strict, 11 semantic) because the control data contains
  none of the skill-tranche material that taught v98+ that
  skill.
- **The published v71 checkpoint remains the recommended
  default.** v247control beats v71 on several suites but loses
  to it on NetConfEval conflict, composition semantic and
  requirements full correctness, so it does **not** CLEARLY
  beat v71 overall — under the standing rule there is no
  default-change call to put to Codex. v247control is
  published as an experimental checkpoint, as the control arm
  of the v247 blend pair; its blend sibling (queue run 2) is
  the arm designed to test whether the controlled-blend data
  restores the skill suites without giving back these gains.

## Files

This package: `download_final_adapter_resumable.py`,
`download_final_resumable.log`, `run_all_sampling.sh`,
`sampling_driver.log`, `adapter_final/` (on disk, not in git).
`tinker-bench/`: `gens_bench214_v247control.jsonl`,
`scores_bench214_v247control.json`, `gens_bench_v247control.jsonl`,
`scores_bench_v247control.json`,
`gens_nce_{trans,conf}_v247control.jsonl`,
`scores_nce_{trans,conf}_v247control.json`, run logs
`run_{bench214,benchfull,compdev,confdev,reqdev,nce_trans,nce_conf}_v247control.log`;
`sample_bench.py` gained the `v247control` arm entry (sampler
path above), settings untouched.
`skill-tranche/baselines/`: `gens_{confdev,reqdev}_v247control.jsonl`,
`scores_{confdev,reqdev}_v247control.jsonl`.
`skill-tranche/composition_dev/baselines/`:
`gens_compdev_v247control.jsonl`,
`scores_compdev_strict_v247control.json`,
`scores_compdev_semantic.json` (regenerated with the
v247control arm added; prior arms' aggregates verified
identical).
