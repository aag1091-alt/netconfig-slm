#!/usr/bin/env python3
"""Independent verifier for the v147 RS part (rs_400ospf.jsonl,
profiles P503-P508): zero prompt overlap vs every prior file and
holdout-v147, and every verdict re-evaluated from prompt text by
verify_v147_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v147_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v147" / "rs_400ospf.jsonl")
    others = other_prompts(
        exclude_names={"train_v147_additions.jsonl",
                       "dev_v147_additions.jsonl"},
        exclude_part_dirs={"parts_v147"})
    return check_rs_records(records, "rs_v147", others,
                            {"P503", "P504", "P505", "P506", "P507",
                             "P508"})


if __name__ == "__main__":
    raise SystemExit(main())
