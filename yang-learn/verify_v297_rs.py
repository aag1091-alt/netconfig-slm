#!/usr/bin/env python3
"""Independent verifier for the v297 RS part (rs_ip.jsonl,
profiles P1147-P1149): zero prompt overlap vs every prior file and
holdout-v297, and every verdict re-evaluated from prompt text by
verify_v297_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v297_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v297" / "rs_ip.jsonl")
    others = other_prompts(
        exclude_names={"train_v297_additions.jsonl",
                       "dev_v297_additions.jsonl"},
        exclude_part_dirs={"parts_v297"})
    return check_rs_records(records, "rs_v297", others,
                            {"P1147", "P1148", "P1149"})


if __name__ == "__main__":
    raise SystemExit(main())
