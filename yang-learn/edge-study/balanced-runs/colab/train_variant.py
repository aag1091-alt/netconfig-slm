#!/usr/bin/env python3
"""Unsloth training script for the edge-study SmolLM2-135M retrain.

Consumes the prepared dataset produced by prep_data.py
(data_prepared/train_prepared.jsonl: chat-template prompt tokens masked
with -100, completion '{"plan": n}' + EOS supervised) and fine-tunes
HuggingFaceTB/SmolLM2-135M-Instruct with Unsloth FastLanguageModel +
LoRA + TRL SFTTrainer, ONE epoch, fixed seed.

Comparability with the study's other arms (local CPU LoRA run, Tinker
Inkling comparison): same frozen 768 train records, same prepared
tokenization/masks as verified by prep_data.py, same plan contract, same
dev protocol (eval_unsloth.py). Config ALIGNED to the study CPU run's
run_config.json (which landed on this branch after this package was
first drafted): LoRA r=16 / alpha=32, LR 1e-3 linear to 0, no warmup,
grad clip 1.0, effective batch 16 (4 x 4), max_len 320, seed 1234.

Modes:
  --dry-run   Validate the prepared data + resolved config on CPU and
              exit 0. Needs only `transformers`/`datasets`-free stdlib +
              tokenizer; NO unsloth import, NO CUDA.
  (default)   Real training. Preflight runs BEFORE importing unsloth:
              if torch is missing, or no CUDA GPU is visible, it prints
              ONE precise blocker line to stderr and exits 2 — no stack
              trace. Unsloth does not support CPU training; on this VM
              (no GPU) only --dry-run can run.

After training, the LoRA adapter + tokenizer are saved to --output-dir
together with run_manifest.json (resolved config, seed, prepared-data
sha256), ready for eval_unsloth.py --checkpoint <output-dir>.

Version assumption (unsloth is NOT installed on this VM, so this is
written against the documented API, not an importable package):
unsloth 2025.x — FastLanguageModel.from_pretrained /
FastLanguageModel.get_peft_model — with trl >= 0.19 SFTTrainer /
SFTConfig accepting a pre-tokenized dataset (input_ids + labels) and an
explicit data_collator. See README.md.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

MODEL_ID = "HuggingFaceTB/SmolLM2-135M-Instruct"
DEFAULT_TRAIN = HERE / "data_prepared" / "train_prepared.jsonl"
TARGET_MODULES = ["q_proj", "k_proj", "v_proj", "o_proj",
                  "gate_proj", "up_proj", "down_proj"]


def parse_args(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--train-file", default=str(DEFAULT_TRAIN),
                   help="prepared train JSONL from prep_data_variant.py")
    p.add_argument("--model-id", default=MODEL_ID)
    p.add_argument("--output-dir", default=str(HERE / "runs" / "unsloth-smollm2-135m-balanced"))
    p.add_argument("--max-len", type=int, default=384,
                   help="variant data; verified max full length: 350 (320 would truncate 430 records)")
    p.add_argument("--epochs", type=float, default=1.0)
    p.add_argument("--learning-rate", type=float, default=1e-3)
    p.add_argument("--batch-size", type=int, default=4)
    p.add_argument("--grad-accum", type=int, default=4,
                   help="effective batch = batch-size x grad-accum = 16")
    p.add_argument("--lora-r", type=int, default=16)
    p.add_argument("--lora-alpha", type=int, default=32)
    p.add_argument("--seed", type=int, default=1234)
    p.add_argument("--dry-run", action="store_true",
                   help="validate data + config on CPU and exit (no unsloth/CUDA)")
    return p.parse_args(argv)


def resolved_config(args) -> dict:
    return {
        "model_id": args.model_id,
        "train_file": str(args.train_file),
        "train_file_sha256": hashlib.sha256(Path(args.train_file).read_bytes()).hexdigest()
        if Path(args.train_file).exists() else None,
        "output_dir": str(args.output_dir),
        "max_len": args.max_len,
        "epochs": args.epochs,
        "learning_rate": args.learning_rate,
        "lr_scheduler_type": "linear",
        "warmup_steps": 0,
        "max_grad_norm": 1.0,
        "batch_size": args.batch_size,
        "grad_accum": args.grad_accum,
        "effective_batch": args.batch_size * args.grad_accum,
        "lora_r": args.lora_r,
        "lora_alpha": args.lora_alpha,
        "lora_dropout": 0.0,
        "target_modules": TARGET_MODULES,
        "seed": args.seed,
        "loss": "completion-only (prompt tokens -100; '{\"plan\": n}' + EOS supervised)",
        "load_in_4bit": False,
    }


def select_precision(capability, bf16_supported):
    """Pick the training precision for the visible CUDA device.

    Pure function (unit-testable without a GPU). `capability` is the
    (major, minor) tuple from torch.cuda.get_device_capability, or None
    when no device is visible (returns None). bf16 requires Ampere+
    (CC >= 8.0) or an explicit torch bf16-support report; pre-Ampere
    parts (e.g. the Turing T4, CC 7.5) must train in fp16 — Unsloth's
    default bf16 load is rejected there at startup.
    """
    if capability is None:
        return None
    if tuple(capability) >= (8, 0) or bf16_supported:
        return {"precision": "bf16", "load_dtype": "bfloat16", "sft_bf16": True, "sft_fp16": False}
    return {"precision": "fp16", "load_dtype": "float16", "sft_bf16": False, "sft_fp16": True}


def load_prepared(path: str) -> list[dict]:
    rows = []
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    return rows


def validate_prepared(rows: list[dict], max_len: int) -> dict:
    """CPU-side sanity checks shared by --dry-run and the real run."""
    assert rows, "prepared train file is empty"
    max_seen = 0
    supervised = 0
    for row in rows:
        ids, labels = row["input_ids"], row["labels"]
        assert len(ids) == len(labels), f"{row['id']}: input_ids/labels length mismatch"
        assert len(ids) <= max_len, f"{row['id']}: {len(ids)} tokens > max_len {max_len}"
        n_sup = sum(1 for x in labels if x != -100)
        assert n_sup == row["completion_len"], f"{row['id']}: supervised count mismatch"
        assert labels[: row["prompt_len"]] == [-100] * row["prompt_len"], f"{row['id']}: prompt not fully masked"
        assert labels[row["prompt_len"]:] == ids[row["prompt_len"]:], f"{row['id']}: completion labels != input ids"
        max_seen = max(max_seen, len(ids))
        supervised += n_sup
    return {"records": len(rows), "max_tokens_seen": max_seen, "supervised_tokens_total": supervised}


def preflight_training() -> str | None:
    """Return a one-line blocker message, or None if training can proceed.

    Runs BEFORE any unsloth import so a CPU-only machine gets a clean,
    precise refusal instead of an import-time stack trace.
    """
    try:
        import torch
    except ImportError:
        return ("BLOCKED: 'torch' is not installed in this environment. "
                "On a CUDA machine install the training stack with: "
                "pip install unsloth trl peft accelerate datasets")
    if not torch.cuda.is_available():
        return ("BLOCKED: no CUDA GPU is visible (torch.cuda.is_available() is False). "
                "Unsloth training requires a CUDA GPU; this machine is CPU-only. "
                "Run this script on a free CUDA GPU (e.g. a Colab T4) — see README.md. "
                "The --dry-run mode and eval_variant.py do run here.")
    return None


def main(argv=None) -> int:
    args = parse_args(argv)
    config = resolved_config(args)

    if not Path(args.train_file).exists():
        print(f"BLOCKED: prepared train file not found: {args.train_file}. "
              f"Run prep_data_variant.py first.", file=sys.stderr)
        return 2
    rows = load_prepared(args.train_file)
    stats = validate_prepared(rows, args.max_len)

    if args.dry_run:
        print(json.dumps({"mode": "dry-run", "config": config, "dataset": stats}, indent=2))
        print("dry-run OK: data + config valid; no CUDA required for this mode.")
        return 0

    blocker = preflight_training()
    if blocker:
        print(blocker, file=sys.stderr)
        return 2

    # --- Real training path (CUDA machine only; NOT exercised on this VM) ---
    import torch  # noqa: F401  (presence guaranteed by preflight)
    from datasets import Dataset
    from trl import SFTConfig, SFTTrainer
    from unsloth import FastLanguageModel

    gpu_name = torch.cuda.get_device_name(0)
    capability = torch.cuda.get_device_capability(0)
    sel = select_precision(capability, torch.cuda.is_bf16_supported())
    precision_line = (
        f"[train_unsloth] GPU: {gpu_name} | compute capability: "
        f"{capability[0]}.{capability[1]} | precision: {sel['precision']}"
    )
    if sel["precision"] == "fp16":
        precision_line += " (bf16 unsupported on pre-Ampere GPU)"
    print(precision_line)

    model, tokenizer = FastLanguageModel.from_pretrained(
        model_name=args.model_id,
        max_seq_length=args.max_len,
        dtype=sel["load_dtype"],
        load_in_4bit=False,
    )
    model = FastLanguageModel.get_peft_model(
        model,
        r=args.lora_r,
        lora_alpha=args.lora_alpha,
        target_modules=TARGET_MODULES,
        lora_dropout=0.0,
        bias="none",
        use_gradient_checkpointing="unsloth",
        random_state=args.seed,
    )

    dataset = Dataset.from_list(
        [{"input_ids": r["input_ids"], "labels": r["labels"]} for r in rows]
    )
    pad_id = tokenizer.pad_token_id if tokenizer.pad_token_id is not None else tokenizer.eos_token_id

    def collate(features):
        maxlen = max(len(f["input_ids"]) for f in features)
        input_ids, labels, attn = [], [], []
        for f in features:
            ids, lab = list(f["input_ids"]), list(f["labels"])
            pad = maxlen - len(ids)
            input_ids.append(ids + [pad_id] * pad)
            labels.append(lab + [-100] * pad)
            attn.append([1] * len(ids) + [0] * pad)
        return {
            "input_ids": torch.tensor(input_ids, dtype=torch.long),
            "labels": torch.tensor(labels, dtype=torch.long),
            "attention_mask": torch.tensor(attn, dtype=torch.long),
        }

    trainer = SFTTrainer(
        model=model,
        processing_class=tokenizer,
        train_dataset=dataset,
        data_collator=collate,
        args=SFTConfig(
            output_dir=args.output_dir,
            num_train_epochs=args.epochs,
            per_device_train_batch_size=args.batch_size,
            gradient_accumulation_steps=args.grad_accum,
            learning_rate=args.learning_rate,
            lr_scheduler_type=config["lr_scheduler_type"],
            warmup_steps=config["warmup_steps"],
            max_grad_norm=config["max_grad_norm"],
            logging_steps=1,
            save_strategy="no",
            seed=args.seed,
            bf16=sel["sft_bf16"],
            fp16=sel["sft_fp16"],
            report_to=[],
            packing=False,
        ),
    )
    trainer.train()

    out = Path(args.output_dir)
    out.mkdir(parents=True, exist_ok=True)
    model.save_pretrained(str(out))
    tokenizer.save_pretrained(str(out))
    manifest = {
        "config": config,
        "dataset": stats,
        "framework": "unsloth FastLanguageModel + trl SFTTrainer",
        "gpu": {"name": gpu_name, "compute_capability": list(capability)},
        "precision": sel,
    }
    (out / "run_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"saved LoRA adapter + tokenizer + run_manifest.json to {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
