#!/usr/bin/env python3
"""Independent verifier for the v85 RS part (rs_sliu.jsonl,
profiles P263-P268): zero prompt overlap vs every prior file and
holdout-v85, and every verdict re-evaluated from prompt text by
verify_v85_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v85_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v85" / "rs_sliu.jsonl")
    others = other_prompts(
        exclude_names={"train_v85_additions.jsonl",
                       "dev_v85_additions.jsonl"},
        exclude_part_dirs={"parts_v85"})
    return check_rs_records(records, "rs_v85", others,
                            {"P263", "P264", "P265", "P266", "P267",
                             "P268"})


if __name__ == "__main__":
    raise SystemExit(main())
