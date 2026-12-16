#!/usr/bin/env python3
"""Independent verifier for the v316 RS part (rs_50ospf.jsonl,
profiles P1277-P1282): zero prompt overlap vs every prior file and
holdout-v316, and every verdict re-evaluated from prompt text by
verify_v316_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v316_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v316" / "rs_50ospf.jsonl")
    others = other_prompts(
        exclude_names={"train_v316_additions.jsonl",
                       "dev_v316_additions.jsonl"},
        exclude_part_dirs={"parts_v316"})
    return check_rs_records(records, "rs_v316", others,
                            {"P1277", "P1278", "P1279", "P1280", "P1281",
                             "P1282"})


if __name__ == "__main__":
    raise SystemExit(main())
