#!/usr/bin/env python3
"""Independent verifier for the v247 RS part (rs_serial.jsonl,
profiles P895-P900): zero prompt overlap vs every prior file and
holdout-v247, and every verdict re-evaluated from prompt text by
verify_v247_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v247_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v247" / "rs_serial.jsonl")
    others = other_prompts(
        exclude_names={"train_v247_additions.jsonl",
                       "dev_v247_additions.jsonl"},
        exclude_part_dirs={"parts_v247"})
    return check_rs_records(records, "rs_v247", others,
                            {"P895", "P896", "P897", "P898", "P899",
                             "P900"})


if __name__ == "__main__":
    raise SystemExit(main())
