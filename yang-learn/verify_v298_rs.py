#!/usr/bin/env python3
"""Independent verifier for the v298 RS part (rs_tengig.jsonl,
profiles P1152-P1157): zero prompt overlap vs every prior file and
holdout-v298, and every verdict re-evaluated from prompt text by
verify_v298_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v298_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v298" / "rs_tengig.jsonl")
    others = other_prompts(
        exclude_names={"train_v298_additions.jsonl",
                       "dev_v298_additions.jsonl"},
        exclude_part_dirs={"parts_v298"})
    return check_rs_records(records, "rs_v298", others,
                            {"P1152", "P1153", "P1154", "P1155", "P1156", "P1157"})


if __name__ == "__main__":
    raise SystemExit(main())
