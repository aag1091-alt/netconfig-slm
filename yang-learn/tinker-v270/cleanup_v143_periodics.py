#!/usr/bin/env python3
"""Delete the v143 full-corpus run's PERIODIC checkpoints, per
Avinash's Dec 5, 2026 checkpoint-hygiene rule: after a run's
adapter is downloaded + published + verified, delete that run's
periodics (the final is never deleted).

Preconditions, all verified in the project record before this
script was written:
  * v143 final adapter downloaded to
    yang-learn/tinker-candidate-v143/adapter_final/ and verified;
  * published to huggingface.co/aag1091/netconfig-yang-inkling-2-mini
    as checkpoints/v143/ and live-verified (sha256
    6d99321d6f531afd5611ff52e4139ee8b4a8b5285ecf29da17852514839a5052);
  * local backup hash-matches HF exactly.

Why now: the v270 storage preflight (PREFLIGHT.md) forecasts a
prune-aware peak of 106.4 GB against the ~100 GB free pool with
the v143 periodics still resident -- BLOCKED. Removing exactly
these 4 periodic checkpoints (2 pairs, ~11.8 GB) brings the
forecast to ~94.6 GB. Nothing else is touched: the v143 final
pair stays, and every other session (v71, v98, smoke, arms) is
out of scope -- the broader cleanup scope remains Codex's call.

Targets (session b4d9d509-544c-57fd-b1ad-d3d8a51cacaf):
  weights/004000, sampler_weights/004000,
  weights/004250, sampler_weights/004250.
The script aborts unless exactly those 4 are found and none of
them is a final.
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SMOKE_DIR = HERE.parent / "tinker-smoke"
SESSION = "b4d9d509-544c-57fd-b1ad-d3d8a51cacaf"
TARGET_IDS = {"weights/004000", "sampler_weights/004000",
              "weights/004250", "sampler_weights/004250"}


def list_all(client):
    ckpts, offset = [], 0
    while True:
        resp = client.list_user_checkpoints(limit=100,
                                            offset=offset).result()
        page = resp.checkpoints or []
        ckpts.extend(page)
        if len(page) < 100:
            return ckpts
        offset += 100


def main() -> int:
    helper = SMOKE_DIR / "print_tinker_surrogate.py"
    os.environ["TINKER_CREDENTIAL_CMD"] = f"{sys.executable} {helper}"
    os.environ.setdefault("TINKER_API_KEY", "via-credential-cmd")
    os.environ["NO_PROXY"] = "localhost,127.0.0.1"
    os.environ["no_proxy"] = "localhost,127.0.0.1"

    from tinker import RestClient

    client = RestClient()
    before = list_all(client)
    targets = [c for c in before
               if SESSION in c.tinker_path
               and c.checkpoint_id in TARGET_IDS]
    found = {c.checkpoint_id for c in targets}
    if found != TARGET_IDS or len(targets) != 4:
        print(f"ABORT: expected exactly the 4 v143 periodics, "
              f"found {sorted(found)} ({len(targets)} entries)")
        return 1
    if any("final" in c.checkpoint_id for c in targets):
        print("ABORT: a final checkpoint is in the delete set")
        return 1
    freed = 0
    for c in sorted(targets, key=lambda c: c.tinker_path):
        print(f"deleting {c.tinker_path}  ({c.size_bytes} bytes)")
        freed += c.size_bytes
    for c in targets:
        client.delete_checkpoint_from_tinker_path(c.tinker_path).result()
    print(f"deleted 4 checkpoints, {freed} bytes freed")

    after = list_all(client)
    remaining = sorted(c.checkpoint_id for c in after
                       if SESSION in c.tinker_path)
    total = sum(c.size_bytes for c in after)
    print(f"v143 session now holds: {remaining}")
    print(f"account pool now: {len(after)} checkpoints, "
          f"{total} bytes ({total / 1000**3:.1f} GB)")
    assert remaining == ["sampler_weights/final", "weights/final"], \
        remaining
    print("verified: only the v143 final pair remains in the session")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
