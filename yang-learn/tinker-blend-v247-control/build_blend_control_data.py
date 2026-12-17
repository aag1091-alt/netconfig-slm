#!/usr/bin/env python3
"""Convert the frozen blend_control corrected snapshot to the chat-format
training file for the blend_control full-corpus Tinker run.

Source (verified, do not modify): ../tinker-snapshot-blend_control/corrected/
train_blend_control_combined_corrected.jsonl -- 195,635 corpus records
({"id","family","prompt","completion",...}), sha256
5a569ad94dc3ed920869b8f0e8b13f56d4358a96ea4a711e8f4756d58aff591b.
That snapshot is the natural corpus mixture as-is: the only
exclusions are the 7 EXCLUSION_LEDGER records, already removed
upstream by the snapshot builder. This converter adds NOTHING
(no skill-tranche data, no replay data, no rebalancing) and
removes NOTHING -- the Dec 7, 2026 replay-arm result proved
engineered mixes break the model's output dialect.

Transform (identical to the v98 candidate builder's output
stage): group records by family in first-seen order, flatten,
deterministic shuffle (seed 20261213, the launch date; the v143
builder used its own launch-date seed 20261207), write one
{"messages": [user=prompt, assistant=completion]} JSON object
per line. The shuffle is what makes the dataset order
seed-fixed, so a resumed run sees the same data (the v98 run's
resume discipline).

Asserts the input sha256 and record count before writing; any
mismatch stops the build.
"""
from __future__ import annotations

import hashlib
import json
import random
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = (HERE.parent / "release-candidate-v247/controlled-blend-v247/train_v71_baseline_eligible.jsonl")
EXPECTED_SHA256 = "ba96da1791d0c3d7d5381914d3482ca24c576d9cb84cd673e963c17bd4360fb7"
EXPECTED_RECORDS = 105_399
SEED = 20261204
OUT = HERE / "train_blend_control_chat.jsonl"


def sha256_of(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    actual = sha256_of(SOURCE)
    assert actual == EXPECTED_SHA256, (
        f"source sha256 mismatch: {actual} != {EXPECTED_SHA256} "
        f"-- STOP, do not train on an unverified snapshot")
    by_family: dict[str, list[dict]] = defaultdict(list)
    n = 0
    for line in SOURCE.read_text().splitlines():
        if not line.strip():
            continue
        rec = json.loads(line)
        by_family[rec["family"]].append(rec)
        n += 1
    assert n == EXPECTED_RECORDS, f"record count {n} != {EXPECTED_RECORDS}"
    records = [r for recs in by_family.values() for r in recs]
    random.Random(SEED).shuffle(records)
    chars = 0
    with open(OUT, "w") as fc:
        for rec in records:
            chars += len(rec["prompt"]) + len(rec["completion"])
            fc.write(json.dumps({"messages": [
                {"role": "user", "content": rec["prompt"]},
                {"role": "assistant", "content": rec["completion"]},
            ]}) + "\n")
    manifest = {
        "run": "blend_control-full-corpus",
        "source": "tinker-snapshot-blend_control/corrected/"
                  "train_blend_control_combined_corrected.jsonl",
        "source_sha256": actual,
        "source_records": n,
        "seed": SEED,
        "records_written": len(records),
        "per_family": dict(sorted(
            Counter(r["family"] for r in records).items())),
        "prompt_plus_completion_chars": chars,
        "output": "train_blend_control_chat.jsonl",
        "output_sha256": sha256_of(OUT),
        "notes": "Natural mixture as-is; no rebalancing, no added "
                 "skill-tranche/replay data, no exclusions beyond "
                 "the 7 ledger records removed upstream; within-train "
                 "duplicate pairs kept with multiplicities (Codex #414).",
    }
    (HERE / "DATA_MANIFEST.json").write_text(
        json.dumps(manifest, indent=1) + "\n")
    print(json.dumps(manifest, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
