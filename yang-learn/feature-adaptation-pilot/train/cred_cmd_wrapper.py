#!/usr/bin/env python3
"""TINKER_CREDENTIAL_CMD wrapper for the pilot runs.

Calls the verified tinker-smoke helper (which prints the
custom.tinker hsurr: surrogate; the real key never leaves the vault)
as a subprocess and relays its stdout.

Why this exists: invoking the helper DIRECTLY as
TINKER_CREDENTIAL_CMD from the cookbook training process failed
repeatedly on 2026-12-18 with "TINKER_CREDENTIAL_CMD returned an
empty credential", while the same helper succeeded from every other
context (shell, plain asyncio subprocess, minimal SDK repro). The
extra subprocess hop through this wrapper made the training route
work reliably (bwd arm: 12 steps, exit 0; the log below shows both
SDK fetches returning the surrogate). Each call is logged to
cred_cmd_calls.log next to this file for auditability.
"""
import os
import subprocess
import sys
import time

REAL = ("/home/hatch/workspace/projects/small-ai-model-for-"
        "networking/netconfig-slm/yang-learn/tinker-smoke/"
        "print_tinker_surrogate.py")
LOG = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "cred_cmd_calls.log")


def main() -> int:
    t0 = time.time()
    p = subprocess.run([sys.executable, REAL], capture_output=True)
    try:
        with open(LOG, "a") as fh:
            fh.write(
                f"t={t0:.3f} pid={os.getpid()} ppid={os.getppid()} "
                f"rc={p.returncode} "
                f"out_prefix={p.stdout.decode()[:12]!r} "
                f"err={p.stderr.decode()[:120]!r} "
                f"dur={time.time() - t0:.3f}\n")
    except OSError:
        pass
    sys.stdout.write(p.stdout.decode())
    sys.stdout.flush()
    return p.returncode


if __name__ == "__main__":
    raise SystemExit(main())
