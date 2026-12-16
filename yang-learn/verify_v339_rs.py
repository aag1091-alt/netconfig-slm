#!/usr/bin/env python3
"""Independent verifier for the v339 RS part (rs_app.jsonl,
profiles P1430-P1441): zero prompt overlap vs every prior file and
holdout-v339, and every verdict re-evaluated from prompt text by
verify_v339_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v339_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v339" / "rs_app.jsonl")
    others = other_prompts(
        exclude_names={"train_v339_additions.jsonl",
                       "dev_v339_additions.jsonl"},
        exclude_part_dirs={"parts_v339"})
    return check_rs_records(records, "rs_v339", others,
                            {"P1430", "P1431", "P1432", "P1433", "P1434", "P1435", "P1436", "P1437", "P1438", "P1439", "P1440", "P1441"})


if __name__ == "__main__":
    raise SystemExit(main())
