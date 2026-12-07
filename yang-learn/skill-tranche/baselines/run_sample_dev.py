#!/usr/bin/env python3
"""Launcher for the skill-tranche dev-baseline sampling runs.

Same credential route and sampling implementation as
tinker-bench/run_bench.py + sample_bench.py (greedy, seed 1234,
tml_v0 renderer, free model ID, payment-error abort). The two
arms are the checkpoints named in board #278/#279 tasking by
their `weights/final` URIs; the sampling API rejects `weights/`
paths ("Sampling requires a sampler weights checkpoint"), so the
arms use the same checkpoints' `sampler_weights/final` form --
the exact paths every prior bench (bench214, holdout98,
NetConfEval) sampled:

  full      = published v71  tinker://34e5bd11-...:train:0/sampler_weights/final
  candidate = v98 candidate  tinker://29f59deb-...:train:0/sampler_weights/final

Usage:
  run_sample_dev.py sample --arm full|candidate \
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
    "full": ("tinker://34e5bd11-7df6-52a1-a535-945764fc2a12"
             ":train:0/sampler_weights/final"),
    "candidate": ("tinker://29f59deb-6e95-588d-8a6a-e3de7c0d8b58"
                  ":train:0/sampler_weights/final"),
}


def main() -> int:
    if len(sys.argv) < 2 or sys.argv[1] != "sample":
        print("usage: run_sample_dev.py sample [sample_bench args...]",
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
