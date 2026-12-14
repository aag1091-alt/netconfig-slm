#!/usr/bin/env python3
"""Independent verifier for the v282 RS part (rs_pcsub.jsonl,
profiles P1039-P1044): zero prompt overlap vs every prior file and
holdout-v282, and every verdict re-evaluated from prompt text by
verify_v282_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v282_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v282" / "rs_pcsub.jsonl")
    others = other_prompts(
        exclude_names={"train_v282_additions.jsonl",
                       "dev_v282_additions.jsonl"},
        exclude_part_dirs={"parts_v282"})
    return check_rs_records(records, "rs_v282", others,
                            {"P1039", "P1040", "P1041", "P1042", "P1043",
                             "P1044"})


if __name__ == "__main__":
    raise SystemExit(main())
