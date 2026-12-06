#!/usr/bin/env python3
"""Independent verifier for the v111 RS part (rs_tip.jsonl,
profiles P359-P364): zero prompt overlap vs every prior file and
holdout-v111, and every verdict re-evaluated from prompt text by
verify_v111_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v111_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v111" / "rs_tip.jsonl")
    others = other_prompts(
        exclude_names={"train_v111_additions.jsonl",
                       "dev_v111_additions.jsonl"},
        exclude_part_dirs={"parts_v111"})
    return check_rs_records(records, "rs_v111", others,
                            {"P359", "P360", "P361", "P362", "P363",
                             "P364"})


if __name__ == "__main__":
    raise SystemExit(main())
