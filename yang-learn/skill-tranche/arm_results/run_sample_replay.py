#!/usr/bin/env python3
"""Launcher for the rebalanced rule+replay arm scoring runs.

Identical credential route and sampling implementation to the
arm launcher (run_sample_arms.py): greedy, seed 1234, tml_v0
renderer, free model ID, payment-error abort. The arm is the
board #298 rebalanced continuation, sampled at its
sampler_weights/final path (the API rejects weights/ paths
for sampling):

  arm_replay = rebalanced rule+replay arm, session 597afc24-...

Usage:
  run_sample_replay.py sample --arm arm_replay \
      --input INPUT.jsonl --out GENS.jsonl [--max-tokens 768]
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BENCH = HERE.parent.parent / "tinker-bench"
SMOKE = HERE.parent.parent / "tinker-smoke"
SKILL_BIN = "/opt/muse/skills/custom-connector-setup/bin"

ARMS = {
    "arm_replay": ("tinker://597afc24-c0b6-56ee-ada9-ffe58b04d348"
                   ":train:0/sampler_weights/final"),
}


def main() -> int:
    if len(sys.argv) < 2 or sys.argv[1] != "sample":
        print("usage: run_sample_replay.py sample [sample_bench args...]",
              file=sys.stderr)
        return 2
    sys.path.insert(0, SKILL_BIN)
    sys.path.insert(0, str(BENCH))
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

    import sample_bench
    sample_bench.ARMS = ARMS
    sys.argv = [str(BENCH / "sample_bench.py")] + sys.argv[2:]
    return sample_bench.main()


if __name__ == "__main__":
    raise SystemExit(main())
