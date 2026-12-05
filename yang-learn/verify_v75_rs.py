#!/usr/bin/env python3
"""Independent verifier for the v75 RS part (rs_radtac.jsonl,
profiles P223-P228): zero prompt overlap vs every prior file and
holdout-v75, and every verdict re-evaluated from prompt text by
verify_v75_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v75_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v75" / "rs_radtac.jsonl")
    others = other_prompts(
        exclude_names={"train_v75_additions.jsonl",
                       "dev_v75_additions.jsonl"},
        exclude_part_dirs={"parts_v75"})
    return check_rs_records(records, "rs_v75", others,
                            {"P223", "P224", "P225", "P226", "P227",
                             "P228"})


if __name__ == "__main__":
    raise SystemExit(main())
