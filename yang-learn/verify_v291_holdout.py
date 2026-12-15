#!/usr/bin/env python3
"""Independent verifier for holdout-v291 (corpus/holdout_v291.jsonl,
RS profiles P1111/P1112 only): split field, reservation (no other
profile ids), zero prompt overlap vs every other corpus file
(including the v291 train/dev part), and every verdict
re-evaluated from prompt text by
verify_v291_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v291_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "holdout_v291.jsonl")
    bad_split = [r["id"] for r in records
                 if r.get("split") != "held_out_v291"]
    if bad_split:
        print(f"holdout_v291: {len(bad_split)} records with wrong "
              f"split field: {bad_split[:5]}")
        return 1
    others = other_prompts(exclude_names={"holdout_v291.jsonl"},
                           exclude_part_dirs=set())
    return check_rs_records(records, "holdout_v291", others,
                            {"P1111", "P1112"})


if __name__ == "__main__":
    raise SystemExit(main())
