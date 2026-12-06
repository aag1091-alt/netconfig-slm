#!/usr/bin/env python3
"""Independent verifier for the v103 RS part (rs_gi.jsonl,
profiles P327-P332): zero prompt overlap vs every prior file and
holdout-v103, and every verdict re-evaluated from prompt text by
verify_v103_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v103_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v103" / "rs_gi.jsonl")
    others = other_prompts(
        exclude_names={"train_v103_additions.jsonl",
                       "dev_v103_additions.jsonl"},
        exclude_part_dirs={"parts_v103"})
    return check_rs_records(records, "rs_v103", others,
                            {"P327", "P328", "P329", "P330", "P331",
                             "P332"})


if __name__ == "__main__":
    raise SystemExit(main())
