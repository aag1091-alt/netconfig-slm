#!/usr/bin/env python3
"""Independent verifier for the v263 RS part (rs_multilinkipv6.jsonl,
profiles P959-P964): zero prompt overlap vs every prior file and
holdout-v263, and every verdict re-evaluated from prompt text by
verify_v263_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v263_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v263" / "rs_multilinkipv6.jsonl")
    others = other_prompts(
        exclude_names={"train_v263_additions.jsonl",
                       "dev_v263_additions.jsonl"},
        exclude_part_dirs={"parts_v263"})
    return check_rs_records(records, "rs_v263", others,
                            {"P959", "P960", "P961", "P962", "P963",
                             "P964"})


if __name__ == "__main__":
    raise SystemExit(main())
