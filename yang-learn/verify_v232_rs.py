#!/usr/bin/env python3
"""Independent verifier for the v232 RS part (rs_loopbackip.jsonl,
profiles P839-P844): zero prompt overlap vs every prior file and
holdout-v232, and every verdict re-evaluated from prompt text by
verify_v232_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v232_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v232" / "rs_loopbackip.jsonl")
    others = other_prompts(
        exclude_names={"train_v232_additions.jsonl",
                       "dev_v232_additions.jsonl"},
        exclude_part_dirs={"parts_v232"})
    return check_rs_records(records, "rs_v232", others,
                            {"P839", "P840", "P841", "P842", "P843",
                             "P844"})


if __name__ == "__main__":
    raise SystemExit(main())
