#!/usr/bin/env python3
"""Independent verifier for the v64 RS part (rs_l2vpn.jsonl,
profiles P183-P188): zero prompt overlap vs every prior file and
holdout-v64, and every verdict re-evaluated from prompt text by
verify_v64_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v64_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v64" / "rs_l2vpn.jsonl")
    others = other_prompts(
        exclude_names={"train_v64_additions.jsonl",
                       "dev_v64_additions.jsonl"},
        exclude_part_dirs={"parts_v64"})
    return check_rs_records(records, "rs_v64", others,
                            {"P183", "P184", "P185", "P186", "P187",
                             "P188"})


if __name__ == "__main__":
    raise SystemExit(main())
