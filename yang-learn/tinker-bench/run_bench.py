#!/usr/bin/env python3
"""Launcher for the Tinker free-tier benchmark runs.

Copies the verified credential pattern from tinker-smoke/run_smoke.py
exactly: the custom.tinker credential is injected as an hsurr:*
surrogate in-process (TINKER_API_KEY presence gate only) and the
SDK's auth routes through TINKER_CREDENTIAL_CMD ->
tinker-smoke/print_tinker_surrogate.py, whose output the runtime
swaps for the real key on egress to the registered Tinker hosts.
The real key never appears in this process or any log. NO_PROXY is
trimmed to localhost,127.0.0.1 because the VM's inherited value
crashes httpx URL parsing.

Free tier only: sample_bench.py hardcodes the free model ID and
checkpoints derived from it. If the free ID is rejected this stops;
there is no paid fallback.

Usage:
  run_bench.py sample --arm base --input ../corpus/benchmark.jsonl \
      ../held_out.jsonl --out gens_bench_base.jsonl
  (all args after "sample" go to sample_bench.py)
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SMOKE = HERE.parent / "tinker-smoke"
SKILL_BIN = "/opt/muse/skills/custom-connector-setup/bin"


def main() -> int:
    if len(sys.argv) < 2 or sys.argv[1] != "sample":
        print("usage: run_bench.py sample [sample_bench args...]",
              file=sys.stderr)
        return 2
    sys.path.insert(0, SKILL_BIN)
    sys.path.insert(0, str(HERE))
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
    print("credential: custom.tinker surrogate loaded in-process "
          "(real key stays in the vault); SDK auth routes via "
          "TINKER_CREDENTIAL_CMD (no tml- prefix check there)")
    print(f"surrogate: starts_with_hsurr=True length={len(surrogate)}")

    sys.argv = [str(HERE / "sample_bench.py")] + sys.argv[2:]
    import sample_bench
    return sample_bench.main()


if __name__ == "__main__":
    raise SystemExit(main())
