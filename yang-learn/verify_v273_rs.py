#!/usr/bin/env python3
"""Independent verifier for the v273 RS part (rs_atmsub.jsonl,
profiles P999-P1004): zero prompt overlap vs every prior file and
holdout-v273, and every verdict re-evaluated from prompt text by
verify_v273_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v273_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v273" / "rs_atmsub.jsonl")
    others = other_prompts(
        exclude_names={"train_v273_additions.jsonl",
                       "dev_v273_additions.jsonl"},
        exclude_part_dirs={"parts_v273"})
    return check_rs_records(records, "rs_v273", others,
                            {"P999", "P1000", "P1001", "P1002", "P1003",
                             "P1004"})


if __name__ == "__main__":
    raise SystemExit(main())
