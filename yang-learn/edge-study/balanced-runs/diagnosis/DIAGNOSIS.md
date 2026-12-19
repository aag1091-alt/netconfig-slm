# Diagnosis: why the published SmolLM2-135M adapter always asks

**Subject.** The Unsloth/Colab LoRA adapter published as
`aag1091/netconfig-mini-smollm2-135m` (SmolLM2-135M-Instruct, r16/alpha32,
1 epoch on the 768-record v1 edge-study train set) scores **32/192** on the
v1 dev set. This note establishes, from the committed artifacts only, what
that 32/192 is made of and which explanations for it survive checking.
No training was run and no sealed data was touched.

**Method.** Every number below is recomputed by `analyze_diagnosis.py`
(this directory) from the committed files — `data/train.jsonl`,
`data/dev.jsonl`, `unsloth/data_prepared/`,
`unsloth/results/eval-unsloth-smollm2-135m.json`,
`unsloth/results/spotcheck-cpu-10.json`, `unsloth/results/run_manifest.json`,
`tinker-comparison/predictions_dev.jsonl`, `balanced/data/variant_*.jsonl` —
plus the downloaded adapter in `~/workspace/edge-publish/`. The full
machine-readable output is `diagnosis_numbers.json`.

## 1. Per-plan histograms

| Plan | Train targets (n=768) | Dev gold (n=192) | Adapter predictions | Tinker predictions |
|---|---|---|---|---|
| 0 | 64 | 16 | 0 | 16 |
| 1 | 64 | 16 | 0 | 23 |
| 2 | 96 | 24 | 0 | 24 |
| 3 | 96 | 24 | 0 | 21 |
| 4 | 64 | 16 | 0 | 17 |
| 5 | 64 | 16 | 0 | 24 |
| 6 | 96 | 24 | 0 | 18 |
| 7 | 96 | 24 | 0 | 21 |
| 8 (ask) | **128** | **32** | **192** | 28 |

- The adapter emits **one single distinct generated string**,
  `{"plan":8}`, across all 192 dev cases (contract-valid 192/192, zero
  rejections of any class, zero denied-edit violations).
- Per-gold exact match: **32/32 on gold plan 8, 0 on every other gold plan**
  (0/16, 0/16, 0/24, 0/24, 0/16, 0/16, 0/24, 0/24). The 32/192 *is* the
  gold-8 count, case for case.
- Train and dev have identical plan shares (plan 8 = 128/768 = 32/192 =
  16.7% in both). The histograms agree exactly with Track B's independent
  counts in `balanced/results_shortcut.json`.
- Correction to a figure circulating in the workstream notes: the train
  prior for plan 8 is **128/768 (16.7%)**, not 64/768. Plan 8 is the modal
  train class, but it is nowhere near a majority.
- The Tinker arm (Inkling-2-Mini, a different and much larger model with a
  different recipe) predicts a spread close to the gold distribution and
  scores 172/192; its weakest gold classes are 6 (18/24) and 8 (28/32).
  The dev prompts are therefore answerable — the collapse is specific to
  the SmolLM2 adapter.

## 2. Baselines

- **Always-ask baseline** (predict plan 8 for every dev case): **32/192**.
- The adapter's predictions equal the always-ask predictor **on 192/192
  cases, per case id** — not merely the same aggregate score. The adapter
  *is* the always-ask baseline, with the output contract learned perfectly.
- **Majority-class baseline**: plan 8 is the train majority class
  (128/768), so always-majority is the same predictor here and also scores
  32/192 on dev. A pure prior collapse predicts regression *toward* the
  modal class; it does not by itself explain a 100% constant output at
  a 16.7% prior — with greedy decoding, a constant output follows if the
  model's digit distribution is input-independent and peaked at the prior
  mode, which is exactly what "binding not learned" means operationally.

## 3. Input / template / EOS / mask parity — HOLDS

The Unsloth package's prepared data was re-derived independently through
the CPU track's builder (`study_data.build_example`) with the real
SmolLM2-135M-Instruct tokenizer, on a stratified sample of **27 train
records (3 per plan, all 9 plans)**:

- `input_ids` identical to `unsloth/data_prepared/train_prepared.jsonl`:
  **27/27**. `labels` identical: **27/27**.
- Masked span decodes to exactly the rendered prompt text: 27/27.
  Supervised span decodes to exactly `{"plan": n}` + EOS: 27/27. Labels
  supervise exactly the completion tokens + final EOS (last label =
  last input token = EOS id): 27/27.
- Every sampled prompt carries the model's own default system block
  (`You are a helpful AI assistant named SmolLM, trained by Hugging
  Face`) and ends with the `<|im_start|>assistant\n` generation prompt:
  27/27. EOS is `<|im_end|>` (tokenizer `eos_token_id` 2), appended
  identically by both builders — both call the same `serialize_target`
  and the same `apply_chat_template([user], add_generation_prompt=True)`.
- **Eval render**: `eval_unsloth.py` feeds `tokenizer(dev_prepared
  prompt_text)` and nothing else. On a 9-record dev sample (one per plan),
  the stored `prompt_text` equals a fresh render of the raw dev prompt
  (9/9) and its token ids equal the training-prefix ids produced by the
  CPU builder (9/9). Training and eval see byte-identical prefixes.
- **Training consumption** (code reading, `unsloth/train_unsloth.py`):
  the SFTTrainer receives the pre-tokenized `input_ids`/`labels` as-is,
  with a custom collator that pads labels with −100 and `packing=False`.
  No re-rendering or re-masking happens between prep and the trainer.

There is no template, EOS, or mask divergence anywhere in the chain.
A format bug is ruled out as the cause of the collapse.

## 4. Adapter-loaded verification — the artifact is the artifact

- `adapter_config.json` (downloaded copy): base
  `HuggingFaceTB/SmolLM2-135M-Instruct`, `peft_type` LORA, **r 16,
  lora_alpha 32, dropout 0.0**, target modules
  q/k/v/o/gate/up/down — exactly the run manifest's config.
- `adapter_model.safetensors`: **19,593,064 bytes, sha256
  `b5baa367cd493e09a85a20c40ca3362ee49e9a0f758fba37d0e2e54e57031cd5`** —
  identical to the Hugging Face record for
  `aag1091/netconfig-mini-smollm2-135m`. What was evaluated is what is
  published.
- **Load path**: the committed CPU spot-check
  (`unsloth/results/spotcheck-cpu-10.json`) ran the *downloaded* adapter
  on this VM (CPU, fp32) over the first 10 dev cases: its generated text
  is **byte-for-byte identical to the Colab (T4, fp16) eval on 10/10
  cases**, over the identical prepared dev file (matching
  `dev_file_sha256`). The collapse reproduces across hardware, precision,
  and loading path — it is in the trained weights, not in serving,
  download, or adapter attachment.

## 5. First-number rule on reordered requests

The positional solver (`balanced/positional.py`: first VLAN mentioned in
the request = voice, everything else via the study's own oracle) was
re-run on the balanced variant, whose requests reorder and vary the
mentions:

| Set | Track B reported | Recomputed here |
|---|---|---|
| `balanced/data/variant_sample.jsonl` (192) | 117/192 (0.609) | **117/192 (0.6094)**, 0 solver errors |
| `balanced/data/variant_train.jsonl` (768) | 512/768 (0.667) | **512/768 (0.6667)**, 0 solver errors |

Track B's numbers verify exactly. Context: on the v1 dev set the same
solver scores 192/192 (`balanced/results_shortcut.json`), so v1 dev
cannot distinguish value binding from mention position at all; on
reordered requests the rule falls to ~0.61–0.67. The balanced sets are
the discriminative evaluation for the next runs — and note the adapter
never gets the chance to exploit either signal, since it does not vary
its answer with the input at all.

## 6. Loss geometry: the collapse is cheap

From the prepared data: the supervised span is **exactly 6 tokens for
every record**, and across all 9 plans the spans differ at **exactly one
position — index 3, the plan digit**. The other five supervised tokens
(the JSON scaffolding and EOS) are identical across plans and are learned
for free. An input-independent predictor that outputs the train prior has
digit-token cross-entropy equal to the plan entropy, **H = 2.167 nats**,
i.e. **0.361 per supervised token**. The run's reported epoch-average
`train_loss` was **0.4218** (`unsloth/results/run_manifest.json`) — just
above that prior-only floor, and the floor is computed before any
early-training transient is averaged in. The training objective, as
realized, is quantitatively consistent with "everything except the digit
learned; the digit at prior-only prediction." Low loss was never evidence
of binding on this contract.

## 7. Verdict

**Established by the artifacts**

1. The adapter learned the output contract perfectly (192/192 valid,
   0 rejections) and learned **no input-conditional behavior at all**:
   one distinct output, per-case identical to the always-ask baseline,
   exact only where gold is 8.
2. The collapse is in the trained weights. Data prep, chat template,
   EOS handling, loss masking, eval rendering, adapter integrity, and
   adapter loading are each independently verified above; none diverges.
3. Plan 8 being the modal train class (128/768) explains *which* constant
   an input-independent model lands on; §2 and §6 explain why landing
   there costs almost nothing in loss.
4. The v1 dev set cannot detect this failure mode's opposite: it is
   solvable 192/192 by mention position alone. Any future "the small
   model learned binding" claim needs the balanced variant or the unseen
   test, not v1 dev.

**Ruled out**

- Template/EOS/mask mismatch between Unsloth prep, the CPU builder, and
  the eval harness (§3).
- Wrong or corrupted artifact, or adapter not actually applied (§4:
  sha256 match + config match + byte-identical generations on a second
  machine/precision through the plain PEFT load path).
- Corrupt or mislabeled study data at the file level: digests match
  `results/corpus.json`; histograms reproduce Track B's independent
  counts; gold plans are oracle-derived.

**Open — not separable from the current artifacts**

- *Why* binding failed in 48 steps: (a) one epoch at LR 1e-3, r16 is
  simply insufficient optimization for a 135M model to bind values;
  (b) fp16-on-T4 numerics in the Unsloth path; (c) some other
  Unsloth/SFTTrainer-path effect despite identical inputs. The Tinker
  arm cannot discriminate these — it is a different model (26B MoE vs
  135M dense) *and* a different recipe (r32, batch 32, LR 5.4e-4,
  24 steps). The discriminator is the still-running CPU run: identical
  data, config, and prepared-tokenization semantics through the plain
  PyTorch fp32 path. If it also collapses to always-ask, (a) is the
  surviving explanation; if it binds, the fault sits in the
  Unsloth/fp16 path.
- Whether more epochs on v1 train would teach binding: train is *not*
  shortcut-dominated (positional solver only 360/768 there), so gradient
  pressure to bind exists in principle; nothing in the current artifacts
  measures it. That is an experiment, not a conclusion.

*Artifacts: `analyze_diagnosis.py` and `diagnosis_numbers.json` in this
directory reproduce every number above.*
