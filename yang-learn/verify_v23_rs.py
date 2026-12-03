#!/usr/bin/env python3
"""Independent verifier for the v23 RS part (parts_v23/rs_isis.jsonl,
profiles P31-P36): zero prompt overlap vs every prior file and
holdout-v23, and every verdict re-evaluated from prompt text by
verify_v23_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v23_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v23" / "rs_isis.jsonl")
    others = other_prompts(
        exclude_names={"train_v23_additions.jsonl",
                       "dev_v23_additions.jsonl"},
        exclude_part_dirs={"parts_v23"})
    return check_rs_records(records, "rs_v23", others,
                            {"P31", "P32", "P33", "P34", "P35",
                             "P36"})


if __name__ == "__main__":
    raise SystemExit(main())
