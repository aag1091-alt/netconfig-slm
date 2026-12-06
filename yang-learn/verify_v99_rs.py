#!/usr/bin/env python3
"""Independent verifier for the v99 RS part (rs_gi.jsonl,
profiles P311-P316): zero prompt overlap vs every prior file and
holdout-v99, and every verdict re-evaluated from prompt text by
verify_v99_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v99_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v99" / "rs_gi.jsonl")
    others = other_prompts(
        exclude_names={"train_v99_additions.jsonl",
                       "dev_v99_additions.jsonl"},
        exclude_part_dirs={"parts_v99"})
    return check_rs_records(records, "rs_v99", others,
                            {"P311", "P312", "P313", "P314", "P315",
                             "P316"})


if __name__ == "__main__":
    raise SystemExit(main())
