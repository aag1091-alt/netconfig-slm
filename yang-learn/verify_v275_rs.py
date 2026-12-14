#!/usr/bin/env python3
"""Independent verifier for the v275 RS part (rs_serialsub.jsonl,
profiles P1007-P1012): zero prompt overlap vs every prior file and
holdout-v275, and every verdict re-evaluated from prompt text by
verify_v275_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v275_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v275" / "rs_serialsub.jsonl")
    others = other_prompts(
        exclude_names={"train_v275_additions.jsonl",
                       "dev_v275_additions.jsonl"},
        exclude_part_dirs={"parts_v275"})
    return check_rs_records(records, "rs_v275", others,
                            {"P1007", "P1008", "P1009", "P1010", "P1011",
                             "P1012"})


if __name__ == "__main__":
    raise SystemExit(main())
