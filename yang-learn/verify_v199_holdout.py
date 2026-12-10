#!/usr/bin/env python3
"""Independent verifier for holdout-v199 (corpus/holdout_v199.jsonl,
RS profiles P717/P718 only): split field, reservation (no other
profile ids), zero prompt overlap vs every other corpus file
(including the v199 train/dev part), and every verdict
re-evaluated from prompt text by
verify_v199_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v199_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "holdout_v199.jsonl")
    bad_split = [r["id"] for r in records
                 if r.get("split") != "held_out_v199"]
    if bad_split:
        print(f"holdout_v199: {len(bad_split)} records with wrong "
              f"split field: {bad_split[:5]}")
        return 1
    others = other_prompts(exclude_names={"holdout_v199.jsonl"},
                           exclude_part_dirs=set())
    return check_rs_records(records, "holdout_v199", others,
                            {"P717", "P718"})


if __name__ == "__main__":
    raise SystemExit(main())
