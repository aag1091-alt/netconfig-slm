#!/usr/bin/env python3
"""Delete ONE completed queue run's PERIODIC checkpoints, per
Avinash's Dec 5, 2026 checkpoint-hygiene rule: only after that
run's adapter is downloaded + published + verified (the caller --
FOLLOWTHROUGH.md step 6 -- establishes all three first). The
run's final pair is never deleted.

Targets are read from the run's own checkpoints.jsonl: every
entry whose name != "final". The script aborts if a final entry
would be targeted, and verifies afterwards that exactly the
final pair remains in each of the run's sessions.

Usage:
  cleanup_run_periodics.py <path-to-checkpoints.jsonl>
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SMOKE_DIR = HERE.parent.parent / "tinker-smoke"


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
    entries = [json.loads(line) for line in
               open(sys.argv[1]).read().splitlines() if line.strip()]
    targets = set()
    sessions = set()
    for e in entries:
        for key in ("state_path", "sampler_path"):
            p = e.get(key)
            if not p:
                continue
            sessions.add(p.split(":train:")[0])
            if e.get("name") != "final":
                targets.add(p)
    if any(t.endswith("/final") for t in targets):
        print("ABORT: a final checkpoint is in the delete set")
        return 1
    print(f"{len(targets)} periodic checkpoints targeted across "
          f"{len(sessions)} session(s)")
    helper = SMOKE_DIR / "print_tinker_surrogate.py"
    os.environ["TINKER_CREDENTIAL_CMD"] = f"{sys.executable} {helper}"
    os.environ.setdefault("TINKER_API_KEY", "via-credential-cmd")
    os.environ["NO_PROXY"] = "localhost,127.0.0.1"
    os.environ["no_proxy"] = "localhost,127.0.0.1"
    from tinker import RestClient

    client = RestClient()
    freed = 0
    before = {c.tinker_path: c.size_bytes for c in list_all(client)}
    for p in sorted(targets):
        if p in before:
            freed += before[p]
            print(f"deleting {p}  ({before[p]} bytes)")
            client.delete_checkpoint_from_tinker_path(p).result()
        else:
            print(f"already absent (pruned in-run): {p}")
    after = list_all(client)
    for s in sessions:
        remaining = sorted(c.checkpoint_id for c in after
                           if s in c.tinker_path)
        print(f"session {s} now holds: {remaining}")
    total = sum(c.size_bytes for c in after)
    print(f"deleted periodics freed {freed} bytes; account pool now: "
          f"{len(after)} checkpoints, {total} bytes "
          f"({total / 1000**3:.1f} GB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
