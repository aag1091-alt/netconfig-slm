#!/usr/bin/env python3
"""Independent verifier for the v36 RS part (parts_v36/rs_aaa2.jsonl,
profiles P79-P84): zero prompt overlap vs every prior file and
holdout-v36, and every verdict re-evaluated from prompt text by
verify_v36_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v36_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v36" / "rs_aaa2.jsonl")
    others = other_prompts(
        exclude_names={"train_v36_additions.jsonl",
                       "dev_v36_additions.jsonl"},
        exclude_part_dirs={"parts_v36"})
    return check_rs_records(records, "rs_v36", others,
                            {"P79", "P80", "P81", "P82", "P83",
                             "P84"})


if __name__ == "__main__":
    raise SystemExit(main())
