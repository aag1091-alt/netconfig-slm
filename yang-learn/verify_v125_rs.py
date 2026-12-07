#!/usr/bin/env python3
"""Independent verifier for the v125 RS part (rs_50gi.jsonl,
profiles P415-P420): zero prompt overlap vs every prior file and
holdout-v125, and every verdict re-evaluated from prompt text by
verify_v125_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v125_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v125" / "rs_50gi.jsonl")
    others = other_prompts(
        exclude_names={"train_v125_additions.jsonl",
                       "dev_v125_additions.jsonl"},
        exclude_part_dirs={"parts_v125"})
    return check_rs_records(records, "rs_v125", others,
                            {"P415", "P416", "P417", "P418", "P419",
                             "P420"})


if __name__ == "__main__":
    raise SystemExit(main())
