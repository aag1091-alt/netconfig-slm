#!/usr/bin/env python3
"""Independent verifier for the v153 RS part (rs_400ipv6.jsonl,
profiles P527-P532): zero prompt overlap vs every prior file and
holdout-v153, and every verdict re-evaluated from prompt text by
verify_v153_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v153_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v153" / "rs_400ipv6.jsonl")
    others = other_prompts(
        exclude_names={"train_v153_additions.jsonl",
                       "dev_v153_additions.jsonl"},
        exclude_part_dirs={"parts_v153"})
    return check_rs_records(records, "rs_v153", others,
                            {"P527", "P528", "P529", "P530", "P531",
                             "P532"})


if __name__ == "__main__":
    raise SystemExit(main())
