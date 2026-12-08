#!/usr/bin/env python3
"""Independent verifier for the v155 RS part (rs_fe.jsonl,
profiles P535-P540): zero prompt overlap vs every prior file and
holdout-v155, and every verdict re-evaluated from prompt text by
verify_v155_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v155_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v155" / "rs_fe.jsonl")
    others = other_prompts(
        exclude_names={"train_v155_additions.jsonl",
                       "dev_v155_additions.jsonl"},
        exclude_part_dirs={"parts_v155"})
    return check_rs_records(records, "rs_v155", others,
                            {"P535", "P536", "P537", "P538", "P539",
                             "P540"})


if __name__ == "__main__":
    raise SystemExit(main())
