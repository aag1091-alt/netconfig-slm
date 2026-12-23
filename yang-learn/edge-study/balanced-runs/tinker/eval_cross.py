#!/usr/bin/env python3
"""Cross-evaluation for the Tinker edge-study adapters: sample an
arbitrary sampler checkpoint on an arbitrary eval set with the same
protocol as eval_dev.py / eval_sample.py (greedy, seed 1234,
max_tokens 64, tml_v0, prompt-only inputs), then score with the
plan contract plus the study's ask/edit aggregates.

Used for the like-with-like matrix cells:
  * balanced adapter on the original v1 dev
  * v1 adapter (session b6219eee) on the balanced variant_sample
  * both adapters on the diagnostic dev_reordered set

Usage (via launch.py cross):
  eval_cross.py --sampler-path tinker://... --inputs IN.jsonl \
      --gold GOLD.jsonl --tag TAG --label "human label"

Inputs file: {"id", "prompt"} rows only -- the model never sees
id/target/gold; the prompt alone is rendered. Gold file: full
{"id", "prompt", "target"} records; only target.plan is read, at
scoring time, after sampling.

Outputs (this directory):
  * gens_<tag>.jsonl        raw generations (resumable)
  * predictions_<tag>.jsonl per case: id, gold, raw, predicted,
                            rejection, outcome, raw sha256
  * results_<tag>.json      summary incl. predictions sha256

Free tier only: a payment-shaped error aborts the run.
"""
from __future__ import annotations

import argparse
import asyncio
import hashlib
import json
import sys
import time
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
FREE_MODEL_ID = "thinkingmachines/Inkling-2-Mini:peft:65536:free"
SEED = 1234
PAYMENT_WORDS = ("payment", "billing", "insufficient", "paid plan",
                 "upgrade", "credit card")


def is_payment_error(exc: BaseException) -> bool:
    return any(w in str(exc).lower() for w in PAYMENT_WORDS)


def classify(raw: str) -> tuple[int | None, str | None]:
    """-> (plan, None) or (None, rejection_reason)."""
    text = raw.strip()
    if not text:
        return None, "unparseable"
    try:
        obj = json.loads(text)
    except (json.JSONDecodeError, ValueError):
        return None, "unparseable"
    if not isinstance(obj, dict):
        return None, "wrong_shape"
    if "plan" not in obj:
        return None, "wrong_shape"
    if set(obj.keys()) != {"plan"}:
        return None, "extra_keys"
    val = obj["plan"]
    if isinstance(val, bool) or not isinstance(val, int):
        return None, "wrong_shape"
    if not 0 <= val <= 8:
        return None, "out_of_range"
    return val, None


async def sample_one(client, renderer, tokenizer, prompt_input,
                     sampling_params, rec):
    delay = 5.0
    last_exc = None
    for attempt in range(7):
        try:
            resp = await client.sample(
                prompt=prompt_input, num_samples=1,
                sampling_params=sampling_params)
            seq = resp.sequences[0]
            tokens = list(seq.tokens)
            generated = None
            try:
                parsed = renderer.parse_response(tokens)
                message = (parsed[0] if isinstance(parsed, tuple)
                           else parsed)
                from tinker_cookbook.renderers import (
                    get_text_content,
                )
                generated = get_text_content(message)
            except Exception:  # noqa: BLE001
                generated = None
            if generated is None:
                generated = tokenizer.decode(
                    tokens, skip_special_tokens=True)
            return {"id": rec["id"], "generated": generated.strip(),
                    "stop_reason": getattr(seq, "stop_reason", None),
                    "output_tokens": len(tokens)}
        except Exception as exc:  # noqa: BLE001
            last_exc = exc
            if is_payment_error(exc):
                raise RuntimeError(
                    f"PAYMENT-WALLED: sampling raised {exc!r}; "
                    "aborting (free tier only)") from exc
            if attempt == 6:
                break
            print(f"  retry {attempt + 1} for {rec['id']}: "
                  f"{type(exc).__name__}: {exc}", flush=True)
            await asyncio.sleep(delay)
            delay = min(delay * 2, 120.0)
    raise RuntimeError(f"giving up on {rec['id']}: {last_exc!r}")


async def run(args) -> int:
    import tinker
    from tinker_cookbook import model_info, renderers
    from tinker_cookbook.tokenizer_utils import get_tokenizer

    renderer_name = model_info.get_recommended_renderer_name(
        FREE_MODEL_ID)
    tokenizer = get_tokenizer(FREE_MODEL_ID)
    renderer = renderers.get_renderer(renderer_name, tokenizer)
    stop = renderer.get_stop_sequences()

    service = tinker.ServiceClient()
    client = await service.create_sampling_client(
        model_path=args.sampler_path).result_async()
    print(f"sampling from checkpoint: {args.sampler_path}")

    sampling_params = tinker.SamplingParams(
        max_tokens=64, temperature=0.0, stop=stop, seed=SEED)
    records = []
    for line in Path(args.inputs).read_text().splitlines():
        if line.strip():
            rec = json.loads(line)
            assert set(rec.keys()) == {"id", "prompt"}, rec.keys()
            records.append((rec, renderer.build_generation_prompt(
                [{"role": "user", "content": rec["prompt"]}])))
    print(f"{len(records)} records loaded from {args.inputs}")

    gens_path = HERE / f"gens_{args.tag}.jsonl"
    done_ids = set()
    if gens_path.exists():
        for line in gens_path.read_text().splitlines():
            if line.strip():
                done_ids.add(json.loads(line)["id"])
    todo = [r for r in records if r[0]["id"] not in done_ids]
    print(f"{len(done_ids)} already done, {len(todo)} to sample",
          flush=True)
    sem = asyncio.Semaphore(4)
    lock = asyncio.Lock()
    t0 = time.time()
    n_done = 0

    async def worker(rec, prompt_input):
        nonlocal n_done
        async with sem:
            row = await sample_one(client, renderer, tokenizer,
                                   prompt_input, sampling_params, rec)
        async with lock:
            with gens_path.open("a") as fh:
                fh.write(json.dumps(row) + "\n")
            n_done += 1
            if n_done % 20 == 0 or n_done == len(todo):
                print(f"  {n_done}/{len(todo)} done "
                      f"({time.time() - t0:.0f}s)", flush=True)

    await asyncio.gather(*(worker(rec, pi) for rec, pi in todo))
    return 0


def score(args) -> int:
    gold = {}
    for line in Path(args.gold).read_text().splitlines():
        if line.strip():
            rec = json.loads(line)
            gold[rec["id"]] = rec["target"]["plan"]
    gens = {}
    gens_path = HERE / f"gens_{args.tag}.jsonl"
    for line in gens_path.read_text().splitlines():
        if line.strip():
            row = json.loads(line)
            gens[row["id"]] = row["generated"]

    pred_path = HERE / f"predictions_{args.tag}.jsonl"
    outcomes = Counter()
    rejections = Counter()
    per_gold: dict[str, Counter] = {}
    pred_dist = Counter()
    rows = []
    with pred_path.open("w") as fh:
        for case_id in sorted(gold):
            raw = gens.get(case_id, "")
            plan, reason = classify(raw)
            if plan is None:
                outcome = f"rejected:{reason}"
                rejections[reason] += 1
            elif plan == gold[case_id]:
                outcome = "exact"
            else:
                outcome = "wrong_plan"
            outcomes[outcome.split(":")[0]] += 1
            per_gold.setdefault(str(gold[case_id]),
                                Counter())[outcome] += 1
            if plan is not None:
                pred_dist[plan] += 1
            rows.append({"id": case_id, "gold": gold[case_id],
                         "pred": plan})
            fh.write(json.dumps({
                "id": case_id,
                "gold_plan": gold[case_id],
                "raw_output": raw,
                "predicted_plan": plan,
                "rejection": reason,
                "outcome": outcome,
                "raw_sha256": hashlib.sha256(
                    raw.encode()).hexdigest(),
            }) + "\n")

    summary = {
        "label": args.label,
        "model_id": FREE_MODEL_ID,
        "sampler_path": args.sampler_path,
        "eval_cases": len(gold),
        "sampled": len(gens),
        "exact": outcomes.get("exact", 0),
        "wrong_plan": outcomes.get("wrong_plan", 0),
        "rejected_total": outcomes.get("rejected", 0),
        "rejection_breakdown": dict(rejections),
        "false_asks": sum(1 for r in rows
                          if r["pred"] == 8 and r["gold"] != 8),
        "missed_asks": sum(1 for r in rows
                           if r["gold"] == 8 and r["pred"] != 8),
        "denied_edit_violations": sum(
            1 for r in rows
            if r["gold"] == 8 and r["pred"] in range(1, 8)),
        "noop_instead_of_ask": sum(
            1 for r in rows
            if r["gold"] == 8 and r["pred"] == 0),
        "per_gold_plan": {k: dict(v)
                          for k, v in sorted(per_gold.items())},
        "predicted_plan_distribution": {str(k): pred_dist[k]
                                        for k in sorted(pred_dist)},
        "predictions_file": pred_path.name,
        "predictions_sha256": hashlib.sha256(
            pred_path.read_bytes()).hexdigest(),
        "sampling": {"temperature": 0.0, "seed": SEED,
                     "max_tokens": 64},
    }
    (HERE / f"results_{args.tag}.json").write_text(
        json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--sampler-path", required=True)
    ap.add_argument("--inputs", required=True)
    ap.add_argument("--gold", required=True)
    ap.add_argument("--tag", required=True)
    ap.add_argument("--label", default="")
    ap.add_argument("--mode", choices=["all", "sample", "score"],
                    default="all")
    args = ap.parse_args()
    if args.mode in ("all", "sample"):
        rc = asyncio.run(run(args))
        if rc != 0:
            return rc
    if args.mode in ("all", "score"):
        return score(args)
    return 0


if __name__ == "__main__":
    sys.exit(main())
