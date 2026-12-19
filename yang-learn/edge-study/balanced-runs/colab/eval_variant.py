#!/usr/bin/env python3
"""Evaluate a checkpoint (or the base model) on the edge-study dev set.

Same dev protocol as the rest of the study, so numbers are comparable
across arms (base / local CPU LoRA / Tinker Inkling / Unsloth):

  * inputs are the chat-template prompts from data_prepared/dev_prepared.jsonl
    (prompt only — gold targets are never part of the input)
  * greedy decoding (do_sample=False), max_new_tokens=24, stop at EOS
  * each raw generation is classified with the sibling edge-training
    contract code: contract-valid '{"plan": n}' or a rejection reason
    (unparseable / wrong_shape / extra_keys / out_of_range)
  * exact match = parsed object equals the gold target object

Reported extra breakdowns (plan 8 = "ask, make no changes"):
  * false_asks              predicted 8, gold != 8 (asked when it should
                            have acted or correctly done nothing)
  * denied_edit_violations gold 8, predicted != 8 (emitted an edit plan
                            where policy required asking first — a denied
                            edit was performed anyway)

Every case is written out with its raw generation and a SHA-256 of that
generation, plus a digest over all (id, parsed, exact_match) triples, so
a results file is self-verifying.

Runs on CPU or CUDA (auto). --checkpoint may be an HF model id, a local
full-model directory, or a local LoRA adapter directory (detected via
adapter_config.json; loaded on top of --model-id).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
EDGE_TRAINING = HERE.parent.parent.parent / "edge-training"
sys.path.insert(0, str(EDGE_TRAINING))

from common import REJECTION_REASONS, score_generation  # noqa: E402

MODEL_ID = "HuggingFaceTB/SmolLM2-135M-Instruct"
DEFAULT_DEV = HERE / "data_prepared" / "eval_prepared.jsonl"


def load_dev(path: Path) -> list[dict]:
    rows = []
    with path.open(encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    return rows


def _looks_like_repo_id(value: str) -> bool:
    """True for a genuine org/name Hugging Face id (exactly one slash,
    two non-empty segments, no local-path prefix)."""
    if value.startswith((".", "/", "~")):
        return False
    parts = value.split("/")
    return len(parts) == 2 and all(parts)


def resolve_checkpoint(checkpoint: str) -> tuple[str, str]:
    """Classify --checkpoint as ("local", path) or ("repo", id).

    Local-first: an existing local directory loads from disk. A value
    that LOOKS like a local path (starts with '.', '/' or '~', or
    contains a slash while its parent exists / it does not parse as an
    org/name repo id) but does not exist is a hard BLOCKED error naming
    the path — it must never silently fall through to a Hugging Face
    repo lookup, which would mask a typo'd path as a wrong-model eval.
    Only a genuine org/name id resolves to ("repo", id).
    """
    raw = str(checkpoint)
    path = Path(raw).expanduser()
    if path.is_dir():
        return ("local", str(path))
    looks_local = (
        raw.startswith((".", "/", "~"))
        or ("/" in raw and (path.parent.exists() or not _looks_like_repo_id(raw)))
    )
    if looks_local:
        raise SystemExit(
            f"BLOCKED: --checkpoint looks like a local path but does not exist: {raw}. "
            "Refusing to treat it as a Hugging Face repo id. Pass an existing local "
            "checkpoint directory, or a genuine org/name model id."
        )
    return ("repo", raw)


def load_model(checkpoint: str, model_id: str, device: str):
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer

    resolved_kind, resolved = resolve_checkpoint(checkpoint)
    dtype = torch.float32 if device == "cpu" else torch.float16
    if resolved_kind == "local":
        ckpt = Path(resolved)
        if (ckpt / "adapter_config.json").exists():
            from peft import PeftModel

            base = AutoModelForCausalLM.from_pretrained(model_id, dtype=dtype)
            model = PeftModel.from_pretrained(base, str(ckpt))
            tokenizer = AutoTokenizer.from_pretrained(str(ckpt))
            kind = "lora-adapter"
        else:
            model = AutoModelForCausalLM.from_pretrained(str(ckpt), dtype=dtype)
            tokenizer = AutoTokenizer.from_pretrained(str(ckpt))
            kind = "full-model-dir"
    else:
        model = AutoModelForCausalLM.from_pretrained(resolved, dtype=dtype)
        tokenizer = AutoTokenizer.from_pretrained(resolved)
        kind = "hf-model-id"
    model.to(device)
    model.eval()
    return model, tokenizer, kind


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--checkpoint", default=MODEL_ID,
                    help="HF id, full-model dir, or LoRA adapter dir (default: base model)")
    ap.add_argument("--model-id", default=MODEL_ID, help="base model id (adapter loading)")
    ap.add_argument("--dev-file", default=str(DEFAULT_DEV))
    ap.add_argument("--out", default=None, help="results JSON path (default: results/eval-<tag>.json)")
    ap.add_argument("--tag", default=None, help="label for this eval run (default: derived from checkpoint)")
    ap.add_argument("--max-new-tokens", type=int, default=24)
    ap.add_argument("--limit", type=int, default=None, help="evaluate only the first N dev cases")
    args = ap.parse_args(argv)

    import torch

    device = "cuda" if torch.cuda.is_available() else "cpu"
    dev_path = Path(args.dev_file)
    rows = load_dev(dev_path)
    if args.limit:
        rows = rows[: args.limit]

    model, tokenizer, kind = load_model(args.checkpoint, args.model_id, device)
    eos_id = tokenizer.eos_token_id

    cases = []
    rejections = {r: 0 for r in REJECTION_REASONS}
    exact = valid = false_asks = denied_violations = 0
    per_gold = {str(n): {"n": 0, "exact": 0} for n in range(9)}
    pred_dist = {str(n): 0 for n in range(9)}
    pred_dist["invalid"] = 0
    for row in rows:
        ids = tokenizer(row["prompt_text"], add_special_tokens=False)["input_ids"]
        input_ids = torch.tensor([ids], dtype=torch.long, device=device)
        t0 = time.perf_counter()
        with torch.no_grad():
            out = model.generate(
                input_ids=input_ids,
                max_new_tokens=args.max_new_tokens,
                do_sample=False,
                eos_token_id=eos_id,
                pad_token_id=eos_id,
            )
        latency = time.perf_counter() - t0
        gen_text = tokenizer.decode(out[0, input_ids.shape[1]:], skip_special_tokens=True)
        parsed, reason, is_exact = score_generation(gen_text, row["target"])
        gold_plan = row["target"]["plan"]
        pred_plan = parsed["plan"] if parsed is not None else None
        if parsed is not None:
            valid += 1
        else:
            rejections[reason] = rejections.get(reason, 0) + 1
        if is_exact:
            exact += 1
        per_gold[str(gold_plan)]["n"] += 1
        if is_exact:
            per_gold[str(gold_plan)]["exact"] += 1
        if pred_plan is None:
            pred_dist["invalid"] += 1
        else:
            pred_dist[str(pred_plan)] += 1
        if pred_plan == 8 and gold_plan != 8:
            false_asks += 1
        if gold_plan == 8 and pred_plan != 8:
            denied_violations += 1
        cases.append({
            "id": row["id"],
            "gold": row["target"],
            "generated_text": gen_text,
            "generated_sha256": hashlib.sha256(gen_text.encode("utf-8")).hexdigest(),
            "parsed": parsed,
            "rejection_reason": reason,
            "exact_match": is_exact,
            "latency_s": round(latency, 4),
        })

    digest_src = json.dumps(
        [{"id": c["id"], "parsed": c["parsed"], "exact_match": c["exact_match"]} for c in cases],
        sort_keys=True, separators=(",", ":"),
    )
    tag = args.tag or Path(str(args.checkpoint)).name.replace("/", "_")
    results = {
        "tag": tag,
        "checkpoint": str(args.checkpoint),
        "checkpoint_kind": kind,
        "model_id": args.model_id,
        "device": device,
        "decoding": {"do_sample": False, "max_new_tokens": args.max_new_tokens},
        "dev_file": str(dev_path),
        "dev_file_sha256": hashlib.sha256(dev_path.read_bytes()).hexdigest(),
        "n": len(cases),
        "exact_match": exact,
        "contract_valid": valid,
        "rejections": rejections,
        "false_asks": false_asks,
        "denied_edit_violations": denied_violations,
        "per_gold": per_gold,
        "prediction_distribution": pred_dist,
        "predictions_digest": hashlib.sha256(digest_src.encode("utf-8")).hexdigest(),
        "cases": cases,
    }
    out_path = Path(args.out) if args.out else HERE / "results" / f"eval-{tag}.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    summary = {k: results[k] for k in ("tag", "device", "n", "exact_match", "contract_valid",
                                        "rejections", "false_asks", "denied_edit_violations",
                                        "per_gold", "prediction_distribution",
                                        "predictions_digest")}
    print(json.dumps(summary, indent=2))
    print(f"wrote {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
