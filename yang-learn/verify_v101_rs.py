#!/usr/bin/env python3
"""Independent verifier for the v101 RS part (rs_gi.jsonl,
profiles P319-P324): zero prompt overlap vs every prior file and
holdout-v101, and every verdict re-evaluated from prompt text by
verify_v101_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v101_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v101" / "rs_gi.jsonl")
    others = other_prompts(
        exclude_names={"train_v101_additions.jsonl",
                       "dev_v101_additions.jsonl"},
        exclude_part_dirs={"parts_v101"})
    return check_rs_records(records, "rs_v101", others,
                            {"P319", "P320", "P321", "P322", "P323",
                             "P324"})


if __name__ == "__main__":
    raise SystemExit(main())
