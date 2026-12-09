#!/usr/bin/env python3
"""Convert the frozen v143-corrected snapshot into MLX-LM LoRA files.

Input records are the model-agnostic snapshot format
{"id", "family", "prompt", "completion", ...}. Output is the MLX-LM
"chat" dataset format, one JSON object per line:

    {"messages": [{"role": "user", "content": <prompt>},
                  {"role": "assistant", "content": <completion>}]}

This mirrors the Tinker arms' training shape — a single user message
carrying the record's prompt, no system message — and the train
config (train_mlx.yaml) sets mask_prompt so only assistant tokens are
supervised, matching the Inkling recipe's TrainOnWhat =
ALL_ASSISTANT_MESSAGES.

Modes:

  full   train.jsonl = every snapshot train record (141,884);
         valid.jsonl = the v143-era dev split (7,500 records).
  pilot  train.jsonl = a deterministic 20,000-record slice of the
         snapshot (see selection rule below); valid.jsonl as in full.

Pilot selection rule (deterministic, seed-fixed):
  * group train records by "family";
  * sort each family's records by "id";
  * per-family quota = round(pilot_size * family_count / total),
    adjusted on the largest family so quotas sum to pilot_size;
  * sample each family's quota with random.Random(seed) over the
    id-sorted list;
  * concatenate the per-family samples and shuffle once with the
    same RNG stream.
  Same snapshot + same seed + same pilot size => identical slice,
  byte for byte. Default seed 1234, default pilot size 20000.

Dev split source: yang-learn/corpus/dev.jsonl plus
dev_v*_additions.jsonl with version <= 143, in version order — the
file set enumerated by tinker-snapshot-v143/build_snapshot_data.py.
Later corpus versions are NOT v143-era dev and are excluded.

Output directory layout follows the MLX-LM data convention:
<out-dir>/train.jsonl and <out-dir>/valid.jsonl.

Usage:
  python3 prep_data.py --mode pilot --out-dir ~/mlx-data-pilot
  python3 prep_data.py --mode full  --out-dir ~/mlx-data-full
  python3 prep_data.py --mode pilot --out-dir /tmp/smoke \
      --limit 200 --pilot-size 50        # smoke test only

--limit N reads only the first N snapshot lines (and first N dev
lines); it exists for smoke tests and must not be used for real runs.
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import random
import re
import sys
from pathlib import Path

YANG_LEARN = Path(__file__).resolve().parent.parent
DEFAULT_SNAPSHOT = (
    YANG_LEARN
    / "tinker-snapshot-v143"
    / "corrected"
    / "train_v143_combined_corrected.jsonl"
)
CORPUS = YANG_LEARN / "corpus"
DEV_MAX_VERSION = 143  # v143-era dev split only


def to_chat(record: dict) -> dict:
    return {
        "messages": [
            {"role": "user", "content": record["prompt"]},
            {"role": "assistant", "content": record["completion"]},
        ]
    }


def read_jsonl(path: Path, limit: int | None = None) -> list[dict]:
    rows = []
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            rows.append(json.loads(line))
            if limit is not None and len(rows) >= limit:
                break
    return rows


def dev_files() -> list[Path]:
    def ver_of(p: Path) -> int:
        m = re.search(r"_v(\d+)_", p.name)
        return int(m.group(1)) if m else 1

    files = [CORPUS / "dev.jsonl"]
    additions = sorted(
        (Path(p) for p in glob.glob(str(CORPUS / "dev_v*_additions.jsonl"))),
        key=ver_of,
    )
    files += [p for p in additions if ver_of(p) <= DEV_MAX_VERSION]
    return files


def read_dev(limit: int | None = None) -> list[dict]:
    rows: list[dict] = []
    for path in dev_files():
        rows.extend(read_jsonl(path))
    if limit is not None:
        rows = rows[:limit]
    return rows


def pilot_slice(records: list[dict], size: int, seed: int) -> list[dict]:
    if size >= len(records):
        return list(records)
    by_family: dict[str, list[dict]] = {}
    for rec in records:
        by_family.setdefault(rec["family"], []).append(rec)
    total = len(records)
    quotas: dict[str, int] = {}
    for fam, recs in by_family.items():
        recs.sort(key=lambda r: r["id"])
        quotas[fam] = round(size * len(recs) / total)
    # Fix rounding drift on the largest family so quotas sum to size.
    drift = size - sum(quotas.values())
    if drift:
        largest = max(by_family, key=lambda f: len(by_family[f]))
        quotas[largest] += drift
    rng = random.Random(seed)
    picked: list[dict] = []
    for fam in sorted(by_family):
        picked.extend(rng.sample(by_family[fam], quotas[fam]))
    rng.shuffle(picked)
    return picked


def write_jsonl(path: Path, rows: list[dict]) -> None:
    with open(path, "w", encoding="utf-8") as fh:
        for row in rows:
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--mode", choices=["full", "pilot"], required=True)
    ap.add_argument("--out-dir", required=True, type=Path)
    ap.add_argument("--snapshot", type=Path, default=DEFAULT_SNAPSHOT)
    ap.add_argument("--pilot-size", type=int, default=20000)
    ap.add_argument("--seed", type=int, default=1234)
    ap.add_argument(
        "--limit",
        type=int,
        default=None,
        help="smoke tests only: read at most N snapshot/dev lines",
    )
    args = ap.parse_args()

    if not args.snapshot.exists():
        print(f"snapshot not found: {args.snapshot}", file=sys.stderr)
        return 1

    train_records = read_jsonl(args.snapshot, args.limit)
    dev_records = read_dev(args.limit)

    if args.mode == "pilot":
        train_out = pilot_slice(train_records, args.pilot_size, args.seed)
    else:
        train_out = train_records

    args.out_dir.mkdir(parents=True, exist_ok=True)
    write_jsonl(args.out_dir / "train.jsonl", [to_chat(r) for r in train_out])
    write_jsonl(args.out_dir / "valid.jsonl", [to_chat(r) for r in dev_records])

    print(f"mode={args.mode} seed={args.seed}")
    print(f"snapshot records read: {len(train_records)}")
    print(f"train.jsonl written:   {len(train_out)}")
    print(f"valid.jsonl written:   {len(dev_records)}")
    print(f"out dir: {args.out_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
