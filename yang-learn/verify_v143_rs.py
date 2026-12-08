#!/usr/bin/env python3
"""Independent verifier for the v143 RS part (rs_200ipv6.jsonl,
profiles P487-P492): zero prompt overlap vs every prior file and
holdout-v143, and every verdict re-evaluated from prompt text by
verify_v143_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v143_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v143" / "rs_200ipv6.jsonl")
    others = other_prompts(
        exclude_names={"train_v143_additions.jsonl",
                       "dev_v143_additions.jsonl"},
        exclude_part_dirs={"parts_v143"})
    return check_rs_records(records, "rs_v143", others,
                            {"P487", "P488", "P489", "P490", "P491",
                             "P492"})


if __name__ == "__main__":
    raise SystemExit(main())
