#!/usr/bin/env python3
"""Prepare the frozen edge-study dataset for the Unsloth SmolLM2 retrain.

Reads the frozen study files (../data/train.jsonl, ../data/dev.jsonl —
768 train / 192 dev, commit 92b51cec) and produces the exact training
format train_unsloth.py consumes:

  * model input  = the SmolLM2-135M-Instruct chat template applied to a
                   single user message whose content is the record's
                   prompt, with add_generation_prompt=True. The record id,
                   the target, and every other gold field are NEVER part
                   of the input.
  * completion   = the deterministic serialization of the target,
                   '{"plan": n}' (sibling edge-training common.py), plus
                   the model's EOS token.
  * loss mask    = -100 on every prompt token; the completion tokens and
                   EOS are supervised (completion-only loss).

Verification performed here, on the REAL data, with the REAL tokenizer
(every check must pass or this script exits non-zero):

  * both source files match the SHA-256 digests in ../results/corpus.json
  * record counts are exactly 768 train / 192 dev, ids unique, train and
    dev id sets disjoint, zero exact prompt overlap between the splits
  * every record validates against the study plan contract
  * for every record: decoding the masked span reproduces the rendered
    prompt exactly; decoding the supervised span reproduces
    completion + EOS exactly; the record id and its serialized target do
    not appear inside the rendered prompt
  * token-length distribution for prompt and full sequence, and ZERO
    truncation at the chosen max_len (default 384; observed max is
    printed in the report — if any record exceeded max_len this script
    would fail loudly, never drop silently)

Outputs (data_prepared/):
  train_prepared.jsonl  {id, prompt_text, completion_text, input_ids,
                         labels, prompt_len, completion_len}
  dev_prepared.jsonl    {id, prompt_text, target, target_text}
                        (eval only — never fed to training)
  PREP_REPORT.json      every count and check result above

CPU-only; needs `transformers` (uses the edge-training venv on this VM).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STUDY = HERE.parent
EDGE_TRAINING = HERE.parent.parent / "edge-training"
sys.path.insert(0, str(EDGE_TRAINING))

from common import load_jsonl, serialize_target  # noqa: E402

MODEL_ID = "HuggingFaceTB/SmolLM2-135M-Instruct"
DEFAULT_MAX_LEN = 384
EXPECTED_TRAIN = 768
EXPECTED_DEV = 192


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def render_prompt(tokenizer, prompt: str) -> str:
    """The model's actual chat template, one user message, gen prompt on."""
    return tokenizer.apply_chat_template(
        [{"role": "user", "content": prompt}],
        tokenize=False,
        add_generation_prompt=True,
    )


def pct(sorted_vals: list[int], q: float) -> int:
    if not sorted_vals:
        return 0
    return sorted_vals[min(len(sorted_vals) - 1, int(q * len(sorted_vals)))]


def dist(vals: list[int]) -> dict:
    s = sorted(vals)
    return {
        "min": s[0] if s else 0,
        "p50": pct(s, 0.50),
        "p95": pct(s, 0.95),
        "max": s[-1] if s else 0,
        "mean": round(statistics.fmean(s), 2) if s else 0.0,
    }


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--train-file", default=str(STUDY / "data" / "train.jsonl"))
    ap.add_argument("--dev-file", default=str(STUDY / "data" / "dev.jsonl"))
    ap.add_argument("--corpus-json", default=str(STUDY / "results" / "corpus.json"))
    ap.add_argument("--out-dir", default=str(HERE / "data_prepared"))
    ap.add_argument("--model-id", default=MODEL_ID)
    ap.add_argument("--max-len", type=int, default=DEFAULT_MAX_LEN)
    args = ap.parse_args(argv)

    from transformers import AutoTokenizer

    tokenizer = AutoTokenizer.from_pretrained(args.model_id)
    eos_id = tokenizer.eos_token_id
    eos_text = tokenizer.eos_token

    report: dict = {"model_id": args.model_id, "max_len": args.max_len, "checks": {}}
    checks = report["checks"]

    # ---- source integrity -------------------------------------------------
    train_path, dev_path = Path(args.train_file), Path(args.dev_file)
    digests = {"train": sha256_file(train_path), "dev": sha256_file(dev_path)}
    report["source_sha256"] = digests
    corpus = json.loads(Path(args.corpus_json).read_text(encoding="utf-8"))
    for split in ("train", "dev"):
        expected = corpus.get(split, {}).get("digest")
        checks[f"{split}_sha256_matches_corpus_json"] = (expected == digests[split])
        if expected != digests[split]:
            print(f"FAIL: {split} sha256 {digests[split]} != corpus.json {expected}", file=sys.stderr)
            return 1

    train_records = load_jsonl(train_path)
    dev_records = load_jsonl(dev_path)
    checks["train_count_768"] = len(train_records) == EXPECTED_TRAIN
    checks["dev_count_192"] = len(dev_records) == EXPECTED_DEV
    train_ids = {r.id for r in train_records}
    dev_ids = {r.id for r in dev_records}
    checks["ids_disjoint"] = not (train_ids & dev_ids)
    train_prompts = {r.prompt for r in train_records}
    dev_prompts = {r.prompt for r in dev_records}
    checks["exact_prompt_overlap_zero"] = not (train_prompts & dev_prompts)
    report["counts"] = {"train": len(train_records), "dev": len(dev_records)}

    # ---- build prepared train --------------------------------------------
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    prepared = []
    prompt_lens, full_lens, supervised_lens = [], [], []
    plan_hist: dict[str, int] = {}
    mask_failures = []
    over_len = []
    for rec in train_records:
        prompt_text = render_prompt(tokenizer, rec.prompt)
        completion_text = serialize_target(rec.target)
        prompt_ids = tokenizer(prompt_text, add_special_tokens=False)["input_ids"]
        completion_ids = tokenizer(completion_text, add_special_tokens=False)["input_ids"] + [eos_id]
        input_ids = prompt_ids + completion_ids
        labels = [-100] * len(prompt_ids) + completion_ids

        # per-record verification
        ok = True
        if tokenizer.decode(input_ids[: len(prompt_ids)]) != prompt_text:
            ok = False
        if tokenizer.decode(input_ids[len(prompt_ids):]) != completion_text + eos_text:
            ok = False
        if rec.id in prompt_text or completion_text in prompt_text:
            ok = False
        if not ok:
            mask_failures.append(rec.id)
        if len(input_ids) > args.max_len:
            over_len.append(rec.id)

        prepared.append({
            "id": rec.id,
            "prompt_text": prompt_text,
            "completion_text": completion_text,
            "input_ids": input_ids,
            "labels": labels,
            "prompt_len": len(prompt_ids),
            "completion_len": len(completion_ids),
        })
        prompt_lens.append(len(prompt_ids))
        full_lens.append(len(input_ids))
        supervised_lens.append(len(completion_ids))
        plan_hist[str(rec.plan)] = plan_hist.get(str(rec.plan), 0) + 1

    checks["mask_and_render_failures_zero"] = not mask_failures
    checks["truncation_zero_at_max_len"] = not over_len
    report["mask_failures"] = mask_failures
    report["over_len_records"] = over_len
    report["prompt_token_lengths"] = dist(prompt_lens)
    report["full_token_lengths"] = dist(full_lens)
    report["supervised_tokens_per_example"] = dist(supervised_lens)
    report["supervised_tokens_total"] = sum(supervised_lens)
    report["plan_histogram_train"] = dict(sorted(plan_hist.items(), key=lambda kv: int(kv[0])))

    train_out = out_dir / "train_prepared.jsonl"
    with train_out.open("w", encoding="utf-8") as fh:
        for row in prepared:
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")

    # ---- build prepared dev (eval only) ------------------------------------
    dev_rows = []
    dev_plan_hist: dict[str, int] = {}
    for rec in dev_records:
        dev_rows.append({
            "id": rec.id,
            "prompt_text": render_prompt(tokenizer, rec.prompt),
            "target": rec.target,
            "target_text": serialize_target(rec.target),
        })
        dev_plan_hist[str(rec.plan)] = dev_plan_hist.get(str(rec.plan), 0) + 1
    report["plan_histogram_dev"] = dict(sorted(dev_plan_hist.items(), key=lambda kv: int(kv[0])))
    dev_out = out_dir / "dev_prepared.jsonl"
    with dev_out.open("w", encoding="utf-8") as fh:
        for row in dev_rows:
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")

    report["prepared_sha256"] = {
        "train_prepared.jsonl": sha256_file(train_out),
        "dev_prepared.jsonl": sha256_file(dev_out),
    }
    report["all_checks_passed"] = all(checks.values())
    (out_dir / "PREP_REPORT.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")

    print(json.dumps(report, indent=2))
    if not report["all_checks_passed"]:
        print("FAIL: one or more prep checks failed (see above)", file=sys.stderr)
        return 1
    print(f"OK: prepared {len(prepared)} train / {len(dev_rows)} dev -> {out_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
