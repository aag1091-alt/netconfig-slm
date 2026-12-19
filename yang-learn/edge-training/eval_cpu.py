#!/usr/bin/env python3
"""CPU-only evaluation harness.

Loads a base model or a trained checkpoint from Hugging Face / a local
path and runs greedy generation for every case in a dev JSONL file,
logging per-case latency and peak memory. The device is pinned to CPU —
there are no CUDA code paths in this file.

Every output is validated against the study contract (exactly
{"plan": n}, integer n in [0, 8]); invalid outputs are counted by
rejection reason (unparseable / wrong_shape / extra_keys /
out_of_range) in the results JSON.

Memory metric: peak resident set size of the process
(``resource.getrusage(RUSAGE_SELF).ru_maxrss``), sampled after each case;
it is a high-water mark, so the summary value is the process peak.

Output: a results JSON with per-case entries and aggregate stats
(schema produced by common.summarize / common.EvalSummary.to_dict).

Example:
  python eval_cpu.py --model HuggingFaceTB/SmolLM2-135M-Instruct \
      --dev-file data/toy_dev.jsonl --output results_smollm2_base.json
"""

from __future__ import annotations

import argparse
import json
import resource
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from common import ScoredCase, load_jsonl, score_generation, summarize  # noqa: E402
from data_pipeline import render_model_input  # noqa: E402

MODELS = json.loads((HERE / "models.json").read_text(encoding="utf-8"))


def peak_rss_mb() -> float:
    # ru_maxrss is KiB on Linux.
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024.0


def parse_args(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--model", default="smollm2-135m",
                   help="model key from models.json, a HF model id, or a local checkpoint path")
    p.add_argument("--dev-file", required=True, help="dev JSONL (id/prompt/target)")
    p.add_argument("--output", default="results.json", help="results JSON output path")
    p.add_argument("--max-new-tokens", type=int, default=128)
    p.add_argument("--limit", type=int, default=None, help="evaluate only the first N cases")
    p.add_argument("--threads", type=int, default=None, help="torch CPU threads (default: torch default)")
    return p.parse_args(argv)


def resolve_model_id(model_arg: str) -> str:
    return MODELS[model_arg]["hf_id"] if model_arg in MODELS else model_arg


def main(argv=None) -> int:
    args = parse_args(argv)
    model_id = resolve_model_id(args.model)
    records = load_jsonl(args.dev_file)
    if args.limit:
        records = records[: args.limit]

    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer

    torch.set_grad_enabled(False)
    if args.threads:
        torch.set_num_threads(args.threads)

    tokenizer = AutoTokenizer.from_pretrained(model_id)
    model = AutoModelForCausalLM.from_pretrained(model_id, dtype=torch.bfloat16)
    model.to("cpu")
    model.eval()

    cases: list[ScoredCase] = []
    for rec in records:
        # Model input is the prompt only — never the id or the target.
        prompt_ids = tokenizer(render_model_input(rec), add_special_tokens=False)["input_ids"]
        if tokenizer.bos_token_id is not None:
            prompt_ids = [tokenizer.bos_token_id] + prompt_ids
        input_ids = torch.tensor([prompt_ids], dtype=torch.long, device="cpu")
        start = time.perf_counter()
        out = model.generate(
            input_ids,
            max_new_tokens=args.max_new_tokens,
            do_sample=False,
            eos_token_id=tokenizer.eos_token_id,
            pad_token_id=tokenizer.eos_token_id,
        )
        latency = time.perf_counter() - start
        generated = tokenizer.decode(out[0, input_ids.shape[1]:], skip_special_tokens=True)
        parsed, reason, exact = score_generation(generated, rec.target)
        cases.append(ScoredCase(
            id=rec.id,
            latency_s=latency,
            peak_rss_mb=peak_rss_mb(),
            generated_text=generated,
            parsed=parsed,
            contract_valid=reason is None,
            rejection_reason=reason,
            exact_match=exact,
        ))
        print(f"{rec.id}: {latency:.2f}s valid={reason is None} "
              f"reason={reason} exact={exact}", flush=True)

    summary = summarize(cases)
    results = {
        "model": model_id,
        "device": "cpu",
        "dev_file": str(args.dev_file),
        "max_new_tokens": args.max_new_tokens,
        **summary.to_dict(),
    }
    Path(args.output).write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(json.dumps({k: results[k] for k in
                      ("n", "contract_valid_rate", "exact_match_rate", "rejections",
                       "mean_latency_s", "peak_rss_mb")}, indent=2))
    print(f"wrote {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
