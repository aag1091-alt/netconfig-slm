#!/usr/bin/env python3
"""Independent verifier for the v334 RS part (rs_fe.jsonl,
profiles P1392-P1397): zero prompt overlap vs every prior file and
holdout-v334, and every verdict re-evaluated from prompt text by
verify_v334_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v334_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v334" / "rs_fe.jsonl")
    others = other_prompts(
        exclude_names={"train_v334_additions.jsonl",
                       "dev_v334_additions.jsonl"},
        exclude_part_dirs={"parts_v334"})
    return check_rs_records(records, "rs_v334", others,
                            {"P1392", "P1393", "P1394", "P1395", "P1396", "P1397"})


if __name__ == "__main__":
    raise SystemExit(main())
