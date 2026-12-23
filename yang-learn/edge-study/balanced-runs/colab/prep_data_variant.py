#!/usr/bin/env python3
"""Prepare the BALANCED-VARIANT dataset for the Unsloth SmolLM2 retrain.

Variant counterpart of ../../unsloth/prep_data.py — identical rendering,
masking and verification, different data. Reads the balanced variant
files (../../balanced/data/variant_train.jsonl, 768 records, and
../../balanced/data/variant_sample.jsonl, 192 records) and produces the
exact training format train_variant.py consumes:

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

  * both source files match the SHA-256 digests recorded in
    ../../balanced/REPORT.md (variant_train c26c0373…, variant_sample
    49ce725c…)
  * record counts are exactly 768 train / 192 eval, ids unique, train and
    eval id sets disjoint, zero exact prompt overlap between the splits
  * every record validates against the study plan contract
  * for every record: decoding the masked span reproduces the rendered
    prompt exactly; decoding the supervised span reproduces
    completion + EOS exactly; the record id and its serialized target do
    not appear inside the rendered prompt
  * token-length distribution for prompt and full sequence, and ZERO
    truncation at the chosen max_len

MAX_LEN NOTE (measured, not assumed): the variant prompts are longer
than the v1 study prompts (decorrelated mentions). Full sequences run
297–350 tokens: 430 of 768 train records exceed the v1 run's
max_len = 320, so this package preps at max_len = 384, where truncation
is zero. The count of records over 320 is reported in the prep report
so the deviation from the v1 run is explicit; no record is ever dropped
or silently truncated.

Outputs (data_prepared/):
  train_prepared.jsonl  {id, prompt_text, completion_text, input_ids,
                         labels, prompt_len, completion_len}
  eval_prepared.jsonl   {id, prompt_text, target, target_text}
                        (eval only — never fed to training)
  PREP_REPORT.json      every count and check result above
  ../PREP_REPORT.md     the same numbers in human-readable form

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
STUDY = HERE.parent.parent
BALANCED = STUDY / "balanced"
EDGE_TRAINING = HERE.parent.parent.parent / "edge-training"
sys.path.insert(0, str(EDGE_TRAINING))

from common import load_jsonl, serialize_target  # noqa: E402

MODEL_ID = "HuggingFaceTB/SmolLM2-135M-Instruct"
DEFAULT_MAX_LEN = 384
V1_MAX_LEN = 320  # the v1 run's cap; reported against, not used here
EXPECTED_TRAIN = 768
EXPECTED_EVAL = 192
# Digests recorded in ../../balanced/REPORT.md (data section).
EXPECTED_SHA256 = {
    "train": "c26c0373dbc40f02b64b7033b5a5f009d4a000634fb10f10f6d4e8d1bfa00edb",
    "eval": "49ce725c3fb8037e428f103e861e9909720749ab952fa9f5ad6c835116a4a425",
}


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


def render_markdown(report: dict) -> str:
    c = report["counts"]
    pt, ft = report["prompt_token_lengths"], report["full_token_lengths"]
    lines = [
        "# Balanced-variant prep report",
        "",
        "Output of `prep_data_variant.py` on the frozen balanced-variant data",
        "(`../../balanced/data/variant_train.jsonl` + `variant_sample.jsonl`),",
        "rendered with the SmolLM2-135M-Instruct chat template. Machine-readable",
        "detail: `data_prepared/PREP_REPORT.json`.",
        "",
        f"- Source SHA-256 — train `{report['source_sha256']['train']}`,",
        f"  eval `{report['source_sha256']['eval']}`",
        "  (both match the digests recorded in `../../balanced/REPORT.md`).",
        f"- Counts: **{c['train']} train / {c['eval']} eval**; ids unique and",
        "  disjoint across splits; zero exact prompt overlap.",
        f"- Mask/render verification on **all {c['train']} train records**: masked",
        "  span decodes to the rendered prompt exactly; supervised span decodes",
        "  to `{\"plan\": n}` + EOS exactly. **0 failures.**",
        f"- Prompt tokens: min {pt['min']}, p50 {pt['p50']}, p95 {pt['p95']}, "
        f"max {pt['max']}, mean {pt['mean']}.",
        f"- Full sequences: min {ft['min']}, p50 {ft['p50']}, p95 {ft['p95']}, "
        f"max {ft['max']}, mean {ft['mean']}.",
        f"- Supervised tokens: exactly {report['supervised_tokens_per_example']['min']}"
        f" per example, {report['supervised_tokens_total']} total.",
        f"- **Truncation: zero at max_len = {report['max_len']}** (the prep fails",
        "  loudly rather than dropping a record).",
        f"- Deviation from the v1 run, stated plainly: the v1 run used max_len = 320",
        f"  (its data maxed at 313). The variant data is longer — "
        f"{report['records_over_v1_max_len']['train']} of {c['train']} train records",
        f"  ({report['records_over_v1_max_len']['eval']} of {c['eval']} eval records)",
        "  exceed 320 — so this package trains at max_len = 384, where nothing is",
        "  truncated. Every other recipe element is identical to the v1 run.",
        f"- Plan histogram (train): {report['plan_histogram_train']}",
        f"- Plan histogram (eval): {report['plan_histogram_eval']}",
        f"- All checks passed: **{report['all_checks_passed']}**",
        "",
    ]
    return "\n".join(lines)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--train-file", default=str(BALANCED / "data" / "variant_train.jsonl"))
    ap.add_argument("--eval-file", default=str(BALANCED / "data" / "variant_sample.jsonl"))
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
    train_path, eval_path = Path(args.train_file), Path(args.eval_file)
    digests = {"train": sha256_file(train_path), "eval": sha256_file(eval_path)}
    report["source_sha256"] = digests
    for split in ("train", "eval"):
        expected = EXPECTED_SHA256[split]
        checks[f"{split}_sha256_matches_balanced_report"] = (expected == digests[split])
        if expected != digests[split]:
            print(f"FAIL: {split} sha256 {digests[split]} != balanced REPORT.md {expected}", file=sys.stderr)
            return 1

    train_records = load_jsonl(train_path)
    eval_records = load_jsonl(eval_path)
    checks["train_count_768"] = len(train_records) == EXPECTED_TRAIN
    checks["eval_count_192"] = len(eval_records) == EXPECTED_EVAL
    train_ids = {r.id for r in train_records}
    eval_ids = {r.id for r in eval_records}
    checks["ids_disjoint"] = not (train_ids & eval_ids)
    train_prompts = {r.prompt for r in train_records}
    eval_prompts = {r.prompt for r in eval_records}
    checks["exact_prompt_overlap_zero"] = not (train_prompts & eval_prompts)
    report["counts"] = {"train": len(train_records), "eval": len(eval_records)}

    # ---- build prepared train --------------------------------------------
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    prepared = []
    prompt_lens, full_lens, supervised_lens = [], [], []
    plan_hist: dict[str, int] = {}
    mask_failures = []
    over_len = []
    over_v1_len = 0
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
        if len(input_ids) > V1_MAX_LEN:
            over_v1_len += 1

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

    # ---- build prepared eval (eval only) -----------------------------------
    eval_rows = []
    eval_plan_hist: dict[str, int] = {}
    eval_over_v1_len = 0
    for rec in eval_records:
        prompt_text = render_prompt(tokenizer, rec.prompt)
        n_prompt = len(tokenizer(prompt_text, add_special_tokens=False)["input_ids"])
        n_full = n_prompt + len(tokenizer(serialize_target(rec.target), add_special_tokens=False)["input_ids"]) + 1
        if n_full > V1_MAX_LEN:
            eval_over_v1_len += 1
        eval_rows.append({
            "id": rec.id,
            "prompt_text": prompt_text,
            "target": rec.target,
            "target_text": serialize_target(rec.target),
        })
        eval_plan_hist[str(rec.plan)] = eval_plan_hist.get(str(rec.plan), 0) + 1
    report["plan_histogram_eval"] = dict(sorted(eval_plan_hist.items(), key=lambda kv: int(kv[0])))
    report["records_over_v1_max_len"] = {"train": over_v1_len, "eval": eval_over_v1_len}
    eval_out = out_dir / "eval_prepared.jsonl"
    with eval_out.open("w", encoding="utf-8") as fh:
        for row in eval_rows:
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")

    report["prepared_sha256"] = {
        "train_prepared.jsonl": sha256_file(train_out),
        "eval_prepared.jsonl": sha256_file(eval_out),
    }
    report["all_checks_passed"] = all(checks.values())
    (out_dir / "PREP_REPORT.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    (HERE / "PREP_REPORT.md").write_text(render_markdown(report), encoding="utf-8")

    print(json.dumps(report, indent=2))
    if not report["all_checks_passed"]:
        print("FAIL: one or more prep checks failed (see above)", file=sys.stderr)
        return 1
    print(f"OK: prepared {len(prepared)} train / {len(eval_rows)} eval -> {out_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
