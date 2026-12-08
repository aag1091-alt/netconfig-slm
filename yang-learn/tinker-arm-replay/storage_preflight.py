#!/usr/bin/env python3
"""Checkpoint-storage preflight (Codex board #292) for the
rebalanced rule+replay arm launch (board #298).

Lists every user checkpoint via the Tinker RestClient, reports
pool usage by bytes and count, identifies the keep set (v98
candidate final + its resume periodics, v71 final pair, smoke
final pair, the stray resume pair, and both completed arms'
final pairs), and forecasts this arm's peak: 76 steps at
save_every=250 produce no periodic checkpoints, so the arm
adds exactly one final state+sampler pair (~5.91 GB, the size
of every prior pair on this account). No deletions are
performed by this script, ever.
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SMOKE_DIR = HERE.parent / "tinker-smoke"
POOL_BYTES = 100 * 1000**3  # ~100 GB free checkpoint pool
PAIR_BYTES = 4_432_387_779 + 1_477_482_988  # state + sampler, prior runs

KEEP_PREFIXES = {
    "tinker://29f59deb-6e95-588d-8a6a-e3de7c0d8b58": "v98 candidate (arm seed; final + resume periodics)",
    "tinker://34e5bd11-7df6-52a1-a535-945764fc2a12": "v71 published final",
    "tinker://4b048051-7d8c-5e7b-825f-0bb2da33a7a0": "smoke final",
    "tinker://9ea5fbc8-3255-56a2-bab6-b1c4117114b4": "format-only arm final",
    "tinker://6f39d77d-1590-5bef-850d-d40fd4d771db": "rule-and-format arm final",
}


def main() -> int:
    helper = SMOKE_DIR / "print_tinker_surrogate.py"
    os.environ["TINKER_CREDENTIAL_CMD"] = f"{sys.executable} {helper}"
    os.environ.setdefault("TINKER_API_KEY", "via-credential-cmd")
    os.environ["NO_PROXY"] = "localhost,127.0.0.1"
    os.environ["no_proxy"] = "localhost,127.0.0.1"

    from tinker import RestClient

    client = RestClient()
    usage = client.get_current_checkpoint_storage_usage().result()
    item = usage.data[0]
    print(f"account usage: {item.checkpoint_count} checkpoints, "
          f"{item.size_bytes} bytes ({item.size_gigabytes:.2f} GiB), "
          f"storage rate ${usage.effective_rate_usd_per_gigabyte_month}"
          f"/GB-month, est. monthly cost ${item.estimated_monthly_cost_usd}")

    ckpts, offset = [], 0
    while True:
        resp = client.list_user_checkpoints(limit=100, offset=offset).result()
        page = resp.checkpoints or []
        ckpts.extend(page)
        if len(page) < 100:
            break
        offset += 100
    total = sum(c.size_bytes for c in ckpts)
    print(f"listed: {len(ckpts)} checkpoints, {total} bytes total")
    sessions: dict[str, list] = {}
    for c in ckpts:
        sess = c.tinker_path.split(":train:")[0].removeprefix("tinker://")
        sessions.setdefault(sess, []).append(c)
    for sess, items in sorted(sessions.items()):
        label = next((v for k, v in KEEP_PREFIXES.items()
                      if sess in k), "")
        b = sum(c.size_bytes for c in items)
        names = sorted(c.checkpoint_id for c in items)
        print(f"  session {sess[:8]}..: {len(items)} ckpts, {b} bytes "
              f"{('[' + label + ']') if label else ''} {names}")
    forecast = total + PAIR_BYTES
    print(f"forecast peak with this arm's final pair: {forecast} bytes "
          f"({forecast / 1000**3:.1f} GB of ~100 GB pool)")
    print("verdict:", "OK -- headroom sufficient"
          if forecast < POOL_BYTES else "BLOCKED -- quota risk")
    return 0 if forecast < POOL_BYTES else 1


if __name__ == "__main__":
    raise SystemExit(main())
