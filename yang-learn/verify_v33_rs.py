#!/usr/bin/env python3
"""Independent verifier for the v33 RS part (parts_v33/rs_aaa.jsonl,
profiles P71-P76): zero prompt overlap vs every prior file and
holdout-v33, and every verdict re-evaluated from prompt text by
verify_v33_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v33_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v33" / "rs_aaa.jsonl")
    others = other_prompts(
        exclude_names={"train_v33_additions.jsonl",
                       "dev_v33_additions.jsonl"},
        exclude_part_dirs={"parts_v33"})
    return check_rs_records(records, "rs_v33", others,
                            {"P71", "P72", "P73", "P74", "P75",
                             "P76"})


if __name__ == "__main__":
    raise SystemExit(main())
