#!/usr/bin/env python3
"""Diagnosis analyses for the SmolLM2-135M edge-study adapter collapse.

Recomputes, from the committed artifacts only (no training, no sealed
data):

  1. Per-plan histograms: v1 train targets, v1 dev gold, Unsloth adapter
     predictions on dev, Tinker (Inkling) predictions on dev.
  2. Always-ask and majority-class baselines vs the adapter's per-case
     predictions.
  3. Input/template/EOS/mask parity between the Unsloth package's
     prepared data (unsloth/prep_data.py output) and the CPU track's
     independent builder (study_data.build_example), on a stratified
     sample spanning all plans, using the real SmolLM2 tokenizer; plus
     the eval-render check (dev_prepared prompt_text vs a fresh render).
  4. Adapter artifact verification: adapter_config fields, safetensors
     size + sha256, and the committed CPU spot-check's byte-for-byte
     agreement with the Colab eval on the overlapping case ids.
  5. The positional (first-number) solver from balanced/positional.py
     scored on the balanced variant sample and variant train.

Run with the edge-training venv python (needs transformers + the cached
SmolLM2 tokenizer for section 3):

  ../edge-training/.venv/bin/python analyze_diagnosis.py \
      [--study-dir PATH] [--adapter-dir PATH]

Writes diagnosis_numbers.json next to this script and prints it.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEFAULT_STUDY = HERE.parents[1]  # yang-learn/edge-study
PLANS = list(range(9))


def load_jsonl(path: Path) -> list[dict]:
    return [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]


def hist(plans) -> dict:
    c = Counter(plans)
    return {str(p): c.get(p, 0) for p in PLANS}


def section_histograms(study: Path) -> dict:
    train = load_jsonl(study / "data" / "train.jsonl")
    dev = load_jsonl(study / "data" / "dev.jsonl")
    out = {
        "train_targets": hist(r["target"]["plan"] for r in train),
        "train_n": len(train),
        "dev_gold": hist(r["target"]["plan"] for r in dev),
        "dev_n": len(dev),
    }
    ev = json.loads((study / "unsloth" / "results" / "eval-unsloth-smollm2-135m.json")
                    .read_text(encoding="utf-8"))
    cases = ev["cases"]
    out["unsloth_eval_summary"] = {
        "exact_match": ev["exact_match"], "contract_valid": ev["contract_valid"],
        "false_asks": ev["false_asks"], "denied_edit_violations": ev["denied_edit_violations"],
        "rejections": ev["rejections"], "predictions_digest": ev["predictions_digest"],
    }
    out["unsloth_predictions"] = hist(c["parsed"]["plan"] for c in cases)
    out["unsloth_distinct_generated_texts"] = len({c["generated_text"] for c in cases})
    out["unsloth_per_gold_exact"] = {
        str(g): {
            "n": sum(1 for c in cases if c["gold"]["plan"] == g),
            "exact": sum(1 for c in cases if c["gold"]["plan"] == g and c["exact_match"]),
        } for g in PLANS
    }
    tk = load_jsonl(study / "tinker-comparison" / "predictions_dev.jsonl")
    out["tinker_predictions"] = hist(r["predicted_plan"] for r in tk
                                     if r["predicted_plan"] is not None)
    out["tinker_unparsed_or_rejected"] = sum(1 for r in tk if r["predicted_plan"] is None)
    out["tinker_exact"] = sum(1 for r in tk if r["outcome"] == "exact")
    out["tinker_per_gold_exact"] = {
        str(g): {
            "n": sum(1 for r in tk if r["gold_plan"] == g),
            "exact": sum(1 for r in tk if r["gold_plan"] == g and r["outcome"] == "exact"),
        } for g in PLANS
    }
    return out


def section_baselines(study: Path) -> dict:
    train = load_jsonl(study / "data" / "train.jsonl")
    dev = load_jsonl(study / "data" / "dev.jsonl")
    ev = json.loads((study / "unsloth" / "results" / "eval-unsloth-smollm2-135m.json")
                    .read_text(encoding="utf-8"))
    pred_by_id = {c["id"]: c["parsed"]["plan"] for c in ev["cases"]}
    gold_by_id = {r["id"]: r["target"]["plan"] for r in dev}
    always_ask_correct = sum(1 for g in gold_by_id.values() if g == 8)
    adapter_matches_always_ask = sum(
        1 for i, g in gold_by_id.items() if pred_by_id.get(i) == 8)
    train_hist = Counter(r["target"]["plan"] for r in train)
    majority_plan, majority_n = train_hist.most_common(1)[0]
    return {
        "always_ask_on_dev_correct": always_ask_correct,
        "always_ask_on_dev_total": len(dev),
        "adapter_predictions_equal_to_always_ask_per_case": adapter_matches_always_ask,
        "adapter_exact_match": ev["exact_match"],
        "train_majority_plan": majority_plan,
        "train_majority_count": majority_n,
        "train_majority_share": round(majority_n / len(train), 4),
        "always_majority_plan_on_dev_correct":
            sum(1 for g in gold_by_id.values() if g == majority_plan),
    }


def section_parity(study: Path) -> dict:
    """Independent re-check of prep vs CPU-track rendering (sampled)."""
    sys.path.insert(0, str(study))
    sys.path.insert(0, str(study.parent / "edge-training"))
    from transformers import AutoTokenizer

    import study_data
    from common import load_jsonl as common_load

    tok = AutoTokenizer.from_pretrained("HuggingFaceTB/SmolLM2-135M-Instruct")
    eos_id, eos_text = tok.eos_token_id, tok.eos_token
    prepared = load_jsonl(study / "unsloth" / "data_prepared" / "train_prepared.jsonl")
    records = {r.id: r for r in common_load(study / "data" / "train.jsonl")}

    # stratified sample: first 3 records per plan, in file order -> 27 records
    by_plan: dict[int, list[dict]] = {}
    for row in prepared:
        plan = json.loads(row["completion_text"])["plan"]
        by_plan.setdefault(plan, []).append(row)
    sample = [row for p in PLANS for row in by_plan.get(p, [])[:3]]

    results = {"eos_token": eos_text, "eos_token_id": eos_id,
               "sample_n": len(sample), "sample_plans": sorted(by_plan),
               "checks": Counter(), "failures": []}
    sys_block = ("<|im_start|>system\nYou are a helpful AI assistant named "
                 "SmolLM, trained by Hugging Face<|im_end|>\n")
    for row in sample:
        rid = row["id"]
        built = study_data.build_example(tok, records[rid], 320)
        checks = results["checks"]
        checks["records"] += 1
        if built is None:
            results["failures"].append(f"{rid}: CPU builder dropped record (>max_len)")
            continue
        if built["input_ids"] == row["input_ids"]:
            checks["input_ids_identical"] += 1
        else:
            results["failures"].append(f"{rid}: input_ids differ prep vs CPU builder")
        if built["labels"] == row["labels"]:
            checks["labels_identical"] += 1
        else:
            results["failures"].append(f"{rid}: labels differ prep vs CPU builder")
        plen = row["prompt_len"]
        masked = tok.decode(row["input_ids"][:plen])
        supervised = tok.decode(row["input_ids"][plen:])
        if masked == row["prompt_text"]:
            checks["masked_span_decodes_to_prompt_text"] += 1
        else:
            results["failures"].append(f"{rid}: masked span != prompt_text")
        if supervised == row["completion_text"] + eos_text:
            checks["supervised_span_is_completion_plus_eos"] += 1
        else:
            results["failures"].append(f"{rid}: supervised span != completion+EOS")
        sup_labels = [t for t in row["labels"] if t != -100]
        if sup_labels == row["input_ids"][plen:] and row["labels"][-1] == eos_id \
                and row["input_ids"][-1] == eos_id:
            checks["labels_supervise_exactly_completion_plus_eos"] += 1
        else:
            results["failures"].append(f"{rid}: label span is not exactly completion+EOS")
        if row["prompt_text"].startswith(sys_block):
            checks["prompt_has_default_system_block"] += 1
        else:
            results["failures"].append(f"{rid}: prompt_text lacks default system block")
        if row["prompt_text"].endswith("<|im_start|>assistant\n"):
            checks["prompt_ends_with_generation_prompt"] += 1
        else:
            results["failures"].append(f"{rid}: prompt_text lacks generation prompt")

    # eval-render check: dev_prepared prompt_text vs fresh render + CPU builder prefix
    dev_prepared = load_jsonl(study / "unsloth" / "data_prepared" / "dev_prepared.jsonl")
    dev_records = {r.id: r for r in common_load(study / "data" / "dev.jsonl")}
    seen, dev_sample = set(), []
    for row in dev_prepared:
        plan = row["target"]["plan"]
        if plan not in seen:
            seen.add(plan)
            dev_sample.append(row)
    dres = {"sample_n": len(dev_sample), "checks": Counter(), "failures": []}
    for row in dev_sample:
        rec = dev_records[row["id"]]
        fresh = study_data.render_prefix(tok, rec.prompt)
        if fresh == row["prompt_text"]:
            dres["checks"]["dev_prompt_text_equals_fresh_render"] += 1
        else:
            dres["failures"].append(f"{row['id']}: dev prompt_text != fresh render")
        built = study_data.build_example(tok, rec, 320)
        eval_ids = tok(row["prompt_text"], add_special_tokens=False)["input_ids"]
        if built is not None and eval_ids == built["input_ids"][: built["prompt_len"]]:
            dres["checks"]["eval_input_ids_equal_train_prefix_ids"] += 1
        else:
            dres["failures"].append(f"{row['id']}: eval input ids != training prefix ids")
    results["dev_eval_render"] = {
        "sample_n": dres["sample_n"],
        "checks": dict(dres["checks"]),
        "failures": dres["failures"],
    }
    results["checks"] = dict(results["checks"])
    return results


def section_loss_floor(study: Path) -> dict:
    """Why 'always 8' is cheap: the supervised span is 6 tokens, of which
    only the digit token depends on the plan. Computes (from the prepared
    data) the positions at which supervised spans differ across plans,
    the empirical entropy of the train plan distribution, and the
    per-supervised-token loss floor of the best constant predictor."""
    import math

    prepared = load_jsonl(study / "unsloth" / "data_prepared" / "train_prepared.jsonl")
    spans: dict[int, list[int]] = {}
    for row in prepared:
        plan = json.loads(row["completion_text"])["plan"]
        spans.setdefault(plan, [t for t in row["labels"] if t != -100])
    lens = {len(s) for s in spans.values()}
    diff_positions = set()
    base = spans[PLANS[0]]
    for plan in PLANS[1:]:
        for i, (a, b) in enumerate(zip(base, spans[plan])):
            if a != b:
                diff_positions.add(i)
    train = load_jsonl(study / "data" / "train.jsonl")
    counts = Counter(r["target"]["plan"] for r in train)
    n = len(train)
    entropy = -sum((c / n) * math.log(c / n) for c in counts.values())
    span_len = lens.pop() if len(lens) == 1 else None
    return {
        "supervised_span_lengths_seen": sorted({len(s) for s in spans.values()}),
        "supervised_span_positions_differing_across_plans": sorted(diff_positions),
        "train_plan_entropy_nats": round(entropy, 4),
        "best_constant_predictor_digit_loss_nats": round(entropy, 4),
        "best_constant_predictor_loss_per_supervised_token":
            round(entropy / span_len, 4) if span_len else None,
        "note": "HF Trainer train_loss for the Unsloth run (epoch average) "
                "was 0.4218 (unsloth/results/run_manifest.json / COMPARISON.md).",
    }


def section_adapter(study: Path, adapter_dir: Path | None) -> dict:
    out: dict = {}
    spot = json.loads((study / "unsloth" / "results" / "spotcheck-cpu-10.json")
                      .read_text(encoding="utf-8"))
    ev = json.loads((study / "unsloth" / "results" / "eval-unsloth-smollm2-135m.json")
                    .read_text(encoding="utf-8"))
    colab = {c["id"]: c["generated_text"] for c in ev["cases"]}
    agree = sum(1 for c in spot["cases"] if colab.get(c["id"]) == c["generated_text"])
    out["spotcheck"] = {
        "n": spot["n"], "device": spot["device"], "checkpoint": spot["checkpoint"],
        "byte_identical_to_colab_eval": agree,
        "exact_match": spot["exact_match"], "contract_valid": spot["contract_valid"],
        "false_asks": spot["false_asks"],
        "dev_file_sha256_matches_colab_eval":
            spot["dev_file_sha256"] == ev["dev_file_sha256"],
    }
    if adapter_dir and (adapter_dir / "adapter_model.safetensors").exists():
        blob = (adapter_dir / "adapter_model.safetensors").read_bytes()
        cfg = json.loads((adapter_dir / "adapter_config.json").read_text(encoding="utf-8"))
        out["adapter_files"] = {
            "dir": str(adapter_dir),
            "safetensors_bytes": len(blob),
            "safetensors_sha256": hashlib.sha256(blob).hexdigest(),
            "base_model_name_or_path": cfg.get("base_model_name_or_path"),
            "r": cfg.get("r"), "lora_alpha": cfg.get("lora_alpha"),
            "lora_dropout": cfg.get("lora_dropout"),
            "target_modules": sorted(cfg.get("target_modules") or []),
            "peft_type": cfg.get("peft_type"),
        }
    else:
        out["adapter_files"] = "not checked (adapter dir not present)"
    return out


def section_positional(study: Path) -> dict:
    sys.path.insert(0, str(study / "balanced"))
    sys.path.insert(0, str(study))
    import positional

    out = {}
    for name in ("variant_sample", "variant_train"):
        rows = load_jsonl(study / "balanced" / "data" / f"{name}.jsonl")
        correct, errors = 0, 0
        for r in rows:
            try:
                pred = positional.solve(r["prompt"])
            except Exception:
                errors += 1
                continue
            if pred == r["target"]["plan"]:
                correct += 1
        out[name] = {"n": len(rows), "correct": correct,
                     "accuracy": round(correct / len(rows), 4), "errors": errors}
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--study-dir", type=Path, default=DEFAULT_STUDY)
    ap.add_argument("--adapter-dir", type=Path,
                    default=Path.home() / "workspace" / "edge-publish" / "unsloth-smollm2-135m")
    ap.add_argument("--out", type=Path, default=HERE / "diagnosis_numbers.json")
    args = ap.parse_args()
    study = args.study_dir.resolve()

    numbers = {
        "histograms": section_histograms(study),
        "baselines": section_baselines(study),
        "parity": section_parity(study),
        "loss_floor": section_loss_floor(study),
        "adapter": section_adapter(study, args.adapter_dir),
        "positional_on_balanced_variant": section_positional(study),
    }
    args.out.write_text(json.dumps(numbers, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(numbers, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
