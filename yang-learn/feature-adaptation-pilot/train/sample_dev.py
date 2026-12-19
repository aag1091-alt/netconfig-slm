#!/usr/bin/env python3
"""Sample pilot dev prompts on the Tinker free tier (greedy, seed
1234, tml_v0) -- adapted from tinker-bench/sample_bench.py.

Arms: base (untuned free model), v71 (published default checkpoint),
bwd / fwd (pilot arms; sampler path read from the arm's training
checkpoints.jsonl, entry named "final"). Free tier only: the base
model is the free ID and pilot checkpoints derive from it; a payment
error aborts the run. Input rows: {"id": ..., "prompt": ...}.
Launched via run_pilot.py sample (credential route).
"""
from __future__ import annotations

import argparse
import asyncio
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
FREE_MODEL_ID = "thinkingmachines/Inkling-2-Mini:peft:65536:free"
V71 = ("tinker://34e5bd11-7df6-52a1-a535-945764fc2a12"
       ":train:0/sampler_weights/final")
PAYMENT_WORDS = ("payment", "billing", "insufficient", "paid plan",
                 "upgrade", "credit card")


def is_payment_error(exc: BaseException) -> bool:
    return any(w in str(exc).lower() for w in PAYMENT_WORDS)


def pilot_sampler_path(arm: str) -> str:
    ckpt_file = HERE / f"pilot-{arm}-logs" / "checkpoints.jsonl"
    final = None
    for line in ckpt_file.read_text().splitlines():
        if line.strip():
            entry = json.loads(line)
            if entry.get("name") == "final":
                final = entry
    if final is None:
        raise RuntimeError(f"no final checkpoint in {ckpt_file}")
    return final["sampler_path"]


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
            parse_flag = None
            try:
                parsed = renderer.parse_response(tokens)
                if isinstance(parsed, tuple):
                    message, parse_flag = parsed[0], str(parsed[1])
                else:
                    message = parsed
                from tinker_cookbook.renderers import get_text_content

                generated = get_text_content(message)
            except Exception:  # noqa: BLE001
                generated = None
            if generated is None:
                generated = tokenizer.decode(
                    tokens, skip_special_tokens=True)
            return {"id": rec["id"], "generated": generated.strip(),
                    "stop_reason": getattr(seq, "stop_reason", None),
                    "parse": parse_flag, "output_tokens": len(tokens)}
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
    if args.arm == "base":
        client = await service.create_sampling_client(
            base_model=FREE_MODEL_ID).result_async()
        print(f"arm=base: base_model={FREE_MODEL_ID}")
    else:
        path = V71 if args.arm == "v71" else pilot_sampler_path(args.arm)
        client = await service.create_sampling_client(
            model_path=path).result_async()
        print(f"arm={args.arm}: model_path={path}")

    sampling_params = tinker.SamplingParams(
        max_tokens=args.max_tokens, temperature=0.0, stop=stop,
        seed=1234)
    records = []
    for line in Path(args.input).read_text().splitlines():
        if line.strip():
            rec = json.loads(line)
            records.append((rec, renderer.build_generation_prompt(
                [{"role": "user", "content": rec["prompt"]}])))
    print(f"{len(records)} records loaded")
    out_path = Path(args.out)
    done_ids = set()
    if out_path.exists():
        for line in out_path.read_text().splitlines():
            if line.strip():
                done_ids.add(json.loads(line)["id"])
    todo = [r for r in records if r[0]["id"] not in done_ids]
    print(f"{len(done_ids)} already done, {len(todo)} to sample",
          flush=True)
    sem = asyncio.Semaphore(args.concurrency)
    lock = asyncio.Lock()
    t0 = time.time()
    n_done = 0

    async def worker(rec, prompt_input):
        nonlocal n_done
        async with sem:
            row = await sample_one(client, renderer, tokenizer,
                                   prompt_input, sampling_params, rec)
        async with lock:
            with out_path.open("a") as fh:
                fh.write(json.dumps(row) + "\n")
            n_done += 1
            if n_done % 10 == 0 or n_done == len(todo):
                el = time.time() - t0
                print(f"  {n_done}/{len(todo)} done ({el:.0f}s)",
                      flush=True)

    await asyncio.gather(*(worker(rec, pi) for rec, pi in todo))
    print(f"finished: {len(todo)} new generations -> {out_path}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--arm", required=True,
                    choices=["base", "v71", "bwd", "fwd"])
    ap.add_argument("--input", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--max-tokens", type=int, default=1024)
    ap.add_argument("--concurrency", type=int, default=4)
    args = ap.parse_args()
    return asyncio.run(run(args))


if __name__ == "__main__":
    sys.exit(main())
