#!/usr/bin/env python3
"""Download the candidate run's final weights (the LoRA adapter)
from Tinker to ./adapter_final/.

NOTE on the path: the export loader in this SDK version only
accepts weights/ checkpoints ("only weights/ checkpoints are
supported"), so this downloads .../weights/final, not the
sampler_weights/ path (attempted first, rejected by the API with
exactly that message, 2026-12-06).

Credential route copied from tinker-bench/run_bench.py exactly:
the custom.tinker credential is injected as an hsurr:* surrogate
in-process and the SDK's auth routes through TINKER_CREDENTIAL_CMD
-> tinker-smoke/print_tinker_surrogate.py. The real key never
appears in this process or any log. NO_PROXY is trimmed to
localhost,127.0.0.1 (the inherited value crashes httpx parsing).

The cookbook weights.download() on a sampler_weights/ path exports
the checkpoint encrypted to a key generated for this download,
downloads and decrypts it, then deletes the export. This is a
weights export of an existing free-tier checkpoint — no training,
no sampling, no charge. If any error mentions payment/billing,
abort (free tier only; there is no paid fallback).

Usage:
  ../tinker-smoke/.venv/bin/python download_final_adapter.py
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SMOKE = HERE.parent / "tinker-smoke"
SKILL_BIN = "/opt/muse/skills/custom-connector-setup/bin"

SAMPLER_PATH = ("tinker://29f59deb-6e95-588d-8a6a-e3de7c0d8b58"
                ":train:0/weights/final")
OUT_DIR = HERE / "adapter_final"

PAYMENT_WORDS = ("payment", "billing", "insufficient", "paid plan",
                 "upgrade", "credit card")


def main() -> int:
    sys.path.insert(0, SKILL_BIN)
    from dynamic_credentials import dynamic_credential_entry

    entry = dynamic_credential_entry("custom.tinker")
    surrogate = str(entry.get("surrogate", "")).strip()
    if not surrogate.startswith("hsurr:"):
        print("credential entry did not return an hsurr: surrogate; "
              "refusing to run", file=sys.stderr)
        return 2
    os.environ["TINKER_API_KEY"] = surrogate
    helper = SMOKE / "print_tinker_surrogate.py"
    os.environ["TINKER_CREDENTIAL_CMD"] = f"{sys.executable} {helper}"
    os.environ["NO_PROXY"] = "localhost,127.0.0.1"
    os.environ["no_proxy"] = "localhost,127.0.0.1"
    print("credential: custom.tinker surrogate loaded in-process; "
          "SDK auth routes via TINKER_CREDENTIAL_CMD")
    print(f"downloading {SAMPLER_PATH} -> {OUT_DIR}")
    try:
        from tinker_cookbook import weights
        out = weights.download(tinker_path=SAMPLER_PATH,
                               output_dir=str(OUT_DIR))
    except Exception as exc:  # noqa: BLE001
        msg = str(exc).lower()
        if any(w in msg for w in PAYMENT_WORDS):
            print(f"PAYMENT-WALLED: download raised {exc!r}; "
                  "aborting (free tier only)", file=sys.stderr)
            return 3
        raise
    print(f"downloaded -> {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
