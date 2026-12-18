# v371 natural-mixture — full pinned-protocol bench

Run 2026-12-18. Subject: queue run 3 (the final run) of the
post-v371 training queue (Avinash's direction, Dec 16, 2026,
chat + Muse Board #482) — the **natural-mixture v371** run:
the Step 0 corrected final corpus snapshot (239,132 records,
sha256
`d471afdca78afa7133d2c3c44d33f9edd699fa585239dbdbb32f75609aa0a1e7`,
chat file sha256
`e75ab6e3202fbf200d2259f9b24549bca40e70b41449a74089e42c71f8a4ce00`),
the v71/v270 recipe (no rebalancing, no added
skill-tranche/replay data). Evaluated head-to-head against the
published v71 checkpoint, the v98 candidate, the v143
candidate, the v270 candidate and both v247 blend-pair arms
under the **identical protocol** used for the prior evaluations
(greedy decoding, seed 1234, renderer `tml_v0`, prompt = the
record's `prompt` text as a single user message; max_tokens
768 for the bench / composition / skill-dev suites, 2560 for
NetConfEval step 1, the step-1 protocol of
`NETCONFEVAL_RESULTS.md`). All sampling on the Tinker **free
tier only**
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
  (sampler_weights/final), 105,472 records. Numbers from
  `tinker-candidate-v247-blend/BENCH_RESULTS.md`.
- **v371** — `tinker://b84b32c1-3caf-5473-b2bd-62a9674de0d7:train:0`
  (sampler_weights/final for sampling; the export loader accepts
  only `weights/` paths, so the adapter download used
  `weights/final` — the same checkpoint). The supervisor resumed
  the run several times; `b84b32c1` is the final session per
  `tinker-v371/tinker-v371-logs/checkpoints.jsonl`.
  Recipe (from the run's own `config.json`): LoRA r32 / alpha
  32, batch 32, LR 5.4e-4 linear, max_length 4096, 1 epoch =
  7,472 steps, train NLL 3.5155 (step 0) → 0.0005 (final
  recorded step 7471; a single-step value), 51,755,641
  cumulative trained tokens.

## Adapter download + verification

Downloaded 2026-12-18 via the v270-proven resumable exporter
(`download_final_adapter_resumable.py` in this package: cookbook
export flow, curl resume mode, temporary export deleted
afterwards) into `adapter_final/` (weights live on disk/HF, not
in git — `*.safetensors` is gitignored):

- `adapter_model.safetensors` — 1,484,522,693 bytes, sha256
  `123cb2f07e77fbeb19588a708abeb6776b7ecba664b67823c040bec2e09b4806`.
  The encrypted export's byte count matched the signed URL's
  Content-Length exactly (1,484,885,355 bytes for the `.age`
  file) before decryption. The safetensors parses cleanly: 434
  tensors, all float32, 217 lora_A + 217 lora_B pairs — the
  v71/v98/v143/v270/v247 structure exactly.
- `adapter_config.json` — 934 bytes, sha256
  `7c4821f8f443de1d52d092093c5bdb57bafcfe431bd83b0c28b51852283a86bd`
  (byte-identical to the v98/v143/v270/v247 candidates'
  config): PEFT LORA, r 32, lora_alpha 32, target_modules
  all-linear, task CAUSAL_LM.

## Headline head-to-head

| Suite | v71 published | v98 candidate | v143 | v270 | v247control | v247blend | **v371** |
|---|---|---|---|---|---|---|---|
| bench214 (214) | 203 (94.9%) | 203 (94.9%) | 204 (95.3%) | 203 (94.9%) | **205 (95.8%)** | 202 (94.4%) | 202 (94.4%) |
| bench v1 full (217) | 206 (94.9%) | — | 206 (94.9%) | 205 (94.5%) | **207 (95.4%)** | 205 (94.5%) | 205 (94.5%) |
| NetConfEval translation mean (1,665) | 0.982 | 0.963 | 0.912 | 0.960 | **0.990** | 0.960 | 0.893 |
| NetConfEval conflict mean (1,680) | **0.946** | 0.707 | 0.705 | 0.347 | 0.908 | 0.212 | 0.588 |
| NetConfEval conflict flag acc | **0.971** | 0.704 | 0.656 | 0.344 | 0.957 | 0.201 | 0.509 |
| Composition holdout strict (120) | 0 | **120** | **120** | not run | not run | not run | not run (see header) |
| Composition holdout semantic (120) | 40 | **120** | **120** | not run | not run | not run | not run (see header) |
| Composition dev strict (56) | 0 | **56** | **56** | **56** | 0 | 16 | **56** |
| Composition dev semantic (56) | 18 | **56** | **56** | **56** | 11 | 26 | **56** |
| Conflict-order dev verdict (52) | 59.6% | **84.6%** | 50.0% | 46.2% | 59.6% | 69.2% | 46.2% |
| Conflict-order dev full exact (52) | 19.2% | **57.7%** | 11.5% | 19.2% | 30.8% | 48.1% | 23.1% |
| Requirements dev class acc (52) | 73.1% | 82.7% | **94.2%** | 67.3% | 67.3% | 32.7% | 44.2% |
| Requirements dev full (52) | 15.4% | **38.5%** | 19.2% | 15.4% | 3.8% | 0.0% | 15.4% |

## 1. bench214 (bench v1 minus B-IV-043/044/046)

Scorer `score_bench.py` unmodified; generations
`gens_bench214_v371.jsonl`, scores `scores_bench214_v371.json`.

| Arm | Overall | PM (34) | IV (70) | SR (40) | TE (42) | RS (28) |
|---|---|---|---|---|---|---|
| published (v71) | 203 (94.9%) | 32 | 62 | 40 | 41 | 28 |
| candidate (v98) | 203 (94.9%) | 32 | 62 | 40 | 41 | 28 |
| v143 | 204 (95.3%) | 30 | 65 | 40 | 41 | 28 |
| v270 | 203 (94.9%) | 31 | 63 | 40 | 41 | 28 |
| v247control | **205 (95.8%)** | 32 | 63 | 40 | **42** | 28 |
| v247blend | 202 (94.4%) | 32 | 63 | 40 | 39 | 28 |
| **v371** | 202 (94.4%) | 31 | **65** | 40 | 38 | 28 |

Splits: benchmark-only 198/206 = 96.1% (prior arms 198–200/206),
held-out-only 4/8 = 50.0% (same as most prior arms; v247control
5/8). IV invalid-node naming (n=31): 18 hits — ties v143 /
v247blend for the best of any arm. Generation health: 214/214
clean stops, mean 116.6 output tokens, max 563, none at the
768 cap.

Per-item churn: vs v71, v371 gains B-IV-015, B-IV-028,
B-IV-031, B-IV-047 and loses B-IV-045, B-PM-006, B-TE-N03,
B-TE-N06, B-TE-N09; vs v270 it gains B-IV-031, B-IV-062,
B-PM-032 and loses B-PM-006 plus the same three TE items. The
distinctive loss is typed-edit: TE 38/42 is the worst typed-edit
score of any checkpoint, and the three losses are all
selector-negative items (B-TE-N03/N06/N09) that every prior arm
except v247blend on other items passes in some combination —
no prior arm fails three TE items. Six items fail in all seven
arms (B-IV-032, B-IV-067, B-PM-030, YL-HO-01/02/04).

Determinism check: v371's bench214 generations are
byte-identical to its bench v1 generations on all 214 shared
items — the head-to-head rests on stable numbers, same as the
prior arms' check.

## 2. bench v1 full (217)

Generations `gens_bench_v371.jsonl`, scores
`scores_bench_v371.json`.

| Arm | Overall | PM (34) | IV (73) | SR (40) | TE (42) | RS (28) |
|---|---|---|---|---|---|---|
| published (v71) | 206 (94.9%) | 32 | 65 | 40 | 41 | 28 |
| v143 | 206 (94.9%) | 30 | 67 | 40 | 41 | 28 |
| v270 | 205 (94.5%) | 31 | 65 | 40 | 41 | 28 |
| v247control | **207 (95.4%)** | 32 | 65 | 40 | **42** | 28 |
| v247blend | 205 (94.5%) | 32 | 66 | 40 | 39 | 28 |
| **v371** | 205 (94.5%) | 31 | 68 | 40 | 38 | 28 |

Ties v270 and v247blend at the top line, one below the
v71/v143 tie and two below v247control. The family profile
sharpens the bench214 story: IV 68/73 is the best
instance-validity score of any checkpoint, but TE 38/42 is
again the worst recorded — the natural mixture at full scale
traded typed-edit selector discipline for validity breadth.
Splits: benchmark-only 201/209 = 96.2%, held-out-only 4/8 =
50.0%. IV invalid-node naming (n=33): 20 hits — ties
v247blend for the best of any arm. Health: 217/217 clean
stops, mean 115.7 tokens, max 563.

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
| v247blend | 0.960 | 0.776 | 1,416 (85.1%) | 14 | 33 |
| **v371** | 0.893 | 0.625 | 918 (55.1%) | 38 | **4,052** |

Generation health: 1,650/1,665 clean stops, mean 255.9 output
tokens, 15 at the 2,560 cap, 0 empty (published: 1,655 clean,
232.9 mean, 10 at cap; v247control: 1,655 clean, 228.1 mean,
10 at cap). 38 outputs leak raw chat-template markers.

Reading: the worst translation result of any checkpoint — and
below the untuned base model's recorded 0.909 mean. Every
aggregate is at or near the field's floor: mean 0.893 (prior
worst v143's 0.912), micro 0.625 (prior worst 0.732), format
errors 38 (prior worst 20), and spurious entries 4,052 — more
than six times the previous maximum (v270's 640) and over a
hundred times v247blend's 33. Exact-match (55.1%) recovers
only slightly from v270's 50.9% floor. This is not a format
collapse of the conflict kind; the specs are usually parseable
but carry a large volume of entries the gold spec does not
contain, and per-entry content quality is the lowest recorded.

## 4. NetConfEval conflict — FULL SET (n = 1,680)

Scorer `score_netconfeval.py` unmodified; max_tokens 2560.

| Arm | Mean acc | Micro acc | Exact-match | Format errors | Flag accuracy |
|---|---|---|---|---|---|
| published | **0.946** | **0.671** | **1,457 (86.7%)** | 27 | **0.971** (TP 820, TN 811, FP 0, FN 35) |
| candidate | 0.707 | 0.573 | 958 (57.0%) | 422 | 0.704 (TP 371, TN 812, FP 0, FN 484) |
| v143 | 0.705 | 0.624 | 866 (51.5%) | 352 | 0.656 (TP 307, TN 795, FP 0, FN 548) |
| v270 | 0.347 | 0.329 | 201 (12.0%) | 1,080 | 0.344 (TP 63, TN 514, FP 0, FN 792) |
| v247control | 0.908 | 0.660 | 1,156 (68.8%) | 34 | 0.957 (TP 793, TN 815, FP 0, FN 62) |
| v247blend | 0.212 | 0.076 | 332 (19.8%) | 1,318 | 0.201 (TP 2, TN 336, FP 0, FN 853) |
| **v371** | 0.588 | 0.495 | 349 (20.8%) | 587 | 0.509 (TP 153, TN 702, FP 0, FN 702) |

Generation health: 1,656/1,680 clean stops, mean 230.7 tokens,
24 at cap, 0 empty generations.

Reading: a partial recovery from the v270 / v247blend
collapses, still far below the v98/v143 plateau and nowhere
near v71 or v247control. The required
`{"conflict": …, "spec": …}` envelope is dropped on 587 of
1,680 outputs (34.9%), 464 of them on true-conflict items.
The dominant bare-verdict opener is new: `Valid.` ×327 among
the format errors, followed by the instance-validity dialect
(`Invalid — the two statements contradict …` ×39 and kin),
8 `No conflict.` outputs, and 42 outputs in total that leak
raw chat-template markers (`<|message_model|><|content_text|>{`
×24, `<|content_model_end_sampling|>` ×18 as first lines).
Detection where the envelope is present stays perfectly
conservative (FP 0, like every prior arm), but only 153 of
855 true conflicts are surfaced in readable form (FN 702).
Mean 0.588 and flag 0.509 sit between the collapses and the
plateau — the envelope failure is halved, not fixed.

## 5. Composition — dev set (56); holdout not run

Strict grade = the bench's `grade_te` via `score_compdev_strict.py`;
semantic grade = state application with the project's
deterministic applier (`score_compdev_semantic.py`; all seven
arms regenerated in one pass — prior arms' aggregates verified
identical to their recorded values: full 18, candidate 56,
v143 56, v270 56, v247control 11, v247blend 26).

| Set | Arm | Strict | Semantic (intended + preserved) |
|---|---|---|---|
| dev 56 | published | 0/56 | 18/56 |
| dev 56 | candidate | 56/56 | 56/56 |
| dev 56 | v143 | 56/56 | 56/56 |
| dev 56 | v270 | 56/56 | 56/56 |
| dev 56 | v247control | 0/56 | 11/56 |
| dev 56 | v247blend | 16/56 | 26/56 |
| dev 56 | **v371** | **56/56** | **56/56** (0 unparseable / 0 unsupported_op / 0 invalid_edit) |

Reading: the composition skill is fully retained at ceiling
on the dev set — v371 matches the candidate, v143 and v270
exactly, and (like v270, the other natural-mixture run) stands
in complete contrast to the blend pair (0/11 and 16/26). The
120-case composition holdout was not sampled in this run (see
header note), so no v371 holdout number exists; the dev ceiling
is consistent with the v98/v143 holdout results, but
consistency is not a measurement and none is claimed.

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
| v247blend | 52/52 | 36/52 (69.2%) | 25/52 (48.1%) |
| **v371** | 52/52 | **24/52 (46.2%)** | **12/52 (23.1%)** |

Failure classes — v371: verdict_wrong 28, detail_wrong 12,
clean 12. Confusion: TP 24, FN 0, **FP 28**, TN 0. Like every
prior checkpoint v371 never misses a true conflict (0 FN);
like v270 it flags **all 28** no-conflict cases — total
over-flagging again. Verdict accuracy (46.2%) ties v270 as the
worst of the seven arms; full exact (23.1%) is slightly above
v71/v270/v143 because every true-conflict case it flags
carries correct detail in 12 of 24.

### Requirements-reconciliation dev (gold delta 32 / no-op 8 / clarify 12)

| Checkpoint | Outcome-class acc | Full correctness |
|---|---|---|
| v71 published | 38/52 (73.1%) | 8/52 (15.4%) |
| v98 candidate | 43/52 (82.7%) | 20/52 (38.5%) |
| v143 | **49/52 (94.2%)** | 10/52 (19.2%) |
| v270 | 35/52 (67.3%) | 8/52 (15.4%) |
| v247control | 35/52 (67.3%) | 2/52 (3.8%) |
| v247blend | 17/52 (32.7%) | 0/52 (0.0%) |
| **v371** | **23/52 (44.2%)** | **8/52 (15.4%)** |

Per gold class (v371): delta 15/32 class → **0/32 full**
(apply_error 15, wrong_class 17); no-op 8/8 class → 8/8 full
(all 8 clean); clarify 0/12 class → 0/12 full (wrong_class
10, unparseable 2).

Reading: outcome classification (44.2%) is the second-worst
recorded, above only v247blend's 32.7% — v143's best-in-class
classification gain stays entirely given back. The profile is
lopsided in a new way: the no-op class is perfect (8/8 class
and full — v270 broke exactly this class, with 7 of 8
unparseable), while the clarify class is completely missed
(0/12 — every clarify case is called something else). The
delta class remains 0/32 fully correct for the same dialect
reason as every prior checkpoint (emitted edits cannot be
applied in the required string-path-with-`[key]` form).

## Honest reading

The final and largest natural-mixture run confirms the v270
pattern at greater scale, with sharper extremes in both
directions:

- **In-distribution, it holds breadth records and the worst
  typed-edit score at once**: bench214 202 (ties v247blend as
  the lowest of the seven arms), bench v1 205 (ties
  v270/v247blend), IV the best of any checkpoint (65/70
  bench214, 68/73 bench v1) with best-tying node-naming
  (18/31, 20/33) — but TE 38/42, the first arm to fail three
  selector-negative items. Composition dev is at ceiling
  (56/56 strict and semantic), exactly matching the other
  natural-mixture run (v270) and the v98/v143 candidates.
- **Externally, translation is the worst result yet**:
  NetConfEval translation mean 0.893 — below every prior
  checkpoint and below the untuned base (0.909) — with the
  most spurious entries by a factor of six (4,052). Conflict
  partially recovers from the v270/blend collapses (mean
  0.588, flag 0.509) but remains far below v71 (0.946/0.971),
  with a new dominant bare-verdict mode (`Valid.` ×327) and
  42 outputs leaking raw chat-template markers.
- **The skill dev sets stay weak**: conflict-order verdict
  ties the worst recorded (46.2%, total over-flagging 28/28
  FP again) and requirements classification is second-worst
  (44.2%, clarify 0/12), partly offset by a perfect no-op
  class (8/8) and a mid-field requirements full score
  (15.4%, tying v71/v270).
- **The published v71 checkpoint remains the recommended
  default.** v371 beats v71 only on composition dev and
  conflict-order full exact, and loses to it — sometimes
  badly — on bench214, bench v1, both NetConfEval suites and
  requirements classification. It does **not** CLEARLY beat
  v71 overall, so under the standing rule there is no
  default-change call to put to Codex. v371 is published as
  an experimental checkpoint, the final run of the post-v371
  queue; the queue's joint lesson is that scaling the natural
  mixture to the full 239,132-record corpus kept in-distribution
  breadth and the composition skill, and made the external
  NetConfEval profile and the conflict/requirements calibration
  worse, not better — scale alone is not the fix, and neither
  blend arm changed that conclusion.

## Files

This package: `download_final_adapter_resumable.py`,
`download_final_resumable.log`, `run_all_sampling.sh`,
`sampling_driver.log`, `adapter_final/` (on disk, not in git).
`tinker-bench/`: `gens_bench214_v371.jsonl`,
`scores_bench214_v371.json`, `gens_bench_v371.jsonl`,
`scores_bench_v371.json`, `gens_nce_{trans,conf}_v371.jsonl`,
`scores_nce_{trans,conf}_v371.json`, run logs
`run_{bench214,benchfull,compdev,confdev,reqdev,nce_trans,nce_conf}_v371.log`;
`sample_bench.py` gained the `v371` arm entry (sampler path
above), settings untouched.
`skill-tranche/baselines/`: `gens_{confdev,reqdev}_v371.jsonl`,
`scores_{confdev,reqdev}_v371.jsonl`.
`skill-tranche/composition_dev/baselines/`:
`gens_compdev_v371.jsonl`, `scores_compdev_strict_v371.json`,
`scores_compdev_semantic.json` (regenerated with the v371 arm
added; prior arms' aggregates verified identical).
