# v247 blend arm B (blend) — full pinned-protocol bench

Run 2026-12-17. Subject: queue run 2 of the post-v371 training
queue (Avinash's direction, Dec 16, 2026, chat + Muse Board
#482) — the **blend arm** of the v247 controlled-blend pair:
the controlled-blend data (105,472 records, sha256
`0b793bc9fddced025e3238aeb6c031d5d0f9f354db7cd7f36b0691d8dd0ea36e`,
chat file sha256
`0e1cb9f76c1d76fb8288fa2b1ff85595d8ce9eda3dd016cc938f8aa07aad1823`),
recipe pinned in `RUN_MANIFESTS_V247.json` (arm: blend, name
v247-controlled-blend). Evaluated head-to-head against the
published v71 checkpoint, the v98 candidate, the v143 candidate,
the v270 candidate and the v247-control arm under the
**identical protocol** used for the prior evaluations (greedy
decoding, seed 1234, renderer `tml_v0`, prompt = the record's
`prompt` text as a single user message; max_tokens 768 for the
bench / composition / skill-dev suites, 2560 for NetConfEval
step 1, the step-1 protocol of `NETCONFEVAL_RESULTS.md`). All
sampling on the Tinker **free tier only**
(`thinkingmachines/Inkling-2-Mini:peft:65536:free` and its LoRA
sampler checkpoint); the sampler aborts on any payment/billing
error and none occurred. **Spend: $0** — the $10 balance was
never touched. Reserved skill holdouts (52 + 52) were **not**
read, and the composition holdout (120) was **not** sampled —
only the pinned dev sets and the already-established
comparison sets were sampled.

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
  (sampler_weights/final), 105,399 records. Numbers from
  `tinker-candidate-v247-control/BENCH_RESULTS.md`.
- **v247blend** — `tinker://722ff824-e503-5d1b-af86-8ca73dadb273:train:0`
  (sampler_weights/final for sampling; the export loader accepts
  only `weights/` paths, so the adapter download used
  `weights/final` — the same checkpoint). The supervisor resumed
  the run several times; `722ff824` is the final session per
  `tinker-blend-v247-blend/tinker-blend-v247-blend-logs/checkpoints.jsonl`.
  Recipe (from the run's own `config.json`): LoRA r32 / alpha
  32, batch 32, LR 5.4e-4 linear, max_length 4096, 1 epoch =
  3,296 steps, train NLL 4.4875 (step 0) → 0.0395 (final step),
  17,907,733 cumulative trained tokens.

## Adapter download + verification

Downloaded 2026-12-17 via the v270-proven resumable exporter
(`download_final_adapter_resumable.py` in this package: cookbook
export flow, curl resume mode, temporary export deleted
afterwards) into `adapter_final/` (weights live on disk/HF, not
in git — `*.safetensors` is gitignored):

- `adapter_model.safetensors` — 1,484,522,693 bytes, sha256
  `8d8aac7a05b05e3c426c88aaa8213226e441e4843aac2c9bffcc82cdbcf73b37`.
  The encrypted export's byte count matched the signed URL's
  Content-Length exactly (1,484,885,405 bytes for the `.age`
  file) before decryption. The safetensors parses cleanly: 434
  tensors, all float32, 217 lora_A + 217 lora_B pairs — the
  v71/v98/v143/v270/v247control structure exactly.
- `adapter_config.json` — 934 bytes, sha256
  `7c4821f8f443de1d52d092093c5bdb57bafcfe431bd83b0c28b51852283a86bd`
  (byte-identical to the v98/v143/v270/v247control candidates'
  config): PEFT LORA, r 32, lora_alpha 32, target_modules
  all-linear, task CAUSAL_LM.

## Headline head-to-head

| Suite | v71 published | v98 candidate | v143 | v270 | v247control | **v247blend** |
|---|---|---|---|---|---|---|
| bench214 (214) | 203 (94.9%) | 203 (94.9%) | 204 (95.3%) | 203 (94.9%) | **205 (95.8%)** | 202 (94.4%) |
| bench v1 full (217) | 206 (94.9%) | — | 206 (94.9%) | 205 (94.5%) | **207 (95.4%)** | 205 (94.5%) |
| NetConfEval translation mean (1,665) | 0.982 | 0.963 | 0.912 | 0.960 | **0.990** | 0.960 |
| NetConfEval conflict mean (1,680) | **0.946** | 0.707 | 0.705 | 0.347 | 0.908 | 0.212 |
| NetConfEval conflict flag acc | **0.971** | 0.704 | 0.656 | 0.344 | 0.957 | 0.201 |
| Composition holdout strict (120) | 0 | **120** | **120** | not run | not run | not run (see header) |
| Composition holdout semantic (120) | 40 | **120** | **120** | not run | not run | not run (see header) |
| Composition dev strict (56) | 0 | **56** | **56** | **56** | 0 | 16 |
| Composition dev semantic (56) | 18 | **56** | **56** | **56** | 11 | 26 |
| Conflict-order dev verdict (52) | 59.6% | **84.6%** | 50.0% | 46.2% | 59.6% | 69.2% |
| Conflict-order dev full exact (52) | 19.2% | **57.7%** | 11.5% | 19.2% | 30.8% | 48.1% |
| Requirements dev class acc (52) | 73.1% | 82.7% | **94.2%** | 67.3% | 67.3% | 32.7% |
| Requirements dev full (52) | 15.4% | **38.5%** | 19.2% | 15.4% | 3.8% | 0.0% |

## 1. bench214 (bench v1 minus B-IV-043/044/046)

Scorer `score_bench.py` unmodified; generations
`gens_bench214_v247blend.jsonl`, scores
`scores_bench214_v247blend.json`.

| Arm | Overall | PM (34) | IV (70) | SR (40) | TE (42) | RS (28) |
|---|---|---|---|---|---|---|
| published (v71) | 203 (94.9%) | 32 | 62 | 40 | 41 | 28 |
| candidate (v98) | 203 (94.9%) | 32 | 62 | 40 | 41 | 28 |
| v143 | 204 (95.3%) | 30 | 65 | 40 | 41 | 28 |
| v270 | 203 (94.9%) | 31 | 63 | 40 | 41 | 28 |
| v247control | **205 (95.8%)** | 32 | 63 | 40 | **42** | 28 |
| **v247blend** | 202 (94.4%) | 32 | 63 | 40 | 39 | 28 |

Splits: benchmark-only 198/206 = 96.1% (prior arms 199–200/206),
held-out-only 4/8 = 50.0% (same as most prior arms; v247control
5/8). IV invalid-node naming (n=31): 18 hits — the best of any
arm (published 15, candidate 16, v143 18, v270 16, v247control
16; ties v143). Generation health: 214/214 clean stops, mean
116.8 output tokens, max 563, none at the 768 cap.

Per-item churn: vs v71, v247blend gains B-IV-015, B-IV-028,
B-IV-031 and loses B-IV-010, B-IV-061, B-TE-N01, B-TE-N04; vs
v247control it gains B-IV-031, B-IV-062 and loses B-IV-010,
B-IV-061, B-TE-N01, B-TE-N04, YL-HO-06. The distinctive loss is
the typed-edit pair: B-TE-N01 and B-TE-N04 are selector-negative
items every prior arm passes — v247blend is the only checkpoint
to fail any TE item beyond the shared set, dropping the family
to 39/42 where every prior arm scores 41–42. Six items fail in
all six arms (B-IV-032, B-IV-067, B-PM-030, YL-HO-01/02/04).

Determinism check: v247blend's bench214 generations are
byte-identical to its bench v1 generations on all 214 shared
items — the head-to-head rests on stable numbers, same as the
prior arms' check.

## 2. bench v1 full (217)

Generations `gens_bench_v247blend.jsonl`, scores
`scores_bench_v247blend.json`.

| Arm | Overall | PM (34) | IV (73) | SR (40) | TE (42) | RS (28) |
|---|---|---|---|---|---|---|
| published (v71) | 206 (94.9%) | 32 | 65 | 40 | 41 | 28 |
| v143 | 206 (94.9%) | 30 | 67 | 40 | 41 | 28 |
| v270 | 205 (94.5%) | 31 | 65 | 40 | 41 | 28 |
| v247control | **207 (95.4%)** | 32 | 65 | 40 | **42** | 28 |
| **v247blend** | 205 (94.5%) | 32 | 66 | 40 | 39 | 28 |

Ties v270 at the top line, one below the v71/v143 tie and two
below its own control sibling. The family profile is the same
story as bench214: IV 66 is second only to v143's 67, but TE
39/42 is the worst typed-edit score of any checkpoint — the
blend data cost the model the selector-negative discipline the
other arms keep. Splits: benchmark-only 201/209 = 96.2%,
held-out-only 4/8 = 50.0%. IV invalid-node naming (n=33): 20
hits — the best of any arm (v71: 17, v143: 19, v270: 17,
v247control: 17). Health: 217/217 clean stops, mean 115.9
tokens, max 563.

## 3. NetConfEval translation — FULL SET (n = 1,665)

Scorer `score_netconfeval.py` unmodified; inputs
`nce_trans_input.jsonl`, source
`benchmarks/netconfeval/step_1_spec_translation.jsonl`;
max_tokens 2560.

| Arm | Mean acc | Micro acc | Exact-match | Format errors | Spurious entries |
|---|---|---|---|---|---|
| published | 0.982 | **0.823** | **1,568 (94.2%)** | 10 | 182 |
| candidate | 0.963 | 0.732 | 1,453 (87.3%) | 20 | 34 |
| v143 | 0.912 | 0.785 | 1,265 (76.0%) | 13 | 487 |
| v270 | 0.960 | 0.781 | 847 (50.9%) | 15 | 640 |
| v247control | **0.990** | **0.835** | **1,576 (94.7%)** | 10 | 57 |
| **v247blend** | 0.960 | 0.776 | 1,416 (85.1%) | 14 | **33** |

Generation health: 1,656/1,665 clean stops, mean 229.2 output
tokens, 9 at the 2,560 cap, 0 empty (published: 1,655 clean,
232.9 mean, 10 at cap; v247control: 1,655 clean, 228.1 mean,
10 at cap).

Reading: a mid-field result. Mean accuracy 0.960 ties v270 and
sits just below the candidate (0.963), below the published
model (0.982) and well below its control sibling (0.990). The
profile is the inverse of v270's: exact-match recovers to
85.1% (second only to v71/v247control) and spurious entries
are the fewest of any arm (33), but per-entry content quality
(micro 0.776, 12,331 successful entries of 15,898) is only at
the v143/v270 level — the specs it emits are disciplined in
form yet more often incomplete in content than v71's or the
control's.

## 4. NetConfEval conflict — FULL SET (n = 1,680)

Scorer `score_netconfeval.py` unmodified; max_tokens 2560.

| Arm | Mean acc | Micro acc | Exact-match | Format errors | Flag accuracy |
|---|---|---|---|---|---|
| published | **0.946** | **0.671** | **1,457 (86.7%)** | 27 | **0.971** (TP 820, TN 811, FP 0, FN 35) |
| candidate | 0.707 | 0.573 | 958 (57.0%) | 422 | 0.704 (TP 371, TN 812, FP 0, FN 484) |
| v143 | 0.705 | 0.624 | 866 (51.5%) | 352 | 0.656 (TP 307, TN 795, FP 0, FN 548) |
| v270 | 0.347 | 0.329 | 201 (12.0%) | 1,080 | 0.344 (TP 63, TN 514, FP 0, FN 792) |
| v247control | 0.908 | 0.660 | 1,156 (68.8%) | 34 | 0.957 (TP 793, TN 815, FP 0, FN 62) |
| **v247blend** | 0.212 | 0.076 | 332 (19.8%) | **1,318** | 0.201 (TP 2, TN 336, FP 0, FN 853) |

Generation health: 1,680/1,680 clean stops, mean 35.0 tokens,
0 at cap, 0 empty generations — the outputs are short because
most are bare verdicts, not specs.

Reading: the worst NetConfEval conflict result of any
checkpoint — worse even than v270's collapse. The required
`{"conflict": …, "spec": …}` envelope is dropped on 1,318 of
1,680 outputs (78.5%), 848 of them on true-conflict items.
Top bare-verdict openers: `No conflict.` ×704, `Conflict:
true.` ×456, `Yes.` ×71, `Conflict.` ×69. Where the envelope
is present, detection remains perfectly conservative (FP 0,
like every prior arm), but only 2 of 855 true conflicts are
surfaced in readable form (TP 2, FN 853) — the blend arm
answers this suite in the in-house verdict dialect almost
everywhere. Mean accuracy 0.212 and flag accuracy 0.201 are
roughly three-fifths of v270's already-collapsed numbers. The
controlled blend did not merely fail to protect the envelope;
on this suite it is the most destructive mixture yet.

## 5. Composition — dev set (56); holdout not run

Strict grade = the bench's `grade_te` via `score_compdev_strict.py`;
semantic grade = state application with the project's
deterministic applier (`score_compdev_semantic.py`; all six
arms regenerated in one pass — prior arms' aggregates verified
identical to their recorded values: full 18, candidate 56,
v143 56, v270 56, v247control 11).

| Set | Arm | Strict | Semantic (intended + preserved) |
|---|---|---|---|
| dev 56 | published | 0/56 | 18/56 |
| dev 56 | candidate | 56/56 | 56/56 |
| dev 56 | v143 | 56/56 | 56/56 |
| dev 56 | v270 | 56/56 | 56/56 |
| dev 56 | v247control | 0/56 | 11/56 |
| dev 56 | **v247blend** | **16/56** | **26/56** (29 invalid_edit / 1 unsupported_op / 0 unparseable) |

Reading: the blend data partially restores the composition
skill its control sibling lacks — strict 16/56 and semantic
26/56, both above v71 (0 / 18) and v247control (0 / 11) — but
it reaches less than half of the v98/v143/v270 ceiling
(56/56 on both grades). The blend's composition material is
present but diluted: most failures are invalid edits (29),
not unparseable output. The 120-case composition holdout was
not sampled in this run (see header note), so no v247blend
holdout number exists.

## 6. Skill-tranche dev sets (52 + 52)

Scoring exactly as `skill-tranche/BASELINES.md` (`score_confdev.py`,
`score_reqdev.py`, unmodified). Sampling via the same harness
(greedy, seed 1234, tml_v0, max_tokens 768).

### Conflict-order dev (gold 24 conflict / 28 none)

| Checkpoint | Envelope | Verdict acc | Full exact |
|---|---|---|---|
| v71 published | 52/52 | 31/52 (59.6%) | 10/52 (19.2%) |
| v98 candidate | 51/52 | **44/52 (84.6%)** | **30/52 (57.7%)** |
| v143 | 52/52 | 26/52 (50.0%) | 6/52 (11.5%) |
| v270 | 52/52 | 24/52 (46.2%) | 10/52 (19.2%) |
| v247control | 52/52 | 31/52 (59.6%) | 16/52 (30.8%) |
| **v247blend** | 52/52 | **36/52 (69.2%)** | **25/52 (48.1%)** |

Failure classes — v247blend: verdict_wrong 16, detail_wrong
11, clean 25. Confusion: TP 24, FN 0, FP 16, TN 12. Like every
prior checkpoint it never misses a true conflict (0 FN), and
its over-flagging is the mildest since v98 (16 of 28
no-conflict cases flagged; v71/v247control: 21, v270: 28).
Verdict accuracy 69.2% is second only to v98 (84.6%), and full
exact 48.1% is likewise second only to v98 (57.7%) — on this
dev set the blend is the strongest arm since the candidate.

### Requirements-reconciliation dev (gold delta 32 / no-op 8 / clarify 12)

| Checkpoint | Outcome-class acc | Full correctness |
|---|---|---|
| v71 published | 38/52 (73.1%) | 8/52 (15.4%) |
| v98 candidate | 43/52 (82.7%) | 20/52 (38.5%) |
| v143 | **49/52 (94.2%)** | 10/52 (19.2%) |
| v270 | 35/52 (67.3%) | 8/52 (15.4%) |
| v247control | 35/52 (67.3%) | 2/52 (3.8%) |
| **v247blend** | **17/52 (32.7%)** | **0/52 (0.0%)** |

Per gold class (v247blend): delta 17/32 class → **0/32 full**
(apply_error 17, unparseable 15); no-op 0/8 class → 0/8 full
(8 of 8 outputs unparseable); clarify 0/12 class → 0/12 full
(12 of 12 outputs unparseable).

Reading: the worst requirements result of any checkpoint, by
a wide margin. Outcome classification falls to 32.7% — half
the previous worst (67.3%) — and full correctness is 0/52,
the first zero recorded. The dominant failure is new in kind:
35 of 52 outputs are unparseable, most of them the bare word
`delta` with no JSON at all — the model names the outcome
class and stops, for every no-op and clarify case and half
the delta cases. The 17 delta outputs that do carry edits all
fail at apply, the same dialect wall every prior checkpoint
hits. Where the blend helped conflict-order, it destroyed
requirements-reconciliation: the two skill suites moved in
opposite directions under the same mixture.

## Honest reading

The blend arm was built to test whether the controlled-blend
data restores the skill suites its control sibling lacks
without giving back the control's in-distribution and
translation gains. It does neither cleanly — it trades:

- **In-distribution, it gives the control's gains back**:
  bench214 202 (the lowest of the six arms; control 205, every
  other arm 203–204), bench v1 205 (ties v270; control 207),
  and the first typed-edit regression any checkpoint has shown
  (TE 39/42, failing both selector-negative items every prior
  arm passes). Its IV node-naming is the best recorded (18/31
  bench214, 20/33 bench v1) — a real but narrow bright spot.
- **On the skill suites it splits**: composition dev partially
  recovers (16 strict / 26 semantic vs the control's 0 / 11,
  still far below the v98+ ceiling of 56 / 56) and
  conflict-order dev is the best since v98 (verdict 69.2%,
  full exact 48.1%) — but requirements dev collapses to the
  worst recorded (class 32.7%, full 0/52, the new bare-`delta`
  failure mode).
- **Externally, NetConfEval conflict is the worst result of
  any checkpoint** (mean 0.212, flag 0.201, 78.5% format
  errors — beyond v270's collapse), while translation is
  mid-field (mean 0.960, exact 85.1%, fewest spurious entries
  at 33) and clearly below both v71 (0.982) and the control
  (0.990).
- **The published v71 checkpoint remains the recommended
  default.** v247blend beats v71 only on conflict-order dev
  and IV node-naming, and loses to it — sometimes badly — on
  bench214, bench v1, both NetConfEval suites, composition
  semantic and requirements. It does **not** CLEARLY beat v71
  overall, so under the standing rule there is no
  default-change call to put to Codex. v247blend is published
  as an experimental checkpoint, as the blend arm of the v247
  blend pair; the pair's joint lesson is that neither the
  v71-eligible data alone (control) nor this controlled blend
  reproduces v71's external profile, and the blend's skill
  gains come at the price of the worst requirements and
  NetConfEval-conflict failures yet recorded. The natural-
  mixture v371 run (queue run 3) is the remaining test.

## Files

This package: `download_final_adapter_resumable.py`,
`download_final_resumable.log`, `run_all_sampling.sh`,
`sampling_driver.log`, `adapter_final/` (on disk, not in git).
`tinker-bench/`: `gens_bench214_v247blend.jsonl`,
`scores_bench214_v247blend.json`, `gens_bench_v247blend.jsonl`,
`scores_bench_v247blend.json`,
`gens_nce_{trans,conf}_v247blend.jsonl`,
`scores_nce_{trans,conf}_v247blend.json`, run logs
`run_{bench214,benchfull,compdev,confdev,reqdev,nce_trans,nce_conf}_v247blend.log`;
`sample_bench.py` gained the `v247blend` arm entry (sampler
path above), settings untouched.
`skill-tranche/baselines/`: `gens_{confdev,reqdev}_v247blend.jsonl`,
`scores_{confdev,reqdev}_v247blend.jsonl`.
`skill-tranche/composition_dev/baselines/`:
`gens_compdev_v247blend.jsonl`,
`scores_compdev_strict_v247blend.json`,
`scores_compdev_semantic.json` (regenerated with the
v247blend arm added; prior arms' aggregates verified
identical).
