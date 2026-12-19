#!/usr/bin/env python3
"""Launcher for the edge-study Tinker balanced-variant stages.

Identical to tinker-comparison/launch.py except the repo-root depth
(this directory sits one level deeper). Injects the connected
custom.tinker credential as an hsurr:* surrogate in-process
(TINKER_API_KEY) and routes SDK auth through TINKER_CREDENTIAL_CMD
(the local wrapper -> tinker-smoke helper). The surrogate is not
the real key: the runtime swaps it for the real credential only on
egress to the registered Tinker hosts. The real key never appears
in this process, any child, or any log.

Stages (each run as a subprocess with the tinker-smoke venv
python):
  preflight   live catalog + competing-job checks (no training)
  train       one-epoch LoRA fine-tune on the free model ID only
  eval        sample-set sampling + scoring
  all         preflight, then train, then eval (stops at the first
              failure; a blocked preflight means NO training call)

Usage: python3 launch.py [preflight|train|eval|all]
"""
from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
VENV_PY = (REPO / "yang-learn" / "tinker-smoke" / ".venv" / "bin"
           / "python")
SKILL_BIN = "/opt/muse/skills/custom-connector-setup/bin"
STAGES = {"preflight": "preflight.py", "train": "train_tinker.py",
          "eval": "eval_sample.py", "cross": "eval_cross.py"}


def setup_env() -> dict:
    sys.path.insert(0, SKILL_BIN)
    from dynamic_credentials import dynamic_credential_entry

    entry = dynamic_credential_entry("custom.tinker")
    surrogate = str(entry.get("surrogate", "")).strip()
    if not surrogate.startswith("hsurr:"):
        print("credential entry did not return an hsurr: surrogate; "
              "refusing to run", file=sys.stderr)
        raise SystemExit(2)
    env = dict(os.environ)
    env["TINKER_API_KEY"] = surrogate
    # The SDK rejects non-'tml-' keys via its primary resolver, then
    # falls back to TINKER_CREDENTIAL_CMD with no prefix check. Point
    # it at this study's wrapper around the tinker-smoke helper.
    env["TINKER_CREDENTIAL_CMD"] = (
        f"{VENV_PY} {HERE / 'cred_cmd_wrapper.py'}")
    # The VM's inherited NO_PROXY contains bracketed IPv6 entries
    # httpx fails to parse; trim it (Tinker traffic still transits
    # the egress proxy where the surrogate swap happens).
    env["NO_PROXY"] = "localhost,127.0.0.1"
    env["no_proxy"] = "localhost,127.0.0.1"
    print("credential: custom.tinker surrogate loaded in-process "
          "(real key stays in the vault); SDK auth routes via "
          "TINKER_CREDENTIAL_CMD")
    print(f"surrogate: starts_with_hsurr=True length={len(surrogate)}")
    return env


def main() -> int:
    stage = sys.argv[1] if len(sys.argv) > 1 else "all"
    if stage not in (*STAGES, "all"):
        print(__doc__)
        return 2
    env = setup_env()
    stages = list(STAGES) if stage == "all" else [stage]
    for name in stages:
        script = HERE / STAGES[name]
        print(f"=== stage: {name} ({script.name}) ===", flush=True)
        extra = sys.argv[2:] if name == "cross" else []
        rc = subprocess.run([str(VENV_PY), str(script), *extra],
                            env=env).returncode
        if rc != 0:
            print(f"stage {name} failed with exit {rc}; stopping",
                  file=sys.stderr)
            return rc
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
