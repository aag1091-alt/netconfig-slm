#!/usr/bin/env python3
"""Independent verifier for the v115 RS part (rs_fgi.jsonl,
profiles P375-P380): zero prompt overlap vs every prior file and
holdout-v115, and every verdict re-evaluated from prompt text by
verify_v115_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v115_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v115" / "rs_fgi.jsonl")
    others = other_prompts(
        exclude_names={"train_v115_additions.jsonl",
                       "dev_v115_additions.jsonl"},
        exclude_part_dirs={"parts_v115"})
    return check_rs_records(records, "rs_v115", others,
                            {"P375", "P376", "P377", "P378", "P379",
                             "P380"})


if __name__ == "__main__":
    raise SystemExit(main())
