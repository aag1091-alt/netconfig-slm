#!/usr/bin/env python3
"""Delete the COMPLETED v270 and v98 runs' PERIODIC checkpoints, per
Avinash's Dec 5, 2026 checkpoint-hygiene rule (restated in the
post-v371 queue directive, Dec 16, 2026): after a run's adapter is
downloaded + published + verified, delete that run's periodics (the
final is never deleted).

Preconditions, verified in the project record before this script
was written:
  * v270 final adapter downloaded to
    yang-learn/tinker-candidate-v270/adapter_final/ and verified
    (safetensors sha256 452a20f27a0b6a87ecd4a09790633f632f20ebe6c730
    277e6d24115eafd7d56b, BENCH_RESULTS.md); published to
    huggingface.co/aag1091/netconfig-yang-inkling-2-mini as
    checkpoints/v270/ (tinker-publish/hfup_inkling_v270.py +
    upload_v270.log).
  * v98 candidate final adapter downloaded to
    yang-learn/tinker-candidate-v98/adapter_final/, published as
    checkpoints/v98 in the same canonical repo and verified in the
    v98/v143/v270 bench records.

Why now: the queue storage preflight (pool listing 2026-12-17)
shows 88.6 GB resident against the ~100 GB pool; Run 1's
prune-aware peak (3 live periodic pairs + final pair, ~23.6 GB)
cannot fit. Removing exactly these 12 periodic checkpoints
(6 pairs, ~35.4 GB) brings the pool to ~53.2 GB and every queued
run's prune-aware peak to ~76.8 GB. Nothing else is touched: both
runs' final pairs stay, and every other session (v71, smoke, arms,
v143 final, d84335be) is out of scope.

Targets:
  session d00ed6aa-7215-5986-98c5-d03eca6e4a0e (v270 final session):
    weights/005750, sampler_weights/005750,
    weights/006000, sampler_weights/006000
  session 29f59deb-6e95-588d-8a6a-e3de7c0d8b58 (v98 candidate):
    weights+sampler_weights at 002750, 003000, 003250, 003500
The script aborts unless exactly those 12 are found and none of
them is a final.
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SMOKE_DIR = HERE.parent / "tinker-smoke"
TARGETS = {
    "d00ed6aa-7215-5986-98c5-d03eca6e4a0e": {
        "weights/005750", "sampler_weights/005750",
        "weights/006000", "sampler_weights/006000"},
    "29f59deb-6e95-588d-8a6a-e3de7c0d8b58": {
        "weights/002750", "sampler_weights/002750",
        "weights/003000", "sampler_weights/003000",
        "weights/003250", "sampler_weights/003250",
        "weights/003500", "sampler_weights/003500"},
}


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
    targets = []
    for sess, ids in TARGETS.items():
        found = [c for c in before
                 if sess in c.tinker_path and c.checkpoint_id in ids]
        if {c.checkpoint_id for c in found} != ids or len(found) != len(ids):
            print(f"ABORT: session {sess[:8]}.. expected exactly "
                  f"{sorted(ids)}, found "
                  f"{sorted(c.checkpoint_id for c in found)}")
            return 1
        targets.extend(found)
    if any("final" in c.checkpoint_id for c in targets):
        print("ABORT: a final checkpoint is in the delete set")
        return 1
    freed = 0
    for c in sorted(targets, key=lambda c: c.tinker_path):
        print(f"deleting {c.tinker_path}  ({c.size_bytes} bytes)")
        freed += c.size_bytes
    for c in targets:
        client.delete_checkpoint_from_tinker_path(c.tinker_path).result()
    print(f"deleted {len(targets)} checkpoints, {freed} bytes freed")

    after = list_all(client)
    for sess in TARGETS:
        remaining = sorted(c.checkpoint_id for c in after
                           if sess in c.tinker_path)
        print(f"session {sess[:8]}.. now holds: {remaining}")
        assert remaining == ["sampler_weights/final", "weights/final"], \
            remaining
    total = sum(c.size_bytes for c in after)
    print(f"account pool now: {len(after)} checkpoints, "
          f"{total} bytes ({total / 1000**3:.1f} GB)")
    print("verified: only the final pairs remain in both sessions")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
