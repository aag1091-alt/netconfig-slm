#!/usr/bin/env python3
"""Independent verifier for the v321 RS part (rs_200ospf.jsonl,
profiles P1307-P1312): zero prompt overlap vs every prior file and
holdout-v321, and every verdict re-evaluated from prompt text by
verify_v321_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v321_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v321" / "rs_200ospf.jsonl")
    others = other_prompts(
        exclude_names={"train_v321_additions.jsonl",
                       "dev_v321_additions.jsonl"},
        exclude_part_dirs={"parts_v321"})
    return check_rs_records(records, "rs_v321", others,
                            {"P1307", "P1308", "P1309", "P1310", "P1311",
                             "P1312"})


if __name__ == "__main__":
    raise SystemExit(main())
