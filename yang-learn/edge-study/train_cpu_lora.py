"""CPU LoRA training for the edge-study: SmolLM2-135M-Instruct.

No GPU is available on this VM (verified: nvidia-smi absent,
torch.cuda.is_available() == False), and Unsloth does not support CPU
training, so this uses standard PyTorch + PEFT LoRA on CPU, fp32,
within the VM's limits. $0, local only, nothing uploaded.

Design:
  - one deterministic epoch over data/train.jsonl (768 records);
    the epoch's example order is a seeded permutation, so a resumed
    run replays the identical micro-batch sequence and fast-forwards.
  - completion-only loss via study_data (prompt masked, target + EOS
    supervised), model chat template, max_len from run_config.json
    (verified by check_tokenizer.py to cover every record: 0 drops).
  - chunked resumable checkpoints every N optimizer steps under the
    run directory: adapter weights + optimizer/scheduler/RNG state.
    --resume auto continues from the newest checkpoint.
  - append-only JSONL log (train_log.jsonl) with per-step loss, lr,
    elapsed seconds and RSS.

Usage (via the study runner, see run_py.sh):
  ./run_py.sh train_cpu_lora.py --smoke 3        # smoke test
  ./run_py.sh train_cpu_lora.py                  # full run
  ./run_py.sh train_cpu_lora.py --resume auto    # resume newest
"""

from __future__ import annotations

import argparse
import json
import math
import os
import random
import resource
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(REPO / "yang-learn" / "edge-training"))
sys.path.insert(0, str(HERE))

import torch  # noqa: E402
from common import load_jsonl  # noqa: E402
from study_data import build_all  # noqa: E402

MODEL_ID = "HuggingFaceTB/SmolLM2-135M-Instruct"


def rss_mb() -> float:
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024.0


def log_line(path: Path, entry: dict) -> None:
    entry = {"t": round(time.time(), 3), **entry}
    with path.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(entry, sort_keys=True) + "\n")
    print(json.dumps(entry, sort_keys=True), flush=True)


class Collator:
    def __init__(self, pad_id: int):
        self.pad_id = pad_id

    def __call__(self, batch: list[dict]) -> dict:
        maxlen = max(len(b["input_ids"]) for b in batch)
        input_ids, labels, attn = [], [], []
        for b in batch:
            n = len(b["input_ids"])
            pad = maxlen - n
            input_ids.append(b["input_ids"] + [self.pad_id] * pad)
            labels.append(b["labels"] + [-100] * pad)
            attn.append([1] * n + [0] * pad)
        return {
            "input_ids": torch.tensor(input_ids, dtype=torch.long),
            "labels": torch.tensor(labels, dtype=torch.long),
            "attention_mask": torch.tensor(attn, dtype=torch.long),
        }


def save_checkpoint(model, tokenizer, optimizer, scheduler, ckpt_dir: Path,
                    step: int, cfg: dict, rng_state: dict) -> None:
    ckpt_dir.mkdir(parents=True, exist_ok=True)
    model.save_pretrained(ckpt_dir)
    tokenizer.save_pretrained(ckpt_dir)
    torch.save(
        {
            "step": step,
            "optimizer": optimizer.state_dict(),
            "scheduler": scheduler.state_dict(),
            "rng": rng_state,
            "config": cfg,
        },
        ckpt_dir / "trainer_state.pt",
    )


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", type=Path, default=HERE / "run_config.json")
    ap.add_argument("--out", type=Path, default=None, help="run directory")
    ap.add_argument("--smoke", type=int, default=0,
                    help="run only N optimizer steps (smoke test), separate dir")
    ap.add_argument("--resume", default=None,
                    help="'auto' or a checkpoint dir to resume from")
    args = ap.parse_args()

    cfg = json.loads(args.config.read_text(encoding="utf-8"))
    seed = int(cfg["seed"])
    random.seed(seed)
    torch.manual_seed(seed)
    torch.use_deterministic_algorithms(True, warn_only=True)
    torch.set_num_threads(os.cpu_count() or 1)

    run_dir = args.out or (HERE / "runs" / ("smoke" if args.smoke else "run1"))
    run_dir.mkdir(parents=True, exist_ok=True)
    log_path = run_dir / "train_log.jsonl"
    ckpt_root = run_dir / "checkpoints"

    from peft import LoraConfig, PeftModel, get_peft_model
    from transformers import AutoModelForCausalLM, AutoTokenizer

    tokenizer = AutoTokenizer.from_pretrained(MODEL_ID)
    records = load_jsonl(HERE / "data" / "train.jsonl")
    examples, dropped = build_all(tokenizer, records, int(cfg["max_len"]))
    assert not dropped, f"records exceed max_len: {dropped[:5]}"
    assert len(examples) == 768, len(examples)

    # deterministic epoch order (seeded permutation) -> resumable replay
    order_rng = random.Random(seed)
    order = list(range(len(examples)))
    order_rng.shuffle(order)
    ordered = [examples[i] for i in order]

    per_device = int(cfg["per_device_batch"])
    accum = int(cfg["grad_accum"])
    eff_batch = per_device * accum
    micro_batches = [ordered[i:i + per_device]
                     for i in range(0, len(ordered), per_device)]
    total_steps = math.ceil(len(micro_batches) / accum)
    if args.smoke:
        total_steps = min(total_steps, args.smoke)
    collate = Collator(tokenizer.eos_token_id)

    # ---- resume discovery
    start_step = 0
    resume_dir: Path | None = None
    if args.resume:
        if args.resume == "auto":
            cands = sorted(ckpt_root.glob("step-*")) if ckpt_root.exists() else []
            resume_dir = cands[-1] if cands else None
        else:
            resume_dir = Path(args.resume)
    if resume_dir is not None and not (resume_dir / "trainer_state.pt").exists():
        print(f"resume checkpoint {resume_dir} has no trainer_state.pt", flush=True)
        resume_dir = None

    base = AutoModelForCausalLM.from_pretrained(MODEL_ID, dtype=torch.float32)
    base.config.use_cache = False
    if resume_dir is not None:
        model = PeftModel.from_pretrained(base, resume_dir, is_trainable=True)
    else:
        lora = LoraConfig(
            r=int(cfg["lora_r"]),
            lora_alpha=int(cfg["lora_alpha"]),
            lora_dropout=float(cfg["lora_dropout"]),
            target_modules=cfg["target_modules"],
            task_type="CAUSAL_LM",
        )
        model = get_peft_model(base, lora)
    model.gradient_checkpointing_enable(gradient_checkpointing_kwargs={"use_reentrant": False})
    model.enable_input_require_grads()
    model.train()

    optimizer = torch.optim.AdamW(
        (p for p in model.parameters() if p.requires_grad),
        lr=float(cfg["learning_rate"]), weight_decay=float(cfg["weight_decay"]),
    )
    scheduler = torch.optim.lr_scheduler.LambdaLR(
        optimizer, lambda s: max(0.0, 1.0 - s / max(1, total_steps))
    )

    if resume_dir is not None:
        state = torch.load(resume_dir / "trainer_state.pt", weights_only=False)
        optimizer.load_state_dict(state["optimizer"])
        scheduler.load_state_dict(state["scheduler"])
        start_step = int(state["step"])
        log_line(log_path, {"event": "resumed", "from": str(resume_dir),
                            "start_step": start_step})

    log_line(log_path, {
        "event": "start", "model": MODEL_ID, "seed": seed,
        "examples": len(examples), "dropped": len(dropped),
        "per_device_batch": per_device, "grad_accum": accum,
        "effective_batch": eff_batch, "total_steps": total_steps,
        "start_step": start_step, "max_len": cfg["max_len"],
        "lora_r": cfg["lora_r"], "lora_alpha": cfg["lora_alpha"],
        "lr": cfg["learning_rate"], "cuda": torch.cuda.is_available(),
        "threads": torch.get_num_threads(), "smoke": bool(args.smoke),
    })

    save_every = int(cfg["save_steps"])
    t0 = time.time()
    step = start_step
    micro_idx = start_step * accum  # fast-forward the deterministic replay
    done = False
    while step < total_steps and not done:
        optimizer.zero_grad(set_to_none=True)
        losses = []
        for _ in range(accum):
            if micro_idx >= len(micro_batches):
                done = True
                break
            batch = collate(micro_batches[micro_idx])
            micro_idx += 1
            out = model(**batch)
            (out.loss / accum).backward()
            losses.append(float(out.loss))
        if not losses:
            break
        torch.nn.utils.clip_grad_norm_(
            (p for p in model.parameters() if p.requires_grad), 1.0)
        optimizer.step()
        scheduler.step()
        step += 1
        log_line(log_path, {
            "event": "step", "step": step, "loss": sum(losses) / len(losses),
            "lr": scheduler.get_last_lr()[0], "elapsed_s": round(time.time() - t0, 1),
            "rss_mb": round(rss_mb(), 1),
        })
        if step % save_every == 0 or step == total_steps:
            rng_state = {"torch": torch.get_rng_state(),
                         "random": random.getstate()}
            save_checkpoint(model, tokenizer, optimizer, scheduler,
                            ckpt_root / f"step-{step:04d}", step, cfg, rng_state)
            log_line(log_path, {"event": "checkpoint",
                                "step": step,
                                "dir": str(ckpt_root / f"step-{step:04d}")})

    final_dir = run_dir / "final"
    rng_state = {"torch": torch.get_rng_state(), "random": random.getstate()}
    save_checkpoint(model, tokenizer, optimizer, scheduler, final_dir, step, cfg, rng_state)
    summary = {
        "finished_steps": step, "total_steps": total_steps,
        "final_dir": str(final_dir), "elapsed_s": round(time.time() - t0, 1),
        "peak_rss_mb": round(rss_mb(), 1), "config": cfg,
    }
    (run_dir / "run_summary.json").write_text(
        json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    log_line(log_path, {"event": "done", **summary})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
