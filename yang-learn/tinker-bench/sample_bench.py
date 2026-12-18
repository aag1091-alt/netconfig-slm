#!/usr/bin/env python3
"""Tinker free-tier sampling for yang-learn evaluation.

Generates one completion per input record with the SAME conditions
the Inkling full run trained under and the Qwen runs evaluated
under:

  * renderer tml_v0 resolved from the free model ID exactly as
    train_full.py resolves it (default thinking effort 0.9 is the
    renderer's, baked into training -- do not override);
  * prompt = a single user message carrying the record's "prompt"
    text (the training conversations have no system message);
  * greedy decoding (temperature 0), matching eval_batched.py's
    do_sample=False;
  * max_tokens 768 by default, matching run 2's max_new_tokens.

Output rows are the shape score_bench.py consumes --
{"id", "family", "set", "generated", "stopped_cleanly"} -- plus
"stopped_on_eos", "stop_reason", "output_tokens", matching run 2's
per-record stats.

Resumable: ids already present in the output file are skipped, and
each finished generation is appended immediately, so an interrupted
run loses nothing. Retries use exponential backoff; an error that
mentions payment/billing aborts the whole run (free tier only --
there is no paid fallback).

Usage (via run_bench.py, which sets up the credential route):
  run_bench.py sample --arm base|smoke|full|candidate \
      --input FILE.jsonl [--input FILE2.jsonl ...] \
      --out gens.jsonl [--max-tokens 768] [--concurrency 4]
"""
from __future__ import annotations

import argparse
import asyncio
import json
import sys
import time
from pathlib import Path

FREE_MODEL_ID = "thinkingmachines/Inkling-2-Mini:peft:65536:free"

ARMS = {
    "base": None,  # base_model only, no checkpoint
    "smoke": ("tinker://4b048051-7d8c-5e7b-825f-0bb2da33a7a0"
              ":train:0/sampler_weights/final"),
    "full": ("tinker://34e5bd11-7df6-52a1-a535-945764fc2a12"
             ":train:0/sampler_weights/final"),
    # v98 candidate run (118,325 cleaned records, completed
    # 2026-12-06, final session 29f59deb) — head-to-head vs "full"
    # on the bench214 subset, board #216 protocol.
    "candidate": ("tinker://29f59deb-6e95-588d-8a6a-e3de7c0d8b58"
                  ":train:0/sampler_weights/final"),
    # v143 full-corpus run (141,884 cleaned records, completed
    # 2026-12-08, final session b4d9d509) — same pinned protocol
    # as the v71/v98 evaluations.
    "v143": ("tinker://b4d9d509-544c-57fd-b1ad-d3d8a51cacaf"
             ":train:0/sampler_weights/final"),
    # v270 full-corpus run (195,635 corrected records, completed
    # 2026-12-14, final session d00ed6aa after supervisor resumes)
    # — same pinned protocol as the v71/v98/v143 evaluations.
    "v270": ("tinker://d00ed6aa-7215-5986-98c5-d03eca6e4a0e"
             ":train:0/sampler_weights/final"),
    # v247 blend arm A (control) run (105,399 records, completed
    # 2026-12-17, final session 5db7f07d) — queue run 1 of the
    # post-v371 queue, same pinned protocol as prior evaluations.
    "v247control": ("tinker://5db7f07d-6399-5900-83ed-086f94567ea1"
                    ":train:0/sampler_weights/final"),
    # v247 blend arm B (blend) run (105,472 records, completed
    # 2026-12-17, final session 722ff824) — queue run 2 of the
    # post-v371 queue, same pinned protocol as prior evaluations.
    "v247blend": ("tinker://722ff824-e503-5d1b-af86-8ca73dadb273"
                  ":train:0/sampler_weights/final"),
    # v371 natural-mixture run (239,132 corrected records, completed
    # 2026-12-18, final session b84b32c1) — queue run 3 of the
    # post-v371 queue, same pinned protocol as prior evaluations.
    "v371": ("tinker://b84b32c1-3caf-5473-b2bd-62a9674de0d7"
             ":train:0/sampler_weights/final"),
}

PAYMENT_WORDS = ("payment", "billing", "insufficient", "paid plan",
                 "upgrade", "credit card")


def is_payment_error(exc: BaseException) -> bool:
    msg = str(exc).lower()
    return any(w in msg for w in PAYMENT_WORDS)


async def sample_one(client, renderer, tokenizer, prompt_input,
                     sampling_params, rec, tag):
    delay = 5.0
    last_exc = None
    for attempt in range(7):
        try:
            resp = await client.sample(
                prompt=prompt_input, num_samples=1,
                sampling_params=sampling_params)
            seq = resp.sequences[0]
            tokens = list(seq.tokens)
            stop_reason = getattr(seq, "stop_reason", None)
            # Preferred decode: the renderer's own response parser.
            # get_text_content strips ThinkingParts, so `generated`
            # is the answer text only -- the counterpart of run 2's
            # special-token-stripped decode. On a malformed parse the
            # renderer returns the raw string, which we keep as-is
            # (honest raw output) and flag via the "parse" field.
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
            generated = generated.strip()
            raw = tokenizer.decode(tokens, skip_special_tokens=False)
            stopped_on_eos = stop_reason == "stop"
            stopped_cleanly = stopped_on_eos and \
                "<|message_user|>" not in raw
            return {"id": rec["id"], "family": rec.get("family"),
                    "set": tag, "generated": generated,
                    "stopped_cleanly": stopped_cleanly,
                    "stopped_on_eos": stopped_on_eos,
                    "stop_reason": stop_reason,
                    "parse": parse_flag,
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
    print(f"renderer: {renderer_name} (tokenizer model: "
          f"{FREE_MODEL_ID})")
    tokenizer = get_tokenizer(FREE_MODEL_ID)
    renderer = renderers.get_renderer(renderer_name, tokenizer)
    stop = renderer.get_stop_sequences()
    print(f"stop sequences: {stop}")

    service = tinker.ServiceClient()
    ckpt = ARMS[args.arm]
    if ckpt is None:
        client = await service.create_sampling_client(
            base_model=FREE_MODEL_ID).result_async()
        print(f"arm=base: base_model={FREE_MODEL_ID}")
    else:
        client = await service.create_sampling_client(
            model_path=ckpt).result_async()
        print(f"arm={args.arm}: model_path={ckpt}")

    sampling_params = tinker.SamplingParams(
        max_tokens=args.max_tokens, temperature=0.0, stop=stop,
        seed=1234)

    records = []  # (rec, tag, prompt_input)
    for fname in args.input:
        path = Path(fname)
        tag = path.stem
        for line in path.read_text().splitlines():
            if not line.strip():
                continue
            rec = json.loads(line)
            messages = []
            if rec.get("system"):
                messages.append({"role": "system",
                                 "content": rec["system"]})
            messages.append({"role": "user",
                             "content": rec["prompt"]})
            prompt_input = renderer.build_generation_prompt(messages)
            records.append((rec, tag, prompt_input))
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

    async def worker(rec, tag, prompt_input):
        nonlocal n_done
        async with sem:
            row = await sample_one(client, renderer, tokenizer,
                                   prompt_input, sampling_params,
                                   rec, tag)
        async with lock:
            with out_path.open("a") as fh:
                fh.write(json.dumps(row) + "\n")
            n_done += 1
            if n_done % 20 == 0 or n_done == len(todo):
                el = time.time() - t0
                print(f"  {n_done}/{len(todo)} done "
                      f"({el:.0f}s, {n_done / max(el, 1):.2f}/s)",
                      flush=True)

    await asyncio.gather(
        *(worker(rec, tag, pi) for rec, tag, pi in todo))
    print(f"finished: {len(todo)} new generations -> {out_path}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--arm", required=True, choices=sorted(ARMS))
    ap.add_argument("--input", nargs="+", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--max-tokens", type=int, default=768)
    ap.add_argument("--concurrency", type=int, default=4)
    args = ap.parse_args()
    return asyncio.run(run(args))


if __name__ == "__main__":
    sys.exit(main())
