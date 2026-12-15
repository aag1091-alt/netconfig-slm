#!/usr/bin/env python3
"""Independent verifier for the v304 RS part (rs_tip.jsonl,
profiles P1194-P1196): zero prompt overlap vs every prior file and
holdout-v304, and every verdict re-evaluated from prompt text by
verify_v304_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v304_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v304" / "rs_tip.jsonl")
    others = other_prompts(
        exclude_names={"train_v304_additions.jsonl",
                       "dev_v304_additions.jsonl"},
        exclude_part_dirs={"parts_v304"})
    return check_rs_records(records, "rs_v304", others,
                            {"P1194", "P1195", "P1196"})


if __name__ == "__main__":
    raise SystemExit(main())
