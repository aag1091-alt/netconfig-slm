# Edge study — head-to-head comparison

One frozen dataset (768 train / 192 diagnostic dev, commit `92b51cec`),
one plan contract (`{"plan": n}`, 0–8), one dev protocol: chat-template
prompts, greedy decoding, exact plan match, contract rejection
classification (unparseable / wrong_shape / extra_keys / out_of_range),
per-case predictions with SHA-256 hashes. Generation budgets differ by
arm — the Tinker eval used max_tokens 64, the SmolLM2 evals
max_new_tokens 24 (see the Settings column).

**False ask** = predicted 8, gold ≠ 8 — a *failed clarification*: the
model asked instead of editing and performed no edit at all; it is not an
unauthorized edit. **Denied-edit violation** = gold 8, predicted ≠ 8 (an
actual edit plan emitted where policy required asking first). Dev is
diagnostic only — no checkpoint is *selected* on it (see `../PROFILE.md`).

Rows are filled ONLY from result files present on this branch. A row
with no result file yet says so — no numbers are estimated or carried
over from other studies.

| Arm | Backbone | Exact match /192 | Rejections (unparseable / wrong_shape / extra_keys / out_of_range) | False asks | Denied-edit violations | Settings | Seed | Compute | Source |
|---|---|---|---|---|---|---|---|---|---|
| Base model (untuned) | SmolLM2-135M-Instruct | **not measured — eval artifact missing.** No base-model result file exists: `unsloth/results/eval-base-smollm2-135m.json` was never produced (the local base-eval attempts were killed by VM restarts before writing results). A base figure of 0/192 shown earlier on the HF model card came from a Colab session output that was never saved; it is **unverified** and has been removed from the card | — | — | — | no training; greedy, max_new_tokens 24 | n/a (greedy) | local CPU | no result file — do not cite a base score until one exists (the eval harness itself is verified by the 4-case base-model smoke in the test suite) |
| Local CPU LoRA run | SmolLM2-135M-Instruct | not yet reported (run in progress on this VM; no dev results file yet) | — | — | — | PyTorch CPU LoRA (PEFT) fp32, LoRA r16/alpha32, 1 epoch, eff. batch 16 (4×4), LR 1e-3 linear to 0, no warmup, clip 1.0, max_len 320 | 1234 | local CPU | settings from `../run_config.json`; progress in `../results/run1_train_log.jsonl` |
| Tinker comparison | Inkling-2-Mini (`thinkingmachines/Inkling-2-Mini:peft:65536:free`) | **172** | 0 / 0 / 0 / 0 (20 wrong-plan, 0 rejected) | 0 | 4 (one conflicting voice overwrite, three unauthorized partial plans — characterized from the raw outputs) | LoRA r32/alpha32, 1 epoch, batch 32, LR 5.4e-4 linear, max_length 4096, tml_v0 renderer, 24 steps, loss 2.309 → 0.00045; eval max_tokens 64 | 1234 | Tinker free tier ($0) | `tinker-comparison/results_summary.json` + `RUN_MANIFEST.json`; row recomputed independently from `tinker-comparison/predictions_dev.jsonl` (sha256 `8ada6363…` matches the summary's recorded digest) |
| **Unsloth run** | SmolLM2-135M-Instruct | **32** | 0 / 0 / 0 / 0 (160 wrong-plan, 0 rejected — the adapter predicts plan 8 for all 192 cases; its 32 exact matches are exactly the 32 gold-8 cases) | 160 | 0 | Unsloth FastLanguageModel + TRL SFTTrainer, LoRA r16/alpha32, 1 epoch, 48 steps, eff. batch 16 (4×4), LR 1e-3 linear to 0, clip 1.0, max_len 320, completion-only loss, fp16, final train_loss 0.4218; eval greedy, max_new_tokens 24 | 1234 | free Colab Tesla T4 (fp16 — T4 is pre-Ampere, no bf16), $0 | `unsloth/results/eval-unsloth-smollm2-135m.json` (predictions digest `d6ca60a7…`) + `unsloth/results/run_manifest.json`; adapter published at [aag1091/netconfig-mini-smollm2-135m](https://huggingface.co/aag1091/netconfig-mini-smollm2-135m) with the collapse disclosed on the card; CPU spot check of the published adapter (first 10 dev cases) reproduced the Colab generations byte-identically (`unsloth/results/spotcheck-cpu-10.json`) |

## Protocol notes

- All SmolLM2 arms use the identical prepared tokenization
  (`data_prepared/`, chat template, completion-only masks, zero
  truncation at max_len 320; max observed full length 313).
- The Tinker arm is a **different model with a different recipe**, not a
  controlled pair with the SmolLM2 arms: Inkling-2-Mini (Tinker's catalog
  has no SmolLM2; the Inkling free ID is the only free one), LoRA
  r32/alpha32, LR 5.4e-4, batch 32, 24 steps — vs SmolLM2-135M LoRA
  r16/alpha32, LR 1e-3, effective batch 16, 48 steps, fp16 on a Colab T4
  (Unsloth arm). It is a *comparison* arm, not a controlled ablation.
  Data, contract, and dev protocol are identical; backbone, trainer,
  recipe, and eval generation budget differ (Tinker eval max_tokens 64;
  SmolLM2 evals max_new_tokens 24).
- Independent replay (2026-12-19): the Tinker 172/192 and Unsloth 32/192
  exact-match counts were replayed from the raw per-case outputs against
  recomputed gold plans with the full state simulator, and confirmed.
- Of the Tinker arm's 20 exact-match misses, one produced the correct
  final state but with a redundant step. Its 4 denied-edit violations
  (see the table) are actual unauthorized edits — the opposite failure
  kind from the Unsloth arm's 160 false asks, which are failed
  clarifications that performed no edit.
- Known dev-set shortcuts (disclosed in `../PROFILE.md`): both dev
  phrasings put the voice VLAN first, and the unaddressed access port
  shares the target voice VLAN. A high dev score does not by itself
  prove English understanding; the balanced variant and the planned
  independently written unseen test address that.
- The Gi1/0/52 defect found in the earlier feature-adaptation pilot
  does **not** apply here: this study's profile bounds ports to 1–48
  and the study generator was built to that bound.
