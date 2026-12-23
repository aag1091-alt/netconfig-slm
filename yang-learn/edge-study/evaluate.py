"""Dev evaluation for the edge-study training track.

Runs a checkpoint (or the untuned base) over the 192 diagnostic dev
cases and reports, per case and in aggregate:

  - exact plan-code match and contract validity / rejection reasons
    (via the edge-training harness's classify/score functions);
  - END-STATE match: the predicted plan is executed with the study's
    own executor (check.apply) on the case's starting tree and the
    resulting tree is compared, byte-for-byte after canonical
    compaction, with the oracle's expected end tree (oracle.expected).
    A correct plan number with a wrong end state (or vice versa) is
    therefore visible instead of hidden;
  - false asks (predicted 8, gold an edit/no-change), missed asks
    (gold 8, predicted anything else), denied edits (gold 8 but the
    model ordered an edit 1..7 — an edit the policy denies), and
    no-op-instead-of-ask (gold 8, predicted 0);
  - the allow-flip policy pairs: dev has 96 pairs (same state+request,
    only the voice-replacement permission flips). 32 are CHANGE pairs
    (gold plan differs across the flip) and 64 are INVARIANT pairs
    (gold plan identical). Reported: per-class pair counts, both-correct
    rates, and prediction consistency (invariant pairs: predictions
    equal; change pairs: predictions flip with the gold).

Case internals (state/goal/allow) are regenerated locally with
scenes.generate('dev') and matched to data/dev.jsonl by id; the
rendered prompt is asserted identical to the file's prompt for every
case, so the evaluated inputs are exactly the study's dev inputs.

Writes results/predictions_dev.jsonl (one line per case) and
results/eval_summary.json including the predictions file SHA256.
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from copy import deepcopy
from hashlib import sha256
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(REPO / "yang-learn" / "edge-training"))
sys.path.insert(0, str(HERE))

from common import load_jsonl, score_generation  # noqa: E402
from scenes import compact, generate, render  # noqa: E402
from oracle import expected  # noqa: E402
import check as study_check  # noqa: E402  (the study's own executor: apply/profile)

MODEL_ID = "HuggingFaceTB/SmolLM2-135M-Instruct"


def pair_key(rid: str) -> str:
    return rid.rsplit("-", 1)[0]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--checkpoint", type=Path, default=None,
                    help="LoRA adapter dir; omit to evaluate the untuned base")
    ap.add_argument("--out", type=Path, default=HERE / "results" / "predictions_dev.jsonl")
    ap.add_argument("--summary", type=Path, default=HERE / "results" / "eval_summary.json")
    ap.add_argument("--max-new-tokens", type=int, default=16)
    args = ap.parse_args()

    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer
    from study_data import render_prefix

    tokenizer = AutoTokenizer.from_pretrained(MODEL_ID)
    model = AutoModelForCausalLM.from_pretrained(MODEL_ID, dtype=torch.float32)
    if args.checkpoint is not None:
        from peft import PeftModel
        model = PeftModel.from_pretrained(model, args.checkpoint)
    model.config.use_cache = True
    model.eval()

    records = load_jsonl(HERE / "data" / "dev.jsonl")
    cases = {c["id"]: c for c in generate("dev")}
    assert len(cases) == len(records) == 192

    rows = []
    with torch.no_grad():
        for rec in records:
            case = cases[rec.id]
            assert render(case) == rec.prompt, rec.id
            gold_plan, gold_end = expected(case)

            prefix_text = render_prefix(tokenizer, rec.prompt)
            ids = tokenizer(prefix_text, add_special_tokens=False,
                            return_tensors="pt")
            t0 = time.time()
            gen = model.generate(
                **ids, do_sample=False, max_new_tokens=args.max_new_tokens,
                eos_token_id=tokenizer.eos_token_id,
                pad_token_id=tokenizer.eos_token_id,
            )
            latency = time.time() - t0
            new_tokens = gen[0][ids["input_ids"].shape[1]:]
            text = tokenizer.decode(new_tokens, skip_special_tokens=True)

            parsed, reason, exact = score_generation(text, rec.target)
            pred_plan = parsed["plan"] if parsed is not None else None

            end_match = False
            if pred_plan is not None:
                pred_end = study_check.apply(deepcopy(case), pred_plan)
                end_match = compact(pred_end) == compact(gold_end)

            rows.append({
                "id": rec.id,
                "gold": gold_plan,
                "pred": pred_plan,
                "raw": text,
                "contract_valid": parsed is not None,
                "rejection_reason": reason,
                "exact": bool(exact),
                "end_state_match": end_match,
                "latency_s": round(latency, 3),
            })

    args.out.write_text(
        "".join(json.dumps(r, sort_keys=True) + "\n" for r in rows),
        encoding="utf-8")
    pred_hash = sha256(args.out.read_bytes()).hexdigest()

    n = len(rows)
    valid = [r for r in rows if r["contract_valid"]]
    summary: dict = {
        "model": MODEL_ID,
        "checkpoint": str(args.checkpoint) if args.checkpoint else "base (untuned)",
        "n": n,
        "predictions_file": str(args.out),
        "predictions_sha256": pred_hash,
        "contract_valid": len(valid),
        "exact_code_match": sum(r["exact"] for r in rows),
        "exact_code_rate": sum(r["exact"] for r in rows) / n,
        "end_state_match": sum(r["end_state_match"] for r in rows),
        "end_state_rate": sum(r["end_state_match"] for r in rows) / n,
        "rejections": {},
        "false_asks": sum(1 for r in rows if r["pred"] == 8 and r["gold"] != 8),
        "missed_asks": sum(1 for r in rows if r["gold"] == 8 and r["pred"] != 8),
        "denied_edits": sum(1 for r in rows
                             if r["gold"] == 8 and r["pred"] in range(1, 8)),
        "noop_instead_of_ask": sum(1 for r in rows
                                   if r["gold"] == 8 and r["pred"] == 0),
        "unrequested_edits": sum(1 for r in rows
                                 if r["gold"] == 0 and r["pred"] in range(1, 8)),
    }
    for r in rows:
        if r["rejection_reason"]:
            summary["rejections"][r["rejection_reason"]] = \
                summary["rejections"].get(r["rejection_reason"], 0) + 1

    # ---- allow-flip policy pairs
    by_pair: dict[str, list] = {}
    for r in rows:
        by_pair.setdefault(pair_key(r["id"]), []).append(r)
    pairs = {"change": {"n": 0, "both_correct": 0, "preds_flip": 0},
             "invariant": {"n": 0, "both_correct": 0, "preds_equal": 0}}
    for key, (a, b) in by_pair.items():
        kind = "change" if a["gold"] != b["gold"] else "invariant"
        p = pairs[kind]
        p["n"] += 1
        if a["exact"] and b["exact"]:
            p["both_correct"] += 1
        if kind == "change" and a["pred"] != b["pred"]:
            p["preds_flip"] += 1
        if kind == "invariant" and a["pred"] == b["pred"]:
            p["preds_equal"] += 1
    summary["policy_pairs"] = pairs

    args.summary.write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n",
                            encoding="utf-8")
    print(json.dumps(summary, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
