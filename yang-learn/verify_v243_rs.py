#!/usr/bin/env python3
"""Independent verifier for the v243 RS part (rs_ucse.jsonl,
profiles P879-P884): zero prompt overlap vs every prior file and
holdout-v243, and every verdict re-evaluated from prompt text by
verify_v243_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v243_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v243" / "rs_ucse.jsonl")
    others = other_prompts(
        exclude_names={"train_v243_additions.jsonl",
                       "dev_v243_additions.jsonl"},
        exclude_part_dirs={"parts_v243"})
    return check_rs_records(records, "rs_v243", others,
                            {"P879", "P880", "P881", "P882", "P883",
                             "P884"})


if __name__ == "__main__":
    raise SystemExit(main())
