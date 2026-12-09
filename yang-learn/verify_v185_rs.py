#!/usr/bin/env python3
"""Independent verifier for the v185 RS part (rs_dialeripv6.jsonl,
profiles P655-P660): zero prompt overlap vs every prior file and
holdout-v185, and every verdict re-evaluated from prompt text by
verify_v185_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v185_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v185" / "rs_dialeripv6.jsonl")
    others = other_prompts(
        exclude_names={"train_v185_additions.jsonl",
                       "dev_v185_additions.jsonl"},
        exclude_part_dirs={"parts_v185"})
    return check_rs_records(records, "rs_v185", others,
                            {"P655", "P656", "P657", "P658", "P659",
                             "P660"})


if __name__ == "__main__":
    raise SystemExit(main())
