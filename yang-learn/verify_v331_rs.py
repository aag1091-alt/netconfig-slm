#!/usr/bin/env python3
"""Independent verifier for the v331 RS part (rs_400ospf.jsonl,
profiles P1377): zero prompt overlap vs every prior file and
holdout-v331, and every verdict re-evaluated from prompt text by
verify_v331_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v331_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v331" / "rs_400ospf.jsonl")
    others = other_prompts(
        exclude_names={"train_v331_additions.jsonl",
                       "dev_v331_additions.jsonl"},
        exclude_part_dirs={"parts_v331"})
    return check_rs_records(records, "rs_v331", others,
                            {"P1377"})


if __name__ == "__main__":
    raise SystemExit(main())
