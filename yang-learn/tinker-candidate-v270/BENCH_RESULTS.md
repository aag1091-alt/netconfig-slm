# v270 full-corpus candidate — full pinned-protocol bench

Run 2026-12-14. Subject: the v270 full-corpus run's final
checkpoint, evaluated head-to-head against the published v71
checkpoint, the v98 candidate, and the v143 candidate under the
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
read, and the composition holdout (120) was **not** sampled in
this run — only the pinned dev sets and the already-established
comparison sets were sampled. (The v143 round did sample the
composition holdout under the then-standard protocol; its
numbers are quoted below for context, with no v270 counterpart.)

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
  (sampler_weights/final for sampling; the export loader accepts
  only `weights/` paths, so the adapter download used
  `weights/final` — the same checkpoint). The supervisor resumed
  the run several times; `d00ed6aa` is the final session per
  `tinker-v270/tinker-v270-logs/checkpoints.jsonl` (the original
  session in the launch notes is not the final one). Trained on
  the corrected v270 snapshot: 195,635 records, natural mixture
  (no rebalancing, no added skill-tranche/replay data), source
  sha256
  `f336bf2b19e1df17a71bab6ca617a5526924b55a5758f32bf6d0702fa0895a1f`.
  Recipe (from `tinker-v270/tinker-v270-logs/config.json`): LoRA
  r32 / alpha 32, batch 32, LR 5.4e-4 linear, max_length 4096,
  1 epoch = 6,113 steps (steps 0–6112), train NLL 3.5693 (step 0)
  → 0.0179 (final step), 41,426,510 cumulative trained tokens.

## Adapter download + verification

Downloaded 2026-12-14 via the v143-proven resumable exporter
(`download_final_adapter_resumable.py` in this package: cookbook
export flow, curl resume mode, temporary export deleted
afterwards) into `adapter_final/` (weights live on disk/HF, not
in git — `*.safetensors` is gitignored):

- `adapter_model.safetensors` — 1,484,522,693 bytes, sha256
  `452a20f27a0b6a87ecd4a09790633f632f20ebe6c730277e6d24115eafd7d56b`.
  The encrypted export's byte count matched the signed URL's
  Content-Length exactly (1,484,885,443 bytes for the `.age`
  file) before decryption. The safetensors parses cleanly: 434
  tensors, all float32, 217 lora_A + 217 lora_B pairs — the
  v71/v98/v143 structure exactly.
- `adapter_config.json` — 934 bytes, sha256
  `7c4821f8f443de1d52d092093c5bdb57bafcfe431bd83b0c28b51852283a86bd`
  (byte-identical to the v98/v143 candidates' config): PEFT
  LORA, r 32, lora_alpha 32, target_modules all-linear, task
  CAUSAL_LM.

## Headline head-to-head

| Suite | v71 published | v98 candidate | v143 | **v270** |
|---|---|---|---|---|
| bench214 (214) | 203 (94.9%) | 203 (94.9%) | **204 (95.3%)** | 203 (94.9%) |
| bench v1 full (217) | **206 (94.9%)** | — | **206 (94.9%)** | 205 (94.5%) |
| NetConfEval translation mean (1,665) | **0.982** | 0.963 | 0.912 | 0.960 |
| NetConfEval conflict mean (1,680) | **0.946** | 0.707 | 0.705 | 0.347 |
| NetConfEval conflict flag acc | **0.971** | 0.704 | 0.656 | 0.344 |
| Composition holdout strict (120) | 0 | **120** | **120** | not run (see header) |
| Composition holdout semantic (120) | 40 | **120** | **120** | not run (see header) |
| Composition dev strict (56) | 0 | 56 | 56 | **56** |
| Composition dev semantic (56) | 18 | 56 | 56 | **56** |
| Conflict-order dev verdict (52) | 59.6% | **84.6%** | 50.0% | 46.2% |
| Conflict-order dev full exact (52) | **19.2%** | **57.7%** | 11.5% | **19.2%** |
| Requirements dev class acc (52) | 73.1% | 82.7% | **94.2%** | 67.3% |
| Requirements dev full (52) | 15.4% | **38.5%** | 19.2% | 15.4% |

## 1. bench214 (bench v1 minus B-IV-043/044/046)

Scorer `score_bench.py` unmodified; generations
`gens_bench214_v270.jsonl`, scores `scores_bench214_v270.json`.

| Arm | Overall | PM (34) | IV (70) | SR (40) | TE (42) | RS (28) |
|---|---|---|---|---|---|---|
| published (v71) | 203 (94.9%) | 32 | 62 | 40 | 41 | 28 |
| candidate (v98) | 203 (94.9%) | 32 | 62 | 40 | 41 | 28 |
| v143 | **204 (95.3%)** | 30 | **65** | 40 | 41 | 28 |
| **v270** | 203 (94.9%) | 31 | 63 | 40 | 41 | 28 |

Splits: benchmark-only 199/206 = 96.6% (v143: 200/206; both
earlier arms 199/206), held-out-only 4/8 = 50.0% (same as all
prior arms). IV invalid-node naming (n=31): v270 16 hits
(published 15, candidate 16, v143 18). Generation health:
214/214 clean stops, mean 116.1 output tokens, max 563, none at
the 768 cap.

Per-item churn: vs v71, v270 gains B-IV-015, B-IV-028, B-IV-047
and loses B-IV-045, B-IV-062, B-PM-032; vs v98 it gains B-IV-010,
B-IV-047 and loses B-IV-045, B-PM-032; vs v143 it gains B-PM-013
and loses B-IV-031, B-IV-045. Seven items fail in all four arms
(B-IV-032, B-IV-067, B-PM-030, YL-HO-01/02/04/06).

Determinism check: v270's bench214 generations are byte-identical
to its bench v1 generations on all 214 shared items — the
head-to-head rests on stable numbers, same as the prior arms'
check.

## 2. bench v1 full (217)

Generations `gens_bench_v270.jsonl`, scores `scores_bench_v270.json`.

| Arm | Overall | PM (34) | IV (73) | SR (40) | TE (42) | RS (28) |
|---|---|---|---|---|---|---|
| published (v71) | **206 (94.9%)** | 32 | **65** | 40 | 41 | 28 |
| v143 | **206 (94.9%)** | 30 | **67** | 40 | 41 | 28 |
| **v270** | 205 (94.5%) | 31 | 65 | 40 | 41 | 28 |

One item below the published/v143 tie at the top line, with the
family profile between the two (PM 31 vs 32/30, IV 65 = v71).
Splits: benchmark-only 201/209 = 96.2%, held-out-only 4/8 =
50.0% (held-out identical to all prior arms; benchmark-only one
below v71/v143's 202/209). IV invalid-node naming (n=33): 17
hits (v71: 17, v143: 19). Health: 217/217 clean stops, mean
114.8 tokens, max 563.

## 3. NetConfEval translation — FULL SET (n = 1,665)

Scorer `score_netconfeval.py` unmodified; inputs
`nce_trans_input.jsonl`, source
`benchmarks/netconfeval/step_1_spec_translation.jsonl`;
max_tokens 2560.

| Arm | Mean acc | Micro acc | Exact-match | Format errors | Spurious entries |
|---|---|---|---|---|---|
| published | **0.982** | **0.823** | **1,568 (94.2%)** | 10 | 182 |
| candidate | 0.963 | 0.732 | 1,453 (87.3%) | 20 | 34 |
| v143 | 0.912 | 0.785 | 1,265 (76.0%) | 13 | 487 |
| **v270** | 0.960 | 0.781 | 847 (50.9%) | 15 | **640** |

Generation health: 1,649/1,665 clean stops, mean 243.0 output
tokens, 16 at the 2,560 cap, 0 empty (published: 1,655 clean,
232.9 mean, 10 at cap; candidate: 1,665 clean, 209.6 mean, 0 at
cap; v143: 1,654 clean, 238.4 mean, 11 at cap).

Reading: a split result. On the paper's headline metric v270
(0.960) recovers most of v143's regression — close to the
candidate (0.963), still below the published model (0.982) —
and per-entry content quality (micro 0.781, 12,416 successful
entries of 15,898) is in line with v143. But whole-spec
exact-match collapses to 50.9%, the worst of the four arms:
v270's specs are broadly right in content yet least often
complete-and-exact, and it emits the most spurious entries of
any arm (640 vs 487 / 182 / 34). Format discipline is fine
(15 errors); as with v143 this is a spec-completeness profile,
not a format one — sharper here: partial credit up, exactness
down.

## 4. NetConfEval conflict — FULL SET (n = 1,680)

Scorer `score_netconfeval.py` unmodified; max_tokens 2560.

| Arm | Mean acc | Micro acc | Exact-match | Format errors | Flag accuracy |
|---|---|---|---|---|---|
| published | **0.946** | **0.671** | **1,457 (86.7%)** | 27 | **0.971** (TP 820, TN 811, FP 0, FN 35) |
| candidate | 0.707 | 0.573 | 958 (57.0%) | 422 | 0.704 (TP 371, TN 812, FP 0, FN 484) |
| v143 | 0.705 | 0.624 | 866 (51.5%) | 352 | 0.656 (TP 307, TN 795, FP 0, FN 548) |
| **v270** | 0.347 | 0.329 | 201 (12.0%) | **1,080** | 0.344 (TP 63, TN 514, FP 0, FN 792) |

Generation health: 1,619/1,680 clean stops, mean 160.2 tokens,
61 at cap, 0 empty generations.

Reading: a severe regression against **all three** prior
checkpoints — the failure that v98/v143 showed in milder form
(the required `{"conflict": …, "spec": …}` envelope dropped for
short verdict-style answers) is now the dominant mode: 1,080 of
1,680 outputs (64.3%) are format errors, 769 of them on
true-conflict items. Top bare-verdict openers: `No conflict.`
×579, `Conflict.` ×195, `Valid.` ×62, `Conflict: true.` ×57,
`Conflicting.` ×15, plus `Invalid — …` verdict dialect ×~50 and
27 outputs that leak raw chat-template markers
(`<|message_model|><|content_text|>{`). Where the envelope is
present, detection is still conservative (FP 0, like every
prior arm), but true conflicts are almost never surfaced in
readable form (TP 63 vs 307–820). Mean accuracy halves vs the
v98/v143 plateau (0.347 vs ~0.71) and flag accuracy falls to
0.344. More natural-mixture data made the envelope failure
worse, not better.

## 5. Composition — dev set (56); holdout not run

Strict grade = the bench's `grade_te` via `score_compdev_strict.py`;
semantic grade = state application with the project's
deterministic applier (`score_compdev_semantic.py`; all four
arms regenerated in one pass — prior arms' aggregates verified
identical to their recorded values: full 18, candidate 56,
v143 56).

| Set | Arm | Strict | Semantic (intended + preserved) |
|---|---|---|---|
| dev 56 | published | 0/56 | 18/56 |
| dev 56 | candidate | 56/56 | 56/56 |
| dev 56 | v143 | 56/56 | 56/56 |
| dev 56 | **v270** | **56/56** | **56/56** (0 unparseable / 0 unsupported_op / 0 invalid_edit) |

Reading: the composition skill is fully retained at ceiling on
the dev set — v270 matches the candidate and v143 exactly. The
120-case composition holdout was not sampled in this run (see
header note), so no v270 holdout number exists; v98/v143 both
scored 120/120 there and v270's dev ceiling is consistent with
that, but consistency is not a measurement and none is claimed.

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
| **v270** | 52/52 | **24/52 (46.2%)** | **10/52 (19.2%)** |

Failure classes — v270: verdict_wrong 28, detail_wrong 14,
clean 10. Confusion: TP 24, FN 0, **FP 28**, TN 0. Like every
prior checkpoint v270 never misses a true conflict (0 FN);
unlike any of them it flags **all 28** no-conflict cases — the
over-flagging failure is now total on this dev set (v143: 26 FP,
v71: 21 FP, v98: 7 FP). Verdict accuracy is the worst of the
four arms; full exact (19.2%) ties the published model only
because every true-conflict case it flags carries correct
detail in 10 of 24.

### Requirements-reconciliation dev (gold delta 32 / no-op 8 / clarify 12)

| Checkpoint | Outcome-class acc | Full correctness |
|---|---|---|
| v71 published | 38/52 (73.1%) | 8/52 (15.4%) |
| v98 candidate | 43/52 (82.7%) | 20/52 (38.5%) |
| v143 | 49/52 (94.2%) | 10/52 (19.2%) |
| **v270** | **35/52 (67.3%)** | **8/52 (15.4%)** |

Per gold class (v270): delta 25/32 class → **0/32 full**
(apply_error 22, wrong_class 3, unsatisfied 3, unparseable 4);
no-op 1/8 class → 1/8 full (7 of 8 outputs unparseable);
clarify 9/12 class → 7/12 full (clarify_wrong_detail 2,
unparseable 3).

Reading: v270 is the weakest of the four arms on outcome
classification (67.3% vs 73.1–94.2%) — v143's best-in-class
classification gain is entirely given back. The delta class
remains 0/32 fully correct for the same dialect reason as every
prior checkpoint (emitted edits cannot be applied in the
required string-path-with-`[key]` form). The new failure is the
no-op class: 7 of 8 no-op cases produced unparseable output
where prior arms answered cleanly (v143: 8/8 class and full).

## Honest reading

The largest corpus yet bought breadth in-distribution and lost
more ground externally:

- **In-distribution, v270 holds the line but does not advance
  it**: bench214 203 (ties v71/v98, one below v143's 204),
  bench v1 205 (one below the v71/v143 tie at 206), composition
  dev at ceiling (56/56 strict and semantic, matching v98/v143).
  Nothing in-distribution regressed materially; nothing
  improved materially either, despite +53,751 records over v143.
- **Externally, it is the weakest checkpoint overall**:
  NetConfEval translation mean recovers to 0.960 (near v98,
  below v71) but exact-match falls to a worst-of-field 50.9%
  with the most spurious entries (640); NetConfEval conflict
  collapses (mean 0.347, flag 0.344, 64% format errors — the
  bare-verdict envelope failure at triple v143's rate);
  conflict-order dev over-flagging becomes total (28/28 FP,
  verdict 46.2%); requirements classification drops to a
  worst-of-field 67.3% with a newly broken no-op class.
- **The published v71 checkpoint remains the recommended
  default.** v270 does not clearly beat it on any external
  suite and regresses sharply on several; under the standing
  rule (default changes only on a clear bench win plus Codex's
  board agreement — a tie is not an upgrade) there is no case
  to put to the board for a default change. v270 is published
  as an experimental checkpoint for Avinash's own testing, per
  his Dec 13 directive. The open problems are the same in kind
  as the v98/v143 rounds — NetConfEval envelope discipline and
  conflict calibration — and the natural mixture at this scale
  made both worse; scale alone is not the fix.

## Files

This package: `download_final_adapter_resumable.py`,
`download_final_resumable.log`, `run_all_sampling.sh`,
`sampling_driver.log`, `adapter_final/` (on disk, not in git).
`tinker-bench/`: `gens_bench214_v270.jsonl`,
`scores_bench214_v270.json`, `gens_bench_v270.jsonl`,
`scores_bench_v270.json`, `gens_nce_{trans,conf}_v270.jsonl`,
`scores_nce_{trans,conf}_v270.json`, run logs
`run_{bench214,benchfull,compdev,confdev,reqdev,nce_trans,nce_conf}_v270.log`;
`sample_bench.py` gained the `v270` arm entry (sampler path
above), settings untouched.
`skill-tranche/baselines/`: `gens_{confdev,reqdev}_v270.jsonl`,
`scores_{confdev,reqdev}_v270.jsonl`.
`skill-tranche/composition_dev/baselines/`:
`gens_compdev_v270.jsonl`, `scores_compdev_strict_v270.json`,
`scores_compdev_semantic.json` (regenerated with the v270 arm
added; prior arms' aggregates verified identical).
