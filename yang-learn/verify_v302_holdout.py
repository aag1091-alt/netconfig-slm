#!/usr/bin/env python3
"""Independent verifier for holdout-v302 (corpus/holdout_v302.jsonl,
RS profiles P1190/P1191 only): split field, reservation (no other
profile ids), zero prompt overlap vs every other corpus file
(including the v302 train/dev part), and every verdict
re-evaluated from prompt text by
verify_v302_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v302_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "holdout_v302.jsonl")
    bad_split = [r["id"] for r in records
                 if r.get("split") != "held_out_v302"]
    if bad_split:
        print(f"holdout_v302: {len(bad_split)} records with wrong "
              f"split field: {bad_split[:5]}")
        return 1
    others = other_prompts(exclude_names={"holdout_v302.jsonl"},
                           exclude_part_dirs=set())
    return check_rs_records(records, "holdout_v302", others,
                            {"P1190", "P1191"})


if __name__ == "__main__":
    raise SystemExit(main())
