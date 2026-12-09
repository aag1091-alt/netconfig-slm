#!/usr/bin/env python3
"""Independent verifier for the v175 RS part (rs_cell.jsonl,
profiles P615-P620): zero prompt overlap vs every prior file and
holdout-v175, and every verdict re-evaluated from prompt text by
verify_v175_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v175_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v175" / "rs_cell.jsonl")
    others = other_prompts(
        exclude_names={"train_v175_additions.jsonl",
                       "dev_v175_additions.jsonl"},
        exclude_part_dirs={"parts_v175"})
    return check_rs_records(records, "rs_v175", others,
                            {"P615", "P616", "P617", "P618", "P619",
                             "P620"})


if __name__ == "__main__":
    raise SystemExit(main())
