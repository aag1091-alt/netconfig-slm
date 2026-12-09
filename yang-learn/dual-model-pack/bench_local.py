#!/usr/bin/env python3
"""Local bench214 generation for an MLX model + LoRA adapter.

Arm B counterpart of tinker-bench/sample_bench.py: same pinned
protocol, local weights instead of the Tinker sampler.

  * input: ONLY yang-learn/tinker-bench/bench214/benchmark.jsonl
    (206 unsealed cases). The sibling held_out.jsonl is SEALED —
    this script hard-refuses any input path whose filename contains
    "held_out", and refuses any input that is not named
    benchmark.jsonl.
  * prompt: a single user message carrying the record's "prompt"
    text, rendered with the base model's chat template (training
    used the same single-user-message shape, no system message).
  * greedy decoding (temp 0.0), seed 1234, max_tokens 768.
  * output rows match gens_bench214_v143.jsonl exactly:
    {"id", "family", "set", "generated", "stopped_cleanly",
     "stopped_on_eos", "stop_reason", "parse", "output_tokens"}
    with set="benchmark" for every row.

Score the output with the existing scorer (run from the repo root):

  python3 yang-learn/score_bench.py <gens.jsonl> [out.json]

Resumable: ids already present in --out are skipped; each finished
generation is appended immediately.

Usage (on the M5 Mac, after a training run — see RUN_MLX.md):
  python3 bench_local.py \
      --model mlx-community/Llama-3.2-3B-Instruct-4bit \
      --adapter-path ~/workspace/mlx-runs/<run>/adapters \
      --out ~/workspace/mlx-runs/<run>/gens_bench214.jsonl

Requires mlx-lm (pip install mlx-lm). Generation is NOT run at pack
build time; this file ships syntax-checked only.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

YANG_LEARN = Path(__file__).resolve().parent.parent
DEFAULT_INPUT = YANG_LEARN / "tinker-bench" / "bench214" / "benchmark.jsonl"
SEED = 1234
MAX_TOKENS = 768


def refuse_sealed(path: Path) -> None:
    name = path.name.lower()
    if "held_out" in name or "heldout" in name:
        print(
            f"REFUSED: {path} is a sealed holdout file. "
            "bench_local.py generates on the unsealed bench214 "
            "benchmark.jsonl only.",
            file=sys.stderr,
        )
        raise SystemExit(2)
    if name != "benchmark.jsonl":
        print(
            f"REFUSED: input must be bench214/benchmark.jsonl, got {path}",
            file=sys.stderr,
        )
        raise SystemExit(2)


def greedy_generate(generate_fn, model, tokenizer, prompt_text, max_tokens):
    """Greedy generation across mlx-lm API versions.

    Newer mlx-lm takes a sampler (make_sampler(temp=0.0) is greedy);
    older versions took temp= directly. Greedy + the global
    mx.random.seed(1234) set in main() gives the pinned protocol.
    """
    try:
        from mlx_lm.sample_utils import make_sampler

        return generate_fn(
            model,
            tokenizer,
            prompt=prompt_text,
            max_tokens=max_tokens,
            sampler=make_sampler(temp=0.0),
            verbose=False,
        )
    except (ImportError, TypeError):
        return generate_fn(
            model,
            tokenizer,
            prompt=prompt_text,
            max_tokens=max_tokens,
            temp=0.0,
            verbose=False,
        )


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--model", required=True,
                    help="HF id or local path of the (quantized) base model")
    ap.add_argument("--adapter-path", default=None,
                    help="MLX LoRA adapter directory (omit for base model)")
    ap.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--max-tokens", type=int, default=MAX_TOKENS)
    ap.add_argument("--seed", type=int, default=SEED)
    args = ap.parse_args()

    refuse_sealed(args.input)

    # Imported here so the refusal checks and --help work on machines
    # without mlx-lm installed.
    import mlx.core as mx
    from mlx_lm import generate, load

    mx.random.seed(args.seed)

    records = [
        json.loads(line)
        for line in args.input.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]

    done: set[str] = set()
    if args.out.exists():
        for line in args.out.read_text(encoding="utf-8").splitlines():
            if line.strip():
                done.add(json.loads(line)["id"])

    model, tokenizer = load(args.model, adapter_path=args.adapter_path)
    eos_id = tokenizer.eos_token_id

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with open(args.out, "a", encoding="utf-8") as out_fh:
        for rec in records:
            if rec["id"] in done:
                continue
            messages = [{"role": "user", "content": rec["prompt"]}]
            if tokenizer.chat_template is not None:
                prompt_text = tokenizer.apply_chat_template(
                    messages, add_generation_prompt=True, tokenize=False
                )
            else:
                prompt_text = rec["prompt"]
            generated = greedy_generate(
                generate, model, tokenizer, prompt_text, args.max_tokens
            )
            out_tokens = len(tokenizer.encode(generated))
            stopped_on_eos = out_tokens < args.max_tokens
            row = {
                "id": rec["id"],
                "family": rec["family"],
                "set": "benchmark",
                "generated": generated,
                "stopped_cleanly": stopped_on_eos,
                "stopped_on_eos": stopped_on_eos,
                "stop_reason": "stop" if stopped_on_eos else "length",
                "parse": "stop_sequence" if stopped_on_eos else "length",
                "output_tokens": out_tokens,
            }
            out_fh.write(json.dumps(row, ensure_ascii=False) + "\n")
            out_fh.flush()
            done.add(rec["id"])
            print(f"{rec['id']}: {out_tokens} tokens", file=sys.stderr)

    print(f"generations in {args.out}: {len(done)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
