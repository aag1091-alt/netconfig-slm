#!/usr/bin/env python3
"""Independent verifier for the v141 RS part (rs_200ip.jsonl,
profiles P479-P484): zero prompt overlap vs every prior file and
holdout-v141, and every verdict re-evaluated from prompt text by
verify_v141_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v141_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v141" / "rs_200ip.jsonl")
    others = other_prompts(
        exclude_names={"train_v141_additions.jsonl",
                       "dev_v141_additions.jsonl"},
        exclude_part_dirs={"parts_v141"})
    return check_rs_records(records, "rs_v141", others,
                            {"P479", "P480", "P481", "P482", "P483",
                             "P484"})


if __name__ == "__main__":
    raise SystemExit(main())
