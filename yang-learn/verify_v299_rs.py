#!/usr/bin/env python3
"""Independent verifier for the v299 RS part (rs_tengig.jsonl,
profiles P1160-P1165): zero prompt overlap vs every prior file and
holdout-v299, and every verdict re-evaluated from prompt text by
verify_v299_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v299_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v299" / "rs_tengig.jsonl")
    others = other_prompts(
        exclude_names={"train_v299_additions.jsonl",
                       "dev_v299_additions.jsonl"},
        exclude_part_dirs={"parts_v299"})
    return check_rs_records(records, "rs_v299", others,
                            {"P1160", "P1161", "P1162", "P1163", "P1164", "P1165"})


if __name__ == "__main__":
    raise SystemExit(main())
