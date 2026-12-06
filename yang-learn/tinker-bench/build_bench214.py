#!/usr/bin/env python3
"""Build the bench214 subset: bench v1 minus the 3 items whose
prompts appeared in the v71 (published) run's training data —
B-IV-043, B-IV-044, B-IV-046 (Codex board #216 protocol, after the
disclosure in board #215 and the EXCLUSION_LEDGER in
tinker-candidate-v98/).

Bench v1 = corpus/benchmark.jsonl (209) + held_out.jsonl (8) = 217.
All 3 excluded items are in benchmark.jsonl, so bench214 =
benchmark-minus-3 (206) + held_out (8) = 214 items.

Outputs (in tinker-bench/bench214/):
  benchmark.jsonl  — 206 items, same records, same order
  held_out.jsonl   — the 8 held-out items, unchanged
  ITEMS.txt        — the 214 ids, one per line, plus the header
                     recording the 3 exclusions

The stems are preserved (benchmark / held_out) so sample_bench.py
tags the generations' "set" field exactly as the original bench v1
run did.
"""
from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
YL = HERE.parent
EXCLUDE = ("B-IV-043", "B-IV-044", "B-IV-046")
OUT = HERE / "bench214"


def load(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text().splitlines()
            if line.strip()]


def main() -> int:
    bench = load(YL / "corpus" / "benchmark.jsonl")
    held = load(YL / "held_out.jsonl")
    kept = [r for r in bench if r["id"] not in EXCLUDE]
    dropped = [r["id"] for r in bench if r["id"] in EXCLUDE]
    assert sorted(dropped) == sorted(EXCLUDE), dropped
    assert len(bench) == 209 and len(held) == 8, (len(bench), len(held))
    assert len(kept) == 206, len(kept)
    ids = [r["id"] for r in kept] + [r["id"] for r in held]
    assert len(ids) == 214 and len(set(ids)) == 214

    OUT.mkdir(exist_ok=True)
    with (OUT / "benchmark.jsonl").open("w") as fh:
        for r in kept:
            fh.write(json.dumps(r) + "\n")
    with (OUT / "held_out.jsonl").open("w") as fh:
        for r in held:
            fh.write(json.dumps(r) + "\n")
    with (OUT / "ITEMS.txt").open("w") as fh:
        fh.write("# bench214: bench v1 (217) minus B-IV-043, B-IV-044, "
                 "B-IV-046\n")
        fh.write("# (prompts seen in v71 training data; board #216 "
                 "protocol)\n")
        for i in ids:
            fh.write(i + "\n")
    print(f"bench214 built: {len(kept)} benchmark + {len(held)} "
          f"held_out = {len(ids)} items; excluded {dropped}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
