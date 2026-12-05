#!/usr/bin/env python3
"""Independent verifier for the v87 RS part (rs_sys.jsonl,
profiles P271-P276): zero prompt overlap vs every prior file and
holdout-v87, and every verdict re-evaluated from prompt text by
verify_v87_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v87_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v87" / "rs_sys.jsonl")
    others = other_prompts(
        exclude_names={"train_v87_additions.jsonl",
                       "dev_v87_additions.jsonl"},
        exclude_part_dirs={"parts_v87"})
    return check_rs_records(records, "rs_v87", others,
                            {"P271", "P272", "P273", "P274", "P275",
                             "P276"})


if __name__ == "__main__":
    raise SystemExit(main())
