# Edge-study training track (muse/edge-v2)

CPU LoRA fine-tune of SmolLM2-135M-Instruct on the edge-study v1 data
(`data/train.jsonl`, 768 records), scored on the diagnostic dev split
(`data/dev.jsonl`, 192 records). $0, local VM only, nothing uploaded,
no checkpoint or default changed anywhere outside this directory.

## Environment (verified 2026-12-18)

- No GPU: `nvidia-smi` absent, `torch.cuda.is_available() == False`.
  Unsloth requires CUDA, so training is standard PyTorch + PEFT LoRA
  on CPU, fp32. Stack: the sibling `edge-training/.venv` interpreter
  (torch 2.16.0+cpu, transformers 5.27.1) plus peft 0.22.0 /
  accelerate 1.16.0 vendored under `./vendor` (a nested venv does not
  chain the parent venv's site-packages). `./run_py.sh` is the one
  supported runner for every script below.
- VM limits: shared 6 GB cgroup, ~1.5 CPU cores shared with other
  tenants. First smoke attempt at per-device batch 16 was OOM-killed
  (fp32 logits alone are ~1 GB at 16 x ~313 tokens x 49152 vocab);
  the run therefore uses per-device batch 4 x grad accum 4
  (effective batch 16). Peak RSS in smoke: ~2.4 GB.
- The base model's weights were already in the local HF cache
  (269,060,552-byte `model.safetensors`, public/ungated repo). No
  license or terms were accepted for anything.

## Verification (all on the real pushed data)

- Hashes: `data/train.jsonl` SHA256 `d0f051c8…751` and
  `data/dev.jsonl` `abbe1260…286` match `results/corpus.json`
  exactly; `yang-learn/scoped-library.json` matches the SHA256
  asserted in `check.py` (`ac826f9a…96df`) and the file at commit
  14182dad; all 78 YANG files in `yang-files.sha256` verified
  against the local xe-2621 bundle (78 pass / 0 fail / 0 missing).
- `./run_py.sh verify_data.py` → `results/data_verification.json`:
  768 train / 192 dev, plan-code distributions match corpus.json,
  records have exactly {id, prompt, target} with contract-valid
  targets, no id or serialized target appears in any prompt,
  train/dev prompts and ids are disjoint, every port named is
  within Gi1/0/1..48. Allow-flip pairs: dev 96 pairs =
  **32 change / 64 invariant** (train: 384 pairs = 128 / 256);
  pair members' prompts differ only in the allowed/denied token.
- `./run_py.sh check_tokenizer.py` → `results/tokenizer_check.json`:
  with the model's own chat template and real tokenizer, rendered
  inputs are prompt-only (0 id/target leaks in 960 records), the
  loss mask supervises exactly the serialized target tokens + EOS
  (0 boundary failures, 0 span failures; single-pass tokenization
  agrees on the prefix boundary for every record). Train token
  lengths: min 297, mean 305.7, p50 306, p95 312, max 313 →
  `max_len = 320`, zero records truncate.

## Training

Config: `run_config.json` — seed 1234, one epoch (48 optimizer
steps at effective batch 16), LoRA r16 / alpha 32 / dropout 0 on
q,k,v,o,gate,up,down projections, LR 1e-3 linear decay to 0, grad
clip 1.0, max_len 320, completion-only loss.

```bash
./run_py.sh train_cpu_lora.py --smoke 3     # smoke test (runs/smoke/)
./run_py.sh train_cpu_lora.py               # full run (runs/run1/)
./run_py.sh train_cpu_lora.py --resume auto # resume from newest ckpt
```

The epoch's example order is a seeded permutation, so resume
replays the identical micro-batch sequence and fast-forwards to the
newest checkpoint (`runs/run1/checkpoints/step-XXXX`, every 8 steps,
with optimizer/scheduler/RNG state). Logs are append-only JSONL at
`runs/run1/train_log.jsonl`. Checkpoints/weights are gitignored;
the run's log + summary are copied into `results/` for the record.

Smoke test (batch 4x4): step 1 loss 2.3693, step 2 loss 0.5850 —
finite and dropping fast. The smoke was stopped after step 2 of 3
once both pass criteria were met (loss decreasing; checkpoint
save/load verified standalone against the trainer's own
`save_checkpoint`: adapter + `trainer_state.pt` save, `PeftModel`
reload, and generation all succeed). Smoke log:
`results/smoke_train_log.jsonl`.

Full run: launched detached 2026-12-18 (python PID 21196); first
optimizer step verified in the log — step 1, loss
**2.369274377822876**, LR after step 1 0.000979
(= 1e-3 x (1 - 1/48)), peak RSS 2,273 MB. That process was then
killed by a runtime service restart after step 1 (before the first
checkpoint at step 8). Relaunched detached via setsid/nohup
(python PID 1989); its step 1 reproduced the identical loss
2.369274377822876 (elapsed 1,142.5 s under heavier contention,
peak RSS 2,165 MB) — three independent processes (smoke, launch,
relaunch) agree bit-for-bit on step 1, as the shared seed/order
predicts. Log: `runs/run1/train_log.jsonl` (append-only; snapshot
in `results/run1_train_log.jsonl`). Step time is
contention-dependent (shared cell): ~6 min/step uncontended in the
smoke, ~18-19 min for step 1 of the full runs; 48 steps total,
checkpoints every 8, resumable with `--resume auto`.

## Evaluation

```bash
./run_eval.sh                    # runs/run1/final on the 192 dev cases
./run_eval.sh base               # untuned base model, same harness
```

`evaluate.py` writes `results/predictions_dev.jsonl` (per case: id,
gold, predicted plan, raw text, contract validity, rejection reason,
exact match, end-state match, latency) and
`results/eval_summary.json` with the predictions file's SHA256.
End state: the predicted plan is executed with the study's own
`check.apply` and compared byte-for-byte (canonical compaction)
against `oracle.expected`. The summary also reports false asks,
missed asks, denied edits (gold 8, predicted an edit 1..7),
no-op-instead-of-ask, and the 32 change / 64 invariant policy-pair
breakdown. Per PROFILE.md, dev is diagnostic only — no production
checkpoint is selected on it.
