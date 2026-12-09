#!/usr/bin/env python3
"""Build the HF dataset-release files for the v143 corrected snapshot.

Holdouts are excluded BY CONSTRUCTION: this script reads exactly two
inputs —

  1. the corrected snapshot train file
     (tinker-snapshot-v143/corrected/train_v143_combined_corrected.jsonl)
  2. the v143-era dev files enumerated by
     tinker-snapshot-v143/build_snapshot_data.py
     (corpus/dev.jsonl + corpus/dev_v*_additions.jsonl, version <= 143)

— and nothing else. No holdout file (corpus holdout pools, the
bench214 held-out slice, benchmark files) is ever opened, so no
holdout record can leak into the release through this path.

The train file's sha256 is verified against the frozen snapshot
identity before anything is written; a mismatch aborts the build.

Output (in --out-dir):
  train.jsonl  — the snapshot records, unchanged
  dev.jsonl    — the v143-era dev records, unchanged
  RELEASE_MANIFEST.json — counts + hashes of what was built

Records are written in the source snapshot format
{"id", "family", "origin", "scenario_group", "prompt",
 "completion", "fact"} — the release format decision (raw records
vs a rendered chat format) belongs to the release step, not to this
builder; raw records keep every downstream rendering possible.

Usage:
  python3 package_dataset.py --out-dir ~/dataset-release-v143

This script is PREPARED, NOT RUN at pack build time (syntax-checked
only). Building the release files and uploading them are separate
steps; nothing here uploads anything.
"""
from __future__ import annotations

import argparse
import glob
import hashlib
import json
import re
import sys
from pathlib import Path

YANG_LEARN = Path(__file__).resolve().parent.parent.parent
SNAPSHOT = (
    YANG_LEARN
    / "tinker-snapshot-v143"
    / "corrected"
    / "train_v143_combined_corrected.jsonl"
)
EXPECTED_TRAIN_SHA256 = (
    "5a569ad94dc3ed920869b8f0e8b13f56d4358a96ea4a711e8f4756d58aff591b"
)
EXPECTED_TRAIN_RECORDS = 141_884
EXPECTED_DEV_RECORDS = 7_500
CORPUS = YANG_LEARN / "corpus"
DEV_MAX_VERSION = 143  # v143-era dev split only


def sha256_of(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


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


def copy_jsonl(sources: list[Path], dest: Path) -> int:
    n = 0
    with open(dest, "w", encoding="utf-8") as out:
        for src in sources:
            with open(src, encoding="utf-8") as fh:
                for line in fh:
                    if line.strip():
                        json.loads(line)  # validate; never relabel
                        out.write(line if line.endswith("\n") else line + "\n")
                        n += 1
    return n


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out-dir", required=True, type=Path)
    ap.add_argument("--snapshot", type=Path, default=SNAPSHOT)
    args = ap.parse_args()

    if not args.snapshot.exists():
        print(f"snapshot not found: {args.snapshot}", file=sys.stderr)
        return 1

    digest = sha256_of(args.snapshot)
    if digest != EXPECTED_TRAIN_SHA256:
        print(
            f"ABORT: snapshot sha256 {digest} != frozen identity "
            f"{EXPECTED_TRAIN_SHA256}. Refusing to package a "
            "different dataset than the one both models train on.",
            file=sys.stderr,
        )
        return 1

    args.out_dir.mkdir(parents=True, exist_ok=True)
    train_n = copy_jsonl([args.snapshot], args.out_dir / "train.jsonl")
    dev_sources = dev_files()
    dev_n = copy_jsonl(dev_sources, args.out_dir / "dev.jsonl")

    manifest = {
        "snapshot_train_file": str(args.snapshot),
        "snapshot_train_sha256": digest,
        "train_records": train_n,
        "dev_records": dev_n,
        "dev_sources": [str(p) for p in dev_sources],
        "holdouts_included": 0,
        "note": (
            "Holdouts excluded by construction: only the snapshot "
            "train file and the v143-era dev files were read."
        ),
    }
    (args.out_dir / "RELEASE_MANIFEST.json").write_text(
        json.dumps(manifest, indent=1, sort_keys=True) + "\n",
        encoding="utf-8",
    )

    print(f"train.jsonl: {train_n} records (expected {EXPECTED_TRAIN_RECORDS})")
    print(f"dev.jsonl:   {dev_n} records (expected {EXPECTED_DEV_RECORDS})")
    if train_n != EXPECTED_TRAIN_RECORDS or dev_n != EXPECTED_DEV_RECORDS:
        print("WARNING: counts differ from the frozen snapshot identity",
              file=sys.stderr)
        return 1
    print(f"release manifest written to {args.out_dir / 'RELEASE_MANIFEST.json'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
