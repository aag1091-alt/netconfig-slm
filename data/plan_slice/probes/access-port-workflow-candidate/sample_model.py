#!/usr/bin/env python3
"""Model-edit stage sampler for the access-port workflow test.

Samples the v98 CANDIDATE yang-learn Inkling adapter (the
candidate run's final checkpoint, 118,325 cleaned records) through
the Tinker free tier,
from its sampler checkpoint — the same weights as the published HF
adapter, the same credential route, renderer resolution, and prompt
shape as yang-learn/tinker-bench (run_bench.py / sample_bench.py):

  * credential: custom.tinker hsurr:* surrogate in-process;
    TINKER_CREDENTIAL_CMD -> yang-learn/tinker-smoke/
    print_tinker_surrogate.py (the real key never enters this
    process); NO_PROXY trimmed (the VM's inherited value crashes
    httpx).
  * renderer: tml_v0 resolved from the free model ID (default
    thinking effort 0.9, as trained — not overridden).
  * prompt: a single user message carrying the yang-learn typed_edit
    training scaffold verbatim (see model_prompt.txt, written by
    this script from the same string it sends).

Attempts (pre-registered in target.json): greedy (temp 0, seed
1234), then temp 0.7 seed 20261205, then temp 0.7 seed 20261206;
max_tokens 768 throughout. All attempts are written to
model_generations.jsonl; the pipeline rule (first attempt that
parses as a JSON object with an "edits" list) is applied by
run_workflow.py, not here.

Free tier only: the model ID and the checkpoint derived from it are
hardcoded; a payment-shaped error aborts the run.

Run with the tinker venv:
  yang-learn/tinker-smoke/.venv/bin/python \
    data/plan_slice/probes/access-port-workflow-candidate/sample_model.py
"""
from __future__ import annotations

import asyncio
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]  # netconfig-slm/
SMOKE = REPO / "yang-learn" / "tinker-smoke"
SKILL_BIN = "/opt/muse/skills/custom-connector-setup/bin"

FREE_MODEL_ID = "thinkingmachines/Inkling-2-Mini:peft:65536:free"
FULL_SAMPLER = ("tinker://29f59deb-6e95-588d-8a6a-e3de7c0d8b58"
                ":train:0/sampler_weights/final")

ATTEMPTS = [
    {"n": 1, "temperature": 0.0, "seed": 1234},
    {"n": 2, "temperature": 0.7, "seed": 20261205},
    {"n": 3, "temperature": 0.7, "seed": 20261206},
]
MAX_TOKENS = 768

PAYMENT_WORDS = ("payment", "billing", "insufficient", "paid plan",
                 "upgrade", "credit card")

SCAFFOLD = ("Return the typed edit that transforms the state below as "
            "instructed — the edit operations only, not the full state. "
            "Each edit names its target list and key. Preserve every "
            "value the edit does not touch.\n\nEdit: {request}\n\n"
            "State:\n{state}")


def setup_credentials() -> None:
    sys.path.insert(0, SKILL_BIN)
    from dynamic_credentials import dynamic_credential_entry

    entry = dynamic_credential_entry("custom.tinker")
    surrogate = str(entry.get("surrogate", "")).strip()
    if not surrogate.startswith("hsurr:"):
        raise SystemExit("credential entry did not return an hsurr: "
                         "surrogate; refusing to run")
    os.environ["TINKER_API_KEY"] = surrogate
    helper = SMOKE / "print_tinker_surrogate.py"
    if not helper.exists():
        raise SystemExit(f"credential helper not found: {helper}")
    os.environ["TINKER_CREDENTIAL_CMD"] = f"{sys.executable} {helper}"
    os.environ["NO_PROXY"] = "localhost,127.0.0.1"
    os.environ["no_proxy"] = "localhost,127.0.0.1"
    print("credential: custom.tinker surrogate loaded in-process "
          "(real key stays in the vault)")


def build_prompt() -> str:
    request = (HERE / "request.txt").read_text().strip()
    state = json.loads((HERE / "state_S.json").read_text())
    prompt = SCAFFOLD.format(request=request,
                             state=json.dumps(state, indent=1))
    (HERE / "model_prompt.txt").write_text(prompt + "\n")
    return prompt


def parse_check(text: str) -> dict:
    try:
        obj = json.loads(text)
    except Exception as exc:  # noqa: BLE001
        return {"ok": False, "error": f"not JSON: {exc}"}
    if not isinstance(obj, dict):
        return {"ok": False, "error": "JSON is not an object"}
    if not isinstance(obj.get("edits"), list):
        return {"ok": False, "error": "no 'edits' list"}
    return {"ok": True, "n_edits": len(obj["edits"])}


async def run() -> int:
    import tinker
    from tinker_cookbook import model_info, renderers
    from tinker_cookbook.renderers import get_text_content
    from tinker_cookbook.tokenizer_utils import get_tokenizer

    prompt = build_prompt()
    renderer_name = model_info.get_recommended_renderer_name(
        FREE_MODEL_ID)
    print(f"renderer: {renderer_name}")
    tokenizer = get_tokenizer(FREE_MODEL_ID)
    renderer = renderers.get_renderer(renderer_name, tokenizer)
    stop = renderer.get_stop_sequences()
    prompt_input = renderer.build_generation_prompt(
        [{"role": "user", "content": prompt}])

    service = tinker.ServiceClient()
    client = await service.create_sampling_client(
        model_path=FULL_SAMPLER).result_async()
    print(f"sampling client: model_path={FULL_SAMPLER}")

    rows = []
    for att in ATTEMPTS:
        params = tinker.SamplingParams(
            max_tokens=MAX_TOKENS, temperature=att["temperature"],
            stop=stop, seed=att["seed"])
        resp = await client.sample(
            prompt=prompt_input, num_samples=1,
            sampling_params=params).result_async()
        seq = resp.sequences[0]
        tokens = list(seq.tokens)
        stop_reason = getattr(seq, "stop_reason", None)
        generated = None
        parse_flag = None
        try:
            parsed = renderer.parse_response(tokens)
            if isinstance(parsed, tuple):
                message, parse_flag = parsed[0], str(parsed[1])
            else:
                message = parsed
            generated = get_text_content(message)
        except Exception:  # noqa: BLE001
            generated = None
        if generated is None:
            generated = tokenizer.decode(
                tokens, skip_special_tokens=True)
        generated = generated.strip()
        row = {"attempt": att["n"],
               "temperature": att["temperature"],
               "seed": att["seed"], "max_tokens": MAX_TOKENS,
               "generated": generated,
               "stop_reason": stop_reason,
               "stopped_on_eos": stop_reason == "stop",
               "output_tokens": len(tokens),
               "renderer_parse": parse_flag,
               "parse_check": parse_check(generated)}
        rows.append(row)
        print(f"attempt {att['n']}: tokens={len(tokens)} "
              f"stop={stop_reason} parse={row['parse_check']}",
              flush=True)
        for exc_word in PAYMENT_WORDS:
            if exc_word in generated.lower():
                print(f"warning: generation mentions {exc_word!r} "
                      "(not an API error; recorded as-is)")

    out = HERE / "model_generations.jsonl"
    with out.open("w") as fh:
        for row in rows:
            fh.write(json.dumps(row) + "\n")
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    setup_credentials()
    raise SystemExit(asyncio.run(run()))
