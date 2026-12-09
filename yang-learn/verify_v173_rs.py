#!/usr/bin/env python3
"""Independent verifier for the v173 RS part (rs_ageipv6.jsonl,
profiles P607-P612): zero prompt overlap vs every prior file and
holdout-v173, and every verdict re-evaluated from prompt text by
verify_v173_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v173_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v173" / "rs_ageipv6.jsonl")
    others = other_prompts(
        exclude_names={"train_v173_additions.jsonl",
                       "dev_v173_additions.jsonl"},
        exclude_part_dirs={"parts_v173"})
    return check_rs_records(records, "rs_v173", others,
                            {"P607", "P608", "P609", "P610", "P611",
                             "P612"})


if __name__ == "__main__":
    raise SystemExit(main())
