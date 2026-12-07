#!/usr/bin/env python3
"""Probe (board #286): is FREE-ONLY continuation from the v98 final
checkpoint supported — i.e. can a NEW LoRA training run be seeded
from tinker://29f59deb...:train:0/weights/final on the free model
ID — WITHOUT launching training?

What this script does and does not do:
  * Creates a ServiceClient (credential via TINKER_CREDENTIAL_CMD,
    the custom.tinker surrogate pattern; the real key never appears).
  * Prints server capabilities (read-only).
  * Probes checkpoint existence by creating a SAMPLING client from
    the checkpoint's sampler_weights/final (no generation is run).
  * Probes continuation by calling
    create_training_client_from_state(weights/final) and awaiting
    the client handle. Client creation is session setup only.
  * It NEVER calls forward_backward, forward, optim_step, or any
    other compute/training method. No tokens are processed, so the
    probe is $0 by construction (free tier is $0/token regardless).

Run with the tinker-smoke venv python.
"""
from __future__ import annotations

import asyncio
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
YANGL = HERE.parent
HELPER = YANGL / "tinker-smoke" / "print_tinker_surrogate.py"

FREE_MODEL_ID = "thinkingmachines/Inkling-2-Mini:peft:65536:free"
CKPT = "tinker://29f59deb-6e95-588d-8a6a-e3de7c0d8b58:train:0"
CKPT_WEIGHTS = CKPT + "/weights/final"
CKPT_SAMPLER = CKPT + "/sampler_weights/final"


def setup_env() -> None:
    os.environ["TINKER_CREDENTIAL_CMD"] = f"{sys.executable} {HELPER}"
    os.environ.setdefault("TINKER_API_KEY", "via-credential-cmd")
    os.environ["NO_PROXY"] = "localhost,127.0.0.1"
    os.environ["no_proxy"] = "localhost,127.0.0.1"


async def main() -> int:
    setup_env()
    import tinker

    service = tinker.ServiceClient()
    print("== server capabilities ==")
    try:
        caps = await service.get_server_capabilities_async()
        print(caps)
    except Exception as e:
        print(f"get_server_capabilities failed: {type(e).__name__}: {e}")

    print("\n== checkpoint existence: sampling client from "
          "sampler_weights/final (no generation) ==")
    try:
        sampling_client = await service.create_sampling_client_async(
            model_path=CKPT_SAMPLER)
        print(f"OK: sampling client created: {type(sampling_client)}")
        print(f"    model_path accepted: {CKPT_SAMPLER}")
    except Exception as e:
        print(f"FAILED: {type(e).__name__}: {e}")

    print("\n== continuation probe: create_training_client_from_state "
          "(weights only, fresh optimizer; NO training step) ==")
    for label, kwargs in (
        ("base_model=FREE_MODEL_ID", {"base_model": FREE_MODEL_ID}),
        ("base_model=None (infer from checkpoint)", {}),
    ):
        try:
            client = await service.create_training_client_from_state_async(
                CKPT_WEIGHTS,
                user_metadata={"probe": "board286-continuation-check"},
                **kwargs)
            print(f"OK [{label}]: training client created: "
                  f"{type(client)}")
            for attr in ("model_id", "base_model", "_model_id"):
                if hasattr(client, attr):
                    print(f"    {attr} = {getattr(client, attr)!r}")
            break
        except Exception as e:
            print(f"FAILED [{label}]: {type(e).__name__}: {e}")

    print("\nNo forward_backward / optim_step / sampling compute was "
          "called. Probe complete.")
    return 0


if __name__ == "__main__":
    raise SystemExit(asyncio.run(main()))
