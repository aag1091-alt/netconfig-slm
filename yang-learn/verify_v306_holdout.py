#!/usr/bin/env python3
"""Independent verifier for holdout-v306 (corpus/holdout_v306.jsonl,
RS profiles P1212/P1213 only): split field, reservation (no other
profile ids), zero prompt overlap vs every other corpus file
(including the v306 train/dev part), and every verdict
re-evaluated from prompt text by
verify_v306_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v306_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "holdout_v306.jsonl")
    bad_split = [r["id"] for r in records
                 if r.get("split") != "held_out_v306"]
    if bad_split:
        print(f"holdout_v306: {len(bad_split)} records with wrong "
              f"split field: {bad_split[:5]}")
        return 1
    others = other_prompts(exclude_names={"holdout_v306.jsonl"},
                           exclude_part_dirs=set())
    return check_rs_records(records, "holdout_v306", others,
                            {"P1212", "P1213"})


if __name__ == "__main__":
    raise SystemExit(main())
