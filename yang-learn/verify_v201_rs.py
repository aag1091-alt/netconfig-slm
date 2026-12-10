#!/usr/bin/env python3
"""Independent verifier for the v201 RS part (rs_tunnelisis.jsonl,
profiles P719-P724): zero prompt overlap vs every prior file and
holdout-v201, and every verdict re-evaluated from prompt text by
verify_v201_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v201_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v201" / "rs_tunnelisis.jsonl")
    others = other_prompts(
        exclude_names={"train_v201_additions.jsonl",
                       "dev_v201_additions.jsonl"},
        exclude_part_dirs={"parts_v201"})
    return check_rs_records(records, "rs_v201", others,
                            {"P719", "P720", "P721", "P722", "P723",
                             "P724"})


if __name__ == "__main__":
    raise SystemExit(main())
