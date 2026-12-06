#!/usr/bin/env python3
"""Independent verifier for the v109 RS part (rs_tisis.jsonl,
profiles P351-P356): zero prompt overlap vs every prior file and
holdout-v109, and every verdict re-evaluated from prompt text by
verify_v109_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v109_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v109" / "rs_tisis.jsonl")
    others = other_prompts(
        exclude_names={"train_v109_additions.jsonl",
                       "dev_v109_additions.jsonl"},
        exclude_part_dirs={"parts_v109"})
    return check_rs_records(records, "rs_v109", others,
                            {"P351", "P352", "P353", "P354", "P355",
                             "P356"})


if __name__ == "__main__":
    raise SystemExit(main())
