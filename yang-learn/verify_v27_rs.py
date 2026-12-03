#!/usr/bin/env python3
"""Independent verifier for the v27 RS part (parts_v27/rs_policy.jsonl,
profiles P47-P52): zero prompt overlap vs every prior file and
holdout-v27, and every verdict re-evaluated from prompt text by
verify_v27_common.evaluate_rs (fresh predicate code)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_v27_common import (CORPUS, check_rs_records,  # noqa: E402
                               load_jsonl, other_prompts)


def main() -> int:
    records = load_jsonl(CORPUS / "parts_v27" / "rs_policy.jsonl")
    others = other_prompts(
        exclude_names={"train_v27_additions.jsonl",
                       "dev_v27_additions.jsonl"},
        exclude_part_dirs={"parts_v27"})
    return check_rs_records(records, "rs_v27", others,
                            {"P47", "P48", "P49", "P50", "P51",
                             "P52"})


if __name__ == "__main__":
    raise SystemExit(main())
