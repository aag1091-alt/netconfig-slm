#!/usr/bin/env python3
"""Unsloth training harness for small edge models (SmolLM2-135M primary,
FunctionGemma-270M switchable).

Training uses Unsloth's FastLanguageModel + LoRA and the *same* masked
examples produced by data_pipeline.py (completion-only loss on the
serialized '{"plan": n}' target), so the masking/truncation behaviour
under training is exactly what the unit tests verify. The model input
is the prompt only — never the id or the target.

Modes:
  --dry-run   Load data + tokenizer, build the masked dataset, print the
              full resolved config and pipeline stats. Needs only
              `transformers` (no Unsloth, no GPU). This is the mode that
              runs on CPU-only machines like this VM.
  (default)   Real training. Preflight checks run first and fail with a
              precise, actionable message (exit code 2) if Unsloth is not
              installed or no CUDA GPU is present — Unsloth does not
              support CPU training.

Examples:
  python train_unsloth.py --dry-run --train-file data/toy_train.jsonl
  python train_unsloth.py --model functiongemma-270m --train-file real_train.jsonl --output-dir runs/fg1
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from common import load_jsonl  # noqa: E402
from data_pipeline import build_dataset, load_hf_tokenizer  # noqa: E402

MODELS = json.loads((HERE / "models.json").read_text(encoding="utf-8"))


def parse_args(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--model", default="smollm2-135m", choices=sorted(MODELS),
                   help="model key from models.json (default: smollm2-135m)")
    p.add_argument("--model-id", default=None,
                   help="override the HF model id directly (skips models.json)")
    p.add_argument("--train-file", required=True, help="training JSONL (id/prompt/target)")
    p.add_argument("--output-dir", default="runs/run1", help="checkpoint output directory")
    p.add_argument("--max-len", type=int, default=1024, help="max tokenized sequence length")
    p.add_argument("--truncation-policy", default="drop", choices=("drop", "error"),
                   help="'drop' = drop+count over-length records (default); 'error' = fail loudly")
    p.add_argument("--epochs", type=float, default=3.0)
    p.add_argument("--learning-rate", type=float, default=2e-4)
    p.add_argument("--batch-size", type=int, default=4)
    p.add_argument("--grad-accum", type=int, default=4)
    p.add_argument("--lora-r", type=int, default=16)
    p.add_argument("--lora-alpha", type=int, default=16)
    p.add_argument("--seed", type=int, default=1234)
    p.add_argument("--dry-run", action="store_true",
                   help="print resolved config + pipeline stats and exit (no Unsloth/GPU needed)")
    return p.parse_args(argv)


def resolved_config(args) -> dict:
    return {
        "model_key": args.model,
        "model_id": args.model_id or MODELS[args.model]["hf_id"],
        "train_file": args.train_file,
        "output_dir": args.output_dir,
        "max_len": args.max_len,
        "truncation_policy": args.truncation_policy,
        "epochs": args.epochs,
        "learning_rate": args.learning_rate,
        "batch_size": args.batch_size,
        "grad_accum": args.grad_accum,
        "lora_r": args.lora_r,
        "lora_alpha": args.lora_alpha,
        "seed": args.seed,
        "loss": "completion-only (prompt tokens masked with -100, see data_pipeline.py)",
    }


def preflight_training() -> str | None:
    """Return a precise blocker message, or None if training can proceed."""
    try:
        import unsloth  # noqa: F401
    except ImportError:
        return (
            "BLOCKED: the 'unsloth' package is not installed in this environment. "
            "Install the training stack on a CUDA machine with: "
            "pip install -r requirements-train.txt"
        )
    try:
        import torch
    except ImportError:
        return "BLOCKED: 'torch' is not installed. Install with: pip install -r requirements-train.txt"
    if not torch.cuda.is_available():
        return (
            "BLOCKED: no CUDA GPU is visible (torch.cuda.is_available() is False). "
            "Unsloth training requires a CUDA GPU; this machine is CPU-only, so the "
            "training harness is setup-only here. The data pipeline (--dry-run) and "
            "the CPU evaluation harness (eval_cpu.py) do run on this machine."
        )
    return None


def main(argv=None) -> int:
    args = parse_args(argv)
    config = resolved_config(args)

    records = load_jsonl(args.train_file)
    tokenizer = load_hf_tokenizer(config["model_id"])
    examples, stats = build_dataset(
        records, tokenizer, max_len=args.max_len, policy=args.truncation_policy
    )

    if args.dry_run:
        print(json.dumps({"config": config, "pipeline": stats.to_dict()}, indent=2))
        if examples:
            first = examples[0]
            n_masked = sum(1 for x in first["labels"] if x == -100)
            print(f"# example[0] id={first['id']} tokens={len(first['input_ids'])} "
                  f"masked={n_masked} supervised={len(first['input_ids']) - n_masked}")
        return 0

    blocker = preflight_training()
    if blocker:
        print(blocker, file=sys.stderr)
        return 2

    # --- Real training path (CUDA machine only; not exercised on this VM) ---
    import torch  # noqa: F401  (presence guaranteed by preflight)
    from datasets import Dataset
    from transformers import TrainingArguments
    from trl import SFTTrainer
    from unsloth import FastLanguageModel

    model, hf_tokenizer = FastLanguageModel.from_pretrained(
        model_name=config["model_id"],
        max_seq_length=args.max_len,
        load_in_4bit=False,
    )
    model = FastLanguageModel.get_peft_model(
        model,
        r=args.lora_r,
        lora_alpha=args.lora_alpha,
        target_modules=["q_proj", "k_proj", "v_proj", "o_proj",
                        "gate_proj", "up_proj", "down_proj"],
        lora_dropout=0.0,
        bias="none",
        use_gradient_checkpointing="unsloth",
        random_state=args.seed,
    )
    dataset = Dataset.from_list(
        [{"input_ids": e["input_ids"], "labels": e["labels"]} for e in examples]
    )
    trainer = SFTTrainer(
        model=model,
        tokenizer=hf_tokenizer,
        train_dataset=dataset,
        args=TrainingArguments(
            output_dir=args.output_dir,
            num_train_epochs=args.epochs,
            per_device_train_batch_size=args.batch_size,
            gradient_accumulation_steps=args.grad_accum,
            learning_rate=args.learning_rate,
            lr_scheduler_type="linear",
            warmup_steps=3,
            logging_steps=1,
            save_strategy="no",
            seed=args.seed,
            report_to=[],
        ),
    )
    trainer.train()
    model.save_pretrained(args.output_dir)
    hf_tokenizer.save_pretrained(args.output_dir)
    print(f"saved LoRA adapter + tokenizer to {args.output_dir}")
    print(json.dumps({"pipeline": stats.to_dict()}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
