#!/usr/bin/env python3
"""Independent verifier for the v320 RS part (rs_200g.jsonl,
profiles P1300-P1304): zero prompt overlap vs every prior file and
holdout-v320, and every verdict re-evaluated from prompt text by
verify_v320_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v320_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v320" / "rs_200g.jsonl")
    others = other_prompts(
        exclude_names={"train_v320_additions.jsonl",
                       "dev_v320_additions.jsonl"},
        exclude_part_dirs={"parts_v320"})
    return check_rs_records(records, "rs_v320", others,
                            {"P1300", "P1301", "P1302", "P1303", "P1304"})


if __name__ == "__main__":
    raise SystemExit(main())
