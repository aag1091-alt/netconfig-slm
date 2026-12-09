#!/usr/bin/env python3
"""Independent verifier for the v183 RS part (rs_dialerip.jsonl,
profiles P647-P652): zero prompt overlap vs every prior file and
holdout-v183, and every verdict re-evaluated from prompt text by
verify_v183_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v183_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v183" / "rs_dialerip.jsonl")
    others = other_prompts(
        exclude_names={"train_v183_additions.jsonl",
                       "dev_v183_additions.jsonl"},
        exclude_part_dirs={"parts_v183"})
    return check_rs_records(records, "rs_v183", others,
                            {"P647", "P648", "P649", "P650", "P651",
                             "P652"})


if __name__ == "__main__":
    raise SystemExit(main())
