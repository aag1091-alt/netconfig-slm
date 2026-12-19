# Tinker balanced-variant run

One-epoch LoRA fine-tune of the free Tinker backbone
(`thinkingmachines/Inkling-2-Mini:peft:65536:free`) on the balanced
variant's train split, mirroring `../../tinker-comparison/`'s recipe
exactly — the only change is the data (Track B balanced variant:
mention order randomized, decoy decorrelated, plan distribution
identical to v1). Also contains the like-with-like cross-evaluation
of both Tinker adapters (v1 and balanced) on all three eval sets:
v1 dev, variant_sample, and the diagnostic reordered dev.

See **RESULTS.md** for the matrix and cell details.

## Files

- `build_data.py` — verifies the balanced data digests/counts/
  contract/distributions, builds `train_chat.jsonl` (seed-1234
  shuffle, prompt-only user turns) and `sample_inputs.jsonl`.
- `preflight.py` — live catalog check (free ID must be present)
  and competing-job check; run before training.
- `train_tinker.py` — the training run; writes `RUN_MANIFEST.json`.
- `eval_sample.py` — balanced adapter on variant_sample
  (`results_summary.json`, `predictions_sample.jsonl`).
- `eval_cross.py` — generalized cross-eval (arbitrary sampler path
  × arbitrary eval set, same protocol); produced the
  `results_eval_*.json` / `predictions_eval_*.jsonl` cells.
- `launch.py` — credential route + stage runner
  (`preflight|train|eval|cross`, via the tinker-smoke venv and the
  custom.tinker surrogate; the real key never enters the process).
- `cred_cmd_wrapper.py` — TINKER_CREDENTIAL_CMD hop to the
  tinker-smoke surrogate helper.
- `cross_inputs_v1dev.jsonl`, `cross_inputs_reordered.jsonl` —
  id+prompt eval inputs for the cross cells.
- `run-logs/metrics.jsonl`, `run-logs/checkpoints.jsonl` — the
  training record (losses + final checkpoint paths).

## Reproduce

```
python3 build_data.py
python3 launch.py preflight
python3 launch.py train
python3 launch.py eval
```

Free tier only: if the free model ID is absent from the live
catalog, preflight blocks and no training call is made. There is
no paid fallback anywhere in this directory.
