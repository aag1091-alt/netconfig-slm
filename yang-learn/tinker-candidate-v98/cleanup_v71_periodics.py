#!/usr/bin/env python3
"""Delete the v71 full run's PERIODIC checkpoints from Tinker.

Authorized by Avinash in chat Dec 5, 2026 ("do the cleanup --
release the oldest which is already pushed to hugging face"),
after launch attempt 1 of the candidate run was blocked by
tinker.BillingError 402 (free checkpoint storage full).

Deletes ONLY the periodic checkpoints listed in
../tinker-full/tinker-full-logs/checkpoints.jsonl (every entry
whose name != "final": both its state and sampler paths).
Hard guards -- this script refuses to delete:
  * any path ending in "/final" (the v71 final is the published
    arm for the planned head-to-head bench; the smoke final is
    kept too),
  * any path from the smoke session (4b048051-...),
  * any path not present in the account's checkpoint pool.

Writes checkpoint_cleanup_v71.json next to this script with the
before/after pool listings and the deleted paths.

Auth: same surrogate route as run_candidate.py
(TINKER_CREDENTIAL_CMD -> tinker-smoke/print_tinker_surrogate.py;
the real key never appears in this process).
"""
from __future__ import annotations

import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
SMOKE_DIR = HERE.parent / "tinker-smoke"
V71_CHECKPOINTS = (HERE.parent / "tinker-full" / "tinker-full-logs"
                   / "checkpoints.jsonl")
RECORD_FILE = HERE / "checkpoint_cleanup_v71.json"

PROTECTED_SUBSTRINGS = (
    "/final",                      # any final checkpoint
    "4b048051-7d8c-5e7b-825f-0bb2da33a7a0",  # smoke run session
)
V71_FINAL_STATE = ("tinker://34e5bd11-7df6-52a1-a535-945764fc2a12"
                   ":train:0/weights/final")
V71_FINAL_SAMPLER = ("tinker://34e5bd11-7df6-52a1-a535-945764fc2a12"
                     ":train:0/sampler_weights/final")
SMOKE_FINAL_SAMPLER = ("tinker://4b048051-7d8c-5e7b-825f-0bb2da33a7a0"
                       ":train:0/sampler_weights/final")


def build_delete_list() -> list[str]:
    paths: list[str] = []
    for line in V71_CHECKPOINTS.read_text().splitlines():
        line = line.strip()
        if not line:
            continue
        entry = json.loads(line)
        if entry["name"] == "final":
            continue
        paths.append(entry["state_path"])
        paths.append(entry["sampler_path"])
    # Hard guards, checked before anything is sent to the API.
    for p in paths:
        for bad in PROTECTED_SUBSTRINGS:
            if bad in p:
                raise SystemExit(f"GUARD: refusing delete list, {p} "
                                 f"matches protected {bad!r}")
    assert V71_FINAL_STATE not in paths
    assert V71_FINAL_SAMPLER not in paths
    assert SMOKE_FINAL_SAMPLER not in paths
    return paths


def list_pool(client) -> list[dict]:
    out: list[dict] = []
    offset = 0
    while True:
        resp = client.list_user_checkpoints(limit=100,
                                            offset=offset).result()
        batch = resp.checkpoints
        for c in batch:
            out.append({
                "tinker_path": c.tinker_path,
                "checkpoint_id": c.checkpoint_id,
                "checkpoint_type": str(c.checkpoint_type),
                "size_bytes": c.size_bytes,
                "expires_at": (c.expires_at.isoformat()
                               if c.expires_at else None),
            })
        if len(batch) < 100:
            return out
        offset += 100


def main() -> int:
    helper = SMOKE_DIR / "print_tinker_surrogate.py"
    if not helper.exists():
        print(f"missing credential helper: {helper}", file=sys.stderr)
        return 2
    os.environ["TINKER_CREDENTIAL_CMD"] = f"{sys.executable} {helper}"
    os.environ.setdefault("TINKER_API_KEY", "via-credential-cmd")
    os.environ["NO_PROXY"] = "localhost,127.0.0.1"
    os.environ["no_proxy"] = "localhost,127.0.0.1"

    delete_list = build_delete_list()
    print(f"delete list: {len(delete_list)} paths "
          f"(v71 periodics, state + sampler)")

    from tinker import RestClient
    client = RestClient()

    before = list_pool(client)
    before_paths = {c["tinker_path"] for c in before}
    total_bytes = sum(c["size_bytes"] or 0 for c in before)
    print(f"pool BEFORE: {len(before)} checkpoints, "
          f"{total_bytes / 1e9:.2f} GB total")
    for c in before:
        print(f"  {c['tinker_path']}  "
              f"{(c['size_bytes'] or 0) / 1e9:.2f} GB  "
              f"expires {c['expires_at']}")

    to_delete = [p for p in delete_list if p in before_paths]
    missing = [p for p in delete_list if p not in before_paths]
    if missing:
        print(f"NOTE: {len(missing)} listed periodics not in pool "
              f"(already gone?): {missing}")

    deleted: list[str] = []
    failed: list[dict] = []
    for p in to_delete:
        try:
            client.delete_checkpoint_from_tinker_path(p).result()
            deleted.append(p)
            print(f"deleted: {p}")
        except Exception as e:
            failed.append({"path": p, "error": repr(e)})
            print(f"FAILED: {p}: {e!r}")

    after = list_pool(client)
    after_paths = {c["tinker_path"] for c in after}
    total_after = sum(c["size_bytes"] or 0 for c in after)
    print(f"pool AFTER: {len(after)} checkpoints, "
          f"{total_after / 1e9:.2f} GB total")
    for c in after:
        print(f"  {c['tinker_path']}  "
              f"{(c['size_bytes'] or 0) / 1e9:.2f} GB  "
              f"expires {c['expires_at']}")

    still_there = [p for p in deleted if p in after_paths]
    protected_ok = {
        "v71_final_state": V71_FINAL_STATE in after_paths,
        "v71_final_sampler": V71_FINAL_SAMPLER in after_paths,
        "smoke_final_sampler": SMOKE_FINAL_SAMPLER in after_paths,
    }
    print(f"protected finals present after: {protected_ok}")
    if still_there:
        print(f"WARNING: {len(still_there)} deleted paths still "
              f"listed: {still_there}")

    record = {
        "when_utc": datetime.now(timezone.utc).isoformat(),
        "authorized_by": "Avinash, chat, 2026-12-05",
        "delete_list_source": str(V71_CHECKPOINTS),
        "deleted": deleted,
        "failed": failed,
        "listed_but_not_in_pool": missing,
        "pool_before": before,
        "pool_after": after,
        "protected_finals_present_after": protected_ok,
        "deleted_paths_still_listed": still_there,
    }
    RECORD_FILE.write_text(json.dumps(record, indent=2) + "\n")
    print(f"record written: {RECORD_FILE}")
    if failed or still_there or not all(protected_ok.values()):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
