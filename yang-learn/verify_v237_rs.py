#!/usr/bin/env python3
"""Independent verifier for the v237 RS part (rs_vpg.jsonl,
profiles P855-P860): zero prompt overlap vs every prior file and
holdout-v237, and every verdict re-evaluated from prompt text by
verify_v237_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v237_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v237" / "rs_vpg.jsonl")
    others = other_prompts(
        exclude_names={"train_v237_additions.jsonl",
                       "dev_v237_additions.jsonl"},
        exclude_part_dirs={"parts_v237"})
    return check_rs_records(records, "rs_v237", others,
                            {"P855", "P856", "P857", "P858", "P859",
                             "P860"})


if __name__ == "__main__":
    raise SystemExit(main())
