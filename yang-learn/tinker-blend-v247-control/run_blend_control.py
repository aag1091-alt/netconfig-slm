#!/usr/bin/env python3
"""Launcher for the Tinker free-tier blend_control FULL-CORPUS run.

Same credential route as the verified smoke/candidate launchers:
the SDK's ApiKeyAuthProvider rejects the hsurr: surrogate (no
'tml-' prefix), so auth goes through TINKER_CREDENTIAL_CMD ->
print_tinker_surrogate.py in tinker-smoke/, whose output the
runtime swaps for the real key on egress to the registered
Tinker hosts. The real key never appears in this process or any
log. NO_PROXY is trimmed because the VM's inherited value
crashes httpx URL parsing (Tinker traffic is not in NO_PROXY
either way and still transits the egress proxy).

Free tier only: train_blend_control.py hardcodes the free model ID. If
that ID is ever rejected, this stops -- no paid fallback exists.

Usage:
  python3 run_blend_control.py            # blend_control run (resumes only if
                                 # TINKER_RESUME_PATH is set)
  TINKER_RESUME_PATH=tinker://.../weights/step-N \
    python3 run_blend_control.py
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SMOKE_DIR = HERE.parent / "tinker-smoke"


def main() -> int:
    sys.path.insert(0, str(HERE))
    helper = SMOKE_DIR / "print_tinker_surrogate.py"
    if not helper.exists():
        print(f"missing credential helper: {helper}", file=sys.stderr)
        return 2
    # train_blend_control.py gates on either env var; the credential
    # command is the route that actually authenticates.
    os.environ["TINKER_CREDENTIAL_CMD"] = f"{sys.executable} {helper}"
    os.environ.setdefault("TINKER_API_KEY", "via-credential-cmd")
    os.environ["NO_PROXY"] = "localhost,127.0.0.1"
    os.environ["no_proxy"] = "localhost,127.0.0.1"
    print("credential: SDK will fetch the custom.tinker surrogate "
          "via TINKER_CREDENTIAL_CMD (real key stays in the vault)")

    import train_blend_control
    return train_blend_control.main()


if __name__ == "__main__":
    raise SystemExit(main())
