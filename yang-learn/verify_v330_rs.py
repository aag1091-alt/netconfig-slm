#!/usr/bin/env python3
"""Independent verifier for the v330 RS part (rs_400ospf.jsonl,
profiles P1369-P1374): zero prompt overlap vs every prior file and
holdout-v330, and every verdict re-evaluated from prompt text by
verify_v330_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v330_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v330" / "rs_400ospf.jsonl")
    others = other_prompts(
        exclude_names={"train_v330_additions.jsonl",
                       "dev_v330_additions.jsonl"},
        exclude_part_dirs={"parts_v330"})
    return check_rs_records(records, "rs_v330", others,
                            {"P1369", "P1370", "P1371", "P1372", "P1373",
                             "P1374"})


if __name__ == "__main__":
    raise SystemExit(main())
