#!/usr/bin/env python3
"""Launcher for the pilot training runs (credential route).

Same verified pattern as tinker-v371/run_v371.py: the SDK rejects the
hsurr: surrogate as an API key, so auth goes through
TINKER_CREDENTIAL_CMD -> tinker-smoke/print_tinker_surrogate.py; the
real key never appears in this process. NO_PROXY is trimmed because
the inherited value crashes httpx URL parsing.

Usage (tinker-smoke venv python):
  run_pilot.py train --arm bwd [--epochs N]
  run_pilot.py sample --arm base|v71|bwd|fwd --input <jsonl> --out <jsonl>
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
YL = HERE.parents[2]  # yang-learn/
SMOKE = YL / "tinker-smoke"
SKILL_BIN = "/opt/muse/skills/custom-connector-setup/bin"


def setup_env() -> None:
    # Exactly the run_v371.py pattern (the verified training route):
    # a placeholder TINKER_API_KEY satisfies presence gates, and the
    # SDK fetches the hsurr: surrogate itself via
    # TINKER_CREDENTIAL_CMD. Do NOT fetch the surrogate in this parent
    # process: a parent-side dynamic_credential_entry call made the
    # SDK's own fetch come back empty (observed 2026-12-18, first
    # pilot launch attempt, both arms exit 1 before step 0).
    os.environ["TINKER_API_KEY"] = "via-credential-cmd"
    # Route through the pilot's wrapper (see cred_cmd_wrapper.py for
    # why: the direct helper call returned an empty credential under
    # the cookbook training process; the wrapper hop works). A
    # pre-set TINKER_CREDENTIAL_CMD is still respected.
    wrapper = HERE / "cred_cmd_wrapper.py"
    os.environ.setdefault(
        "TINKER_CREDENTIAL_CMD", f"{sys.executable} {wrapper}")
    os.environ["NO_PROXY"] = "localhost,127.0.0.1"
    os.environ["no_proxy"] = "localhost,127.0.0.1"
    print("credential: SDK will fetch the custom.tinker surrogate "
          "via TINKER_CREDENTIAL_CMD (real key stays in the vault)")


def main() -> int:
    if len(sys.argv) < 2 or sys.argv[1] not in ("train", "sample"):
        print(__doc__, file=sys.stderr)
        return 2
    setup_env()
    mode = sys.argv[1]
    sys.argv = [sys.argv[0]] + sys.argv[2:]
    if mode == "train":
        sys.path.insert(0, str(HERE))
        import train_pilot

        return train_pilot.main()
    sys.path.insert(0, str(HERE))
    import sample_dev

    return sample_dev.main()


if __name__ == "__main__":
    raise SystemExit(main())
