#!/usr/bin/env python3
"""Checkpoint-storage preflight (Codex board #292) for the v143
full-corpus run launch (Dec 7, 2026, Avinash's direct word in chat).

Lists every user checkpoint via the Tinker RestClient, reports
pool usage by bytes and count, identifies the keep set (v71 final
pair, v98 candidate seed/finals + resume periodics, smoke final
pair, the three completed arms' final pairs), and forecasts this
run's peak two ways:

  * unpruned: 3,294 steps at save_every=250 -> 24 periodic pairs
    + 1 final pair on top of the current pool;
  * prune-aware: the run's prune watcher (Avinash's Dec 5, 2026
    hygiene rule -- periodics pruned down to the newest 2, final
    never pruned) with PRUNE_EVERY=1 bounds the run's live
    footprint to ~3 periodic pairs + the final pair. (The v98
    run's cadence of 10 was calibrated to a ~53 GB-free pool;
    with ~35 GB free the trigger tightens to 1 -- the keep rule
    itself, newest 2 and final-never-pruned, is unchanged.)

Verdict is OK only if the prune-aware peak fits the ~100 GB
pool. No deletions are performed by this script, ever.
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SMOKE_DIR = HERE.parent / "tinker-smoke"
POOL_BYTES = 100 * 1000**3  # ~100 GB free checkpoint pool
PAIR_BYTES = 4_432_387_779 + 1_477_482_988  # state + sampler, prior runs

KEEP_PREFIXES = {
    "tinker://29f59deb-6e95-588d-8a6a-e3de7c0d8b58": "v98 candidate (final + resume periodics)",
    "tinker://34e5bd11-7df6-52a1-a535-945764fc2a12": "v71 published final",
    "tinker://4b048051-7d8c-5e7b-825f-0bb2da33a7a0": "smoke final",
    "tinker://9ea5fbc8-3255-56a2-bab6-b1c4117114b4": "format-only arm final",
    "tinker://6f39d77d-1590-5bef-850d-d40fd4d771db": "rule-and-format arm final",
    "tinker://597afc24-c0b6-56ee-ada9-ffe58b04d348": "replay arm final",
    "tinker://b4d9d509-544c-57fd-b1ad-d3d8a51cacaf": "v143 full-corpus final",
    "tinker://d00ed6aa-7215-5986-98c5-d03eca6e4a0e": "v270 full-corpus final",
    "tinker://29f59deb-6e95-588d-8a6a-e3de7c0d8b58": "v98 candidate final",
}

TOTAL_STEPS = 3294
SAVE_EVERY = 250
N_PERIODIC = TOTAL_STEPS // SAVE_EVERY  # 24 (steps 250..6000)
PRUNE_EVERY = 1
PRUNE_KEEP = 2
# With the prune watcher polling every 60s and saves ~18 min
# apart, live periodics peak at PRUNE_KEEP + PRUNE_EVERY.
LIVE_PERIODIC_PEAK = PRUNE_KEEP + PRUNE_EVERY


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
    keep_bytes = 0
    for sess, items in sorted(sessions.items()):
        label = next((v for k, v in KEEP_PREFIXES.items()
                      if sess in k), "")
        b = sum(c.size_bytes for c in items)
        if label:
            keep_bytes += b
        names = sorted(c.checkpoint_id for c in items)
        print(f"  session {sess[:8]}..: {len(items)} ckpts, {b} bytes "
              f"{('[' + label + ']') if label else ''} {names}")
    print(f"keep set: {keep_bytes} bytes across "
          f"{sum(1 for s in sessions if any(s in k for k in KEEP_PREFIXES))} "
          f"sessions (must stay intact)")

    unpruned = total + (N_PERIODIC + 1) * PAIR_BYTES
    pruned = total + (LIVE_PERIODIC_PEAK + 1) * PAIR_BYTES
    print(f"forecast unpruned peak: {unpruned} bytes "
          f"({unpruned / 1000**3:.1f} GB of ~100 GB pool) -- "
          f"{N_PERIODIC} periodics + final, no pruning")
    print(f"forecast prune-aware peak (PRUNE_EVERY={PRUNE_EVERY}, "
          f"keep newest {PRUNE_KEEP}): {pruned} bytes "
          f"({pruned / 1000**3:.1f} GB of ~100 GB pool) -- live "
          f"periodics peak {LIVE_PERIODIC_PEAK} pairs + final pair")
    ok = pruned < POOL_BYTES
    print("verdict:", "OK -- prune-aware peak fits the pool"
          if ok else "BLOCKED -- pool cannot hold this run even "
          "with pruning; do not launch")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
