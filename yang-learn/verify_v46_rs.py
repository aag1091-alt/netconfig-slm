#!/usr/bin/env python3
"""Independent verifier for the v46 RS part (rs_lisp_rest.jsonl,
profiles P119-P124): zero prompt overlap vs every prior file and
holdout-v46, and every verdict re-evaluated from prompt text by
verify_v46_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v46_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v46" / "rs_lisp_rest.jsonl")
    others = other_prompts(
        exclude_names={"train_v46_additions.jsonl",
                       "dev_v46_additions.jsonl"},
        exclude_part_dirs={"parts_v46"})
    return check_rs_records(records, "rs_v46", others,
                            {"P119", "P120", "P121", "P122", "P123",
                             "P124"})


if __name__ == "__main__":
    raise SystemExit(main())
