#!/usr/bin/env python3
"""Independent verifier for the v287 RS part (rs_pcsub.jsonl,
profiles P1079-P1084): zero prompt overlap vs every prior file and
holdout-v287, and every verdict re-evaluated from prompt text by
verify_v287_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v287_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v287" / "rs_pcsub.jsonl")
    others = other_prompts(
        exclude_names={"train_v287_additions.jsonl",
                       "dev_v287_additions.jsonl"},
        exclude_part_dirs={"parts_v287"})
    return check_rs_records(records, "rs_v287", others,
                            {"P1079", "P1080", "P1081", "P1082", "P1083",
                             "P1084"})


if __name__ == "__main__":
    raise SystemExit(main())
