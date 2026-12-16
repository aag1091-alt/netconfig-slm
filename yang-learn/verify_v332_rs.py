#!/usr/bin/env python3
"""Independent verifier for the v332 RS part (rs_400ip.jsonl,
profiles P1379-P1381): zero prompt overlap vs every prior file and
holdout-v332, and every verdict re-evaluated from prompt text by
verify_v332_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v332_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v332" / "rs_400ip.jsonl")
    others = other_prompts(
        exclude_names={"train_v332_additions.jsonl",
                       "dev_v332_additions.jsonl"},
        exclude_part_dirs={"parts_v332"})
    return check_rs_records(records, "rs_v332", others,
                            {"P1379", "P1380", "P1381"})


if __name__ == "__main__":
    raise SystemExit(main())
