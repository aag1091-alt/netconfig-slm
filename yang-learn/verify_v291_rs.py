#!/usr/bin/env python3
"""Independent verifier for the v291 RS part (rs_gi.jsonl,
profiles P1105-P1110): zero prompt overlap vs every prior file and
holdout-v291, and every verdict re-evaluated from prompt text by
verify_v291_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v291_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v291" / "rs_gi.jsonl")
    others = other_prompts(
        exclude_names={"train_v291_additions.jsonl",
                       "dev_v291_additions.jsonl"},
        exclude_part_dirs={"parts_v291"})
    return check_rs_records(records, "rs_v291", others,
                            {"P1105", "P1106", "P1107", "P1108", "P1109",
                             "P1110"})


if __name__ == "__main__":
    raise SystemExit(main())
