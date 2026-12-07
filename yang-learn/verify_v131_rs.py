#!/usr/bin/env python3
"""Independent verifier for the v131 RS part (rs_50ip.jsonl,
profiles P439-P444): zero prompt overlap vs every prior file and
holdout-v131, and every verdict re-evaluated from prompt text by
verify_v131_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v131_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v131" / "rs_50ip.jsonl")
    others = other_prompts(
        exclude_names={"train_v131_additions.jsonl",
                       "dev_v131_additions.jsonl"},
        exclude_part_dirs={"parts_v131"})
    return check_rs_records(records, "rs_v131", others,
                            {"P439", "P440", "P441", "P442", "P443",
                             "P444"})


if __name__ == "__main__":
    raise SystemExit(main())
